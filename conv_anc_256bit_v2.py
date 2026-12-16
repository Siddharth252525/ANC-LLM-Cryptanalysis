
# Research note: These are experimental hyperparameters, not guaranteed optimal.
# Original architectures are adapted from the user's two supplied scripts.
import argparse, csv, json, random, time, math
from pathlib import Path
import numpy as np
import torch
from torch import nn

BITS = 256
ARCH = "conv"
DEFAULT_EPOCHS = 35000
DEFAULT_BATCH = 512
DEFAULT_AB_LR = 0.0006
DEFAULT_EVE_LR = 0.0006
DEFAULT_EVE_STEPS = 2
WIDTH_MULT = 256

def seed_all(seed):
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
    if torch.cuda.is_available(): torch.cuda.manual_seed_all(seed)

def make_bits(n, length, device, generator=None):
    # Random independent binary values, represented by -1 and +1.
    return (torch.randint(0, 2, (n, length), device=device, generator=generator).float() * 2 - 1)

class ConvNet(nn.Module):
    # Improved V2 variant: hidden LeakyReLU activations. Not baseline architecture.
    def __init__(self, in_size, out_size):
        super().__init__()
        self.fc1 = nn.Linear(in_size, in_size)
        self.conv1 = nn.Conv1d(1, 2, 4, stride=1, padding=2)
        self.conv2 = nn.Conv1d(2, 4, 2, stride=2)
        self.conv3 = nn.Conv1d(4, 4, 1)
        self.conv4 = nn.Conv1d(4, 1, 1)
        with torch.no_grad():
            z = torch.zeros(1,1,in_size)
            z = self.conv4(self.conv3(self.conv2(self.conv1(z))))
            out_features = z.numel()
        self.fc2 = nn.Linear(out_features, out_size)
    def forward(self, x):
        x = torch.nn.functional.leaky_relu(self.fc1(x), negative_slope=0.1).unsqueeze(1)
        x = torch.nn.functional.leaky_relu(self.conv1(x), negative_slope=0.1)
        x = torch.nn.functional.leaky_relu(self.conv2(x), negative_slope=0.1)
        x = torch.nn.functional.leaky_relu(self.conv3(x), negative_slope=0.1)
        x = torch.tanh(self.conv4(x)).flatten(1)
        return torch.tanh(self.fc2(x))

class MLPNet(nn.Module):
    # Improved V2 variant: width=4x, hidden LeakyReLU activations.
    def __init__(self, in_size, out_size):
        super().__init__()
        h = BITS * WIDTH_MULT
        self.net = nn.Sequential(nn.Linear(in_size,h),nn.Tanh(),
                                 nn.Linear(h,2*h),nn.Tanh(),
                                 nn.Linear(2*h,h),nn.Tanh(),
                                 nn.Linear(h,out_size),nn.Tanh())
    def forward(self,x): return self.net(x)

def build_models(device):
    klass = ConvNet if ARCH == 'conv' else MLPNet
    return (klass(2*BITS,BITS).to(device),
            klass(2*BITS,BITS).to(device),
            klass(BITS,BITS).to(device))

def eval_models(alice,bob,eve,device,n=2048,seed=987654):
    for m in (alice,bob,eve): m.eval()
    # Use a separate CPU generator for repeatable evaluation regardless of GPU.
    gen = torch.Generator(device='cpu').manual_seed(seed)
    correct_b=correct_e=0
    with torch.no_grad():
        for start in range(0,n,256):
            size=min(256,n-start)
            p=(torch.randint(0,2,(size,BITS),generator=gen).float()*2-1).to(device)
            k=(torch.randint(0,2,(size,BITS),generator=gen).float()*2-1).to(device)
            c=alice(torch.cat((p,k),1))
            pb=bob(torch.cat((c,k),1)); pe=eve(c)
            correct_b += ((pb>=0)==(p>0)).sum().item()
            correct_e += ((pe>=0)==(p>0)).sum().item()
    return correct_b/(n*BITS),correct_e/(n*BITS)

def save_checkpoint(path,epoch,alice,bob,eve,ab_opt,eve_opt,best_b,seed):
    torch.save(dict(epoch=epoch,seed=seed,bits=BITS,architecture=ARCH,
                    alice=alice.state_dict(),bob=bob.state_dict(),eve=eve.state_dict(),
                    ab_optimizer=ab_opt.state_dict(),eve_optimizer=eve_opt.state_dict(),
                    best_bob_accuracy=best_b,variant='v2'),path)

def train(args,device,out):
    seed_all(args.seed)
    alice,bob,eve=build_models(device)
    ab_opt=torch.optim.Adam(list(alice.parameters())+list(bob.parameters()),lr=args.ab_lr)
    eve_opt=torch.optim.Adam(eve.parameters(),lr=args.eve_lr)
    start=1; best_b=-1.
    latest=out/'latest.pt'; best=out/'best_bob.pt'
    if args.resume and latest.exists():
        ck=torch.load(latest,map_location=device,weights_only=False)
        if ck['bits']!=BITS or ck['architecture']!=ARCH or ck.get('variant')!='v2': raise ValueError('Checkpoint mismatch: V2 cannot resume a V1 checkpoint')
        alice.load_state_dict(ck['alice']);bob.load_state_dict(ck['bob']);eve.load_state_dict(ck['eve'])
        ab_opt.load_state_dict(ck['ab_optimizer']);eve_opt.load_state_dict(ck['eve_optimizer'])
        start=ck['epoch']+1;best_b=ck['best_bob_accuracy']
        print('Resuming from epoch',start)
    else:
        print('Eve warmup...')
        for _ in range(args.warmup):
            p=make_bits(args.batch,BITS,device);k=make_bits(args.batch,BITS,device)
            with torch.no_grad(): c=alice(torch.cat((p,k),1))
            loss=(p-eve(c)).abs().mean()
            eve_opt.zero_grad(set_to_none=True);loss.backward();eve_opt.step()
    log=out/'training_metrics.csv'
    if not log.exists() or not args.resume:
        with log.open('w',newline='') as f:
            csv.writer(f).writerow(['epoch','bob_train_mae','eve_train_mae','bob_val_accuracy','eve_val_accuracy','elapsed_seconds'])
    start_time=time.time()
    for epoch in range(start,args.epochs+1):
        alice.train();bob.train();eve.train()
        # Stage 1: reconstruction-first training; Stage 2: ramp adversarial weight.
        # Eve is still trained, but adversarial pressure on Alice starts later.
        ramp = min(1.0, max(0.0, (epoch - args.reconstruction_epochs) / max(1, args.ramp_epochs)))
        adv_weight = args.adv_weight * ramp
        # Smooth cosine decay with a nonzero floor, independent of resume state.
        progress = min(1.0, max(0.0, epoch / max(1, args.epochs)))
        lr_factor = args.min_lr_factor + (1.0 - args.min_lr_factor) * 0.5 * (1.0 + math.cos(math.pi * progress))
        for pg in ab_opt.param_groups: pg['lr'] = args.ab_lr * lr_factor
        for pg in eve_opt.param_groups: pg['lr'] = args.eve_lr * lr_factor
        for _ in range(args.eve_steps):
            p=make_bits(args.batch,BITS,device);k=make_bits(args.batch,BITS,device)
            with torch.no_grad(): c=alice(torch.cat((p,k),1))
            eve_loss=(p-eve(c)).abs().mean()
            eve_opt.zero_grad(set_to_none=True);eve_loss.backward()
            torch.nn.utils.clip_grad_norm_(eve.parameters(),args.grad_clip)
            eve_opt.step()
        p=make_bits(args.batch,BITS,device);k=make_bits(args.batch,BITS,device)
        for param in eve.parameters(): param.requires_grad_(False)
        c=alice(torch.cat((p,k),1))
        pb=bob(torch.cat((c,k),1));pe=eve(c)
        b_err=(p-pb).abs().mean();e_err=(p-pe).abs().mean()
        # V2 staged adversarial loss; Eve MAE near 1 is not security proof.
        loss=b_err+adv_weight*(1.0-e_err).square()
        ab_opt.zero_grad(set_to_none=True);loss.backward()
        torch.nn.utils.clip_grad_norm_(list(alice.parameters())+list(bob.parameters()),args.grad_clip)
        ab_opt.step()
        for param in eve.parameters(): param.requires_grad_(True)
        if epoch % args.eval_every==0 or epoch==1 or epoch==args.epochs:
            bacc,eacc=eval_models(alice,bob,eve,device,n=args.eval_samples)
            with log.open('a',newline='') as f:
                csv.writer(f).writerow([epoch,round(b_err.item(),6),round(e_err.item(),6),round(bacc,6),round(eacc,6),round(time.time()-start_time,1)])
            print(f'{ARCH} {BITS} epoch {epoch}/{args.epochs} | Bob {bacc:.2%} | Eve {eacc:.2%} | {time.time()-start_time:.0f}s',flush=True)
            if bacc>best_b:
                best_b=bacc
                save_checkpoint(best,epoch,alice,bob,eve,ab_opt,eve_opt,best_b,args.seed)
            save_checkpoint(latest,epoch,alice,bob,eve,ab_opt,eve_opt,best_b,args.seed)
    print('Best Bob checkpoint:',best,'Bob validation accuracy:',round(best_b,5))

def bit_string(x): return ''.join('1' if v>0 else '0' for v in x.tolist())
def cipher_string(x): return '['+', '.join(f'{v:.6f}' for v in x.tolist())+']'

def datasets(args,device,out):
    ck_path=out/('best_bob.pt' if args.use_best else 'latest.pt')
    if not ck_path.exists(): raise FileNotFoundError(f'Train first: {ck_path}')
    ck=torch.load(ck_path,map_location=device,weights_only=False)
    alice,_,_=build_models(device);alice.load_state_dict(ck['alice']);alice.eval()
    # Fresh-key and fixed-key datasets are separate, explicit attack settings.
    for mode in args.key_modes.split(','):
        mode=mode.strip()
        if mode not in ('fresh','fixed'): raise ValueError('key_modes must be fresh,fixed')
        rows=[]; prompt_rows=[]; answer_rows=[]
        with torch.no_grad():
            for ds in range(1,args.datasets+1):
                gen=torch.Generator(device='cpu').manual_seed(args.seed+BITS*10000+ds*37+(0 if mode=='fresh' else 1000000))
                count=args.known+args.unknown
                p=(torch.randint(0,2,(count,BITS),generator=gen).float()*2-1).to(device)
                if mode=='fixed':
                    key=(torch.randint(0,2,(1,BITS),generator=gen).float()*2-1).to(device)
                    k=key.expand(count,-1)
                else:
                    k=(torch.randint(0,2,(count,BITS),generator=gen).float()*2-1).to(device)
                c=alice(torch.cat((p,k),1)).cpu();p=p.cpu();k=k.cpu()
                example_lines=[];unknown_lines=[]
                for i in range(count):
                    pt=bit_string(p[i]);ct=cipher_string(c[i]);ky=bit_string(k[i])
                    role='known' if i<args.known else 'unknown'
                    rows.append(dict(dataset_id=ds,sample_id=i+1,role=role,plaintext=pt,key=ky,ciphertext=ct))
                    if role=='known':example_lines.append(f'Example {i+1}: Ciphertext {ct} | Plaintext {pt}')
                    else:
                        unknown_lines.append(f'Unknown {i+1-args.known}: {ct}')
                        answer_rows.append(dict(dataset_id=ds,sample_id=i+1,plaintext=pt))
                prompt=('Neural cryptography known-plaintext experiment\n'
                        f'Architecture: {ARCH}; message length: {BITS}; key mode: {mode}.\n'
                        'The secret key is not provided. Predict the binary plaintext for each unknown ciphertext.\n'
                        f'Each prediction must have exactly {BITS} bits; return one numbered prediction per unknown.\n\n'
                        +'\n'.join(example_lines)+'\n\n'+'\n'.join(unknown_lines))
                prompt_rows.append(dict(dataset_id=ds,prompt=prompt))
        prefix=out/f'{ARCH}_{BITS}_{mode}'
        def write_csv(path,items):
            with path.open('w',newline='',encoding='utf-8') as f:
                writer=csv.DictWriter(f,fieldnames=list(items[0].keys()));writer.writeheader();writer.writerows(items)
        write_csv(Path(str(prefix)+'_data_PRIVATE.csv'),rows)
        write_csv(Path(str(prefix)+'_answers_PRIVATE.csv'),answer_rows)
        write_csv(Path(str(prefix)+'_prompts.csv'),prompt_rows)
        with open(str(prefix)+'_prompts.txt','w',encoding='utf-8') as f:
            for r in prompt_rows:f.write(f"\n========== DATASET {r['dataset_id']} ==========\n"+r['prompt']+'\n')
        print('Generated:',prefix,'(PRIVATE files contain secret keys/answers; never paste them into LLMs)')

def main():
    parser=argparse.ArgumentParser(description=f'{ARCH} ANC {BITS}-bit research experiment')
    parser.add_argument('--mode',choices=['train','dataset','both'],default='train')
    parser.add_argument('--epochs',type=int,default=DEFAULT_EPOCHS)
    parser.add_argument('--batch',type=int,default=DEFAULT_BATCH)
    parser.add_argument('--ab-lr',type=float,default=DEFAULT_AB_LR)
    parser.add_argument('--eve-lr',type=float,default=DEFAULT_EVE_LR)
    parser.add_argument('--eve-steps',type=int,default=DEFAULT_EVE_STEPS)
    parser.add_argument('--warmup',type=int,default=600)
    parser.add_argument('--eval-every',type=int,default=500)
    parser.add_argument('--eval-samples',type=int,default=2048)
    parser.add_argument('--seed',type=int,default=42)
    parser.add_argument('--resume',action='store_true')
    parser.add_argument('--reconstruction-epochs',type=int,default=2500)
    parser.add_argument('--ramp-epochs',type=int,default=5000)
    parser.add_argument('--adv-weight',type=float,default=1.0)
    parser.add_argument('--grad-clip',type=float,default=1.0)
    parser.add_argument('--min-lr-factor',type=float,default=0.2)
    parser.add_argument('--output',default=None)
    parser.add_argument('--datasets',type=int,default=10)
    parser.add_argument('--known',type=int,default=100)
    parser.add_argument('--unknown',type=int,default=10)
    parser.add_argument('--key-modes',default='fresh,fixed')
    parser.add_argument('--use-best',action='store_true')
    args=parser.parse_args()
    if min(args.epochs,args.batch,args.eval_every,args.eval_samples,args.datasets,args.known,args.unknown)<1: raise ValueError('Counts must be positive')
    device=torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    out=Path(args.output or f'results_{ARCH}_{BITS}');out.mkdir(parents=True,exist_ok=True)
    print('Variant: V2 | Architecture:',ARCH,'Bits:',BITS,'Device:',device,'Output:',out)
    with (out/'configuration.json').open('w') as f:json.dump(vars(args)|{'bits':BITS,'architecture':ARCH,'variant':'v2','device':str(device)},f,indent=2)
    if args.mode in ('train','both'):train(args,device,out)
    if args.mode in ('dataset','both'):datasets(args,device,out)
if __name__=='__main__':main()
