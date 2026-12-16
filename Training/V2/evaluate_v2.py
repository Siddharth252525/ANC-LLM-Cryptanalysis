"""Independent held-out evaluation of V2 checkpoints. No datasets are written."""
import argparse, importlib.util, csv
from pathlib import Path
import torch

p=argparse.ArgumentParser()
p.add_argument('--script',required=True)
p.add_argument('--checkpoint',required=True)
p.add_argument('--samples',type=int,default=4096)
p.add_argument('--seed',type=int,default=20261212)
p.add_argument('--output',default=None)
a=p.parse_args()
if a.samples<1: raise ValueError('samples must be positive')
spec=importlib.util.spec_from_file_location('anc_v2',a.script)
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
device=torch.device('cuda' if torch.cuda.is_available() else 'cpu')
ck=torch.load(a.checkpoint,map_location=device,weights_only=False)
if ck.get('variant')!='v2' or ck['bits']!=mod.BITS or ck['architecture']!=mod.ARCH:
    raise ValueError('Checkpoint/script mismatch')
alice,bob,eve=mod.build_models(device)
for name,model in [('alice',alice),('bob',bob),('eve',eve)]:
    model.load_state_dict(ck[name]);model.eval()
gen=torch.Generator(device='cpu').manual_seed(a.seed)
count_b=count_e=count_wrong=complete_b=complete_e=0
n=a.samples;bits=mod.BITS
with torch.no_grad():
    for start in range(0,n,128):
        m=min(128,n-start)
        plain=(torch.randint(0,2,(m,bits),generator=gen).float()*2-1).to(device)
        key=(torch.randint(0,2,(m,bits),generator=gen).float()*2-1).to(device)
        wrong=-key  # Guaranteed different key, simple wrong-key sanity test.
        cipher=alice(torch.cat([plain,key],dim=1))
        pred_b=bob(torch.cat([cipher,key],dim=1))>=0
        pred_e=eve(cipher)>=0
        pred_wrong=bob(torch.cat([cipher,wrong],dim=1))>=0
        truth=plain>0
        count_b+=(pred_b==truth).sum().item()
        count_e+=(pred_e==truth).sum().item()
        count_wrong+=(pred_wrong==truth).sum().item()
        complete_b+=(pred_b==truth).all(dim=1).sum().item()
        complete_e+=(pred_e==truth).all(dim=1).sum().item()
result={'architecture':mod.ARCH,'bits':bits,'variant':'v2','seed':ck['seed'],
        'checkpoint_epoch':ck['epoch'],'test_seed':a.seed,'test_samples':n,
        'bob_bit_accuracy':count_b/(n*bits),'eve_bit_accuracy':count_e/(n*bits),
        'wrong_key_bob_bit_accuracy':count_wrong/(n*bits),
        'bob_complete_message_accuracy':complete_b/n,
        'eve_complete_message_accuracy':complete_e/n}
for k,v in result.items():
    print(f'{k}: {v:.4%}' if 'accuracy' in k else f'{k}: {v}')
if a.output:
    path=Path(a.output);path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(result));writer.writeheader();writer.writerow(result)
    print('Saved:',path)
