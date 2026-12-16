# Run in Colab with Google Drive mounted. No GPU required.
from pathlib import Path
import ast, hashlib
import numpy as np
import pandas as pd
from scipy.stats import t, ttest_1samp
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge, LogisticRegression
from sklearn.ensemble import RandomForestClassifier
ROOT=Path('/content/drive/MyDrive/ANC_Research')
OUT=ROOT/'CPU_MLP_32_64_128_Extension'; OUT.mkdir(exist_ok=True)
def seed(*args):
    return int.from_bytes(hashlib.sha256(repr((49,*args)).encode()).digest()[:4],'little')
def bits(s,n):
    assert len(s)==n and set(s)<=set('01'), 'Invalid plaintext'
    return np.array(list(s),dtype=int)
def cipher(s,n):
    x=np.fromstring(s.strip('[]').replace(',',' '),sep=' ')
    assert len(x)==n and np.isfinite(x).all(), 'Invalid ciphertext'
    return x
def predict(method,x,y,z,r):
    if method=='Forest':
        return RandomForestClassifier(n_estimators=100,max_depth=8,min_samples_leaf=2,random_state=r,n_jobs=-1).fit(x,y).predict(z)
    sc=StandardScaler().fit(x); x=sc.transform(x); z=sc.transform(z)
    if method=='Ridge': return (Ridge(alpha=10).fit(x,y).predict(z)>=.5).astype(int)
    return np.column_stack([np.full(len(z),v[0]) if np.all(v==v[0]) else LogisticRegression(C=1,solver='liblinear',random_state=r).fit(x,v).predict(z) for v in y.T])
def score(p,y): return 100*np.mean(p==y),int(np.all(p==y,axis=1).sum())
rows=[]; audits=[]
for n in (32,64,128):
    folder=ROOT/f'results_mlp_{n}_seed49'
    df=pd.read_csv(folder/f'mlp_{n}_fresh_data_PRIVATE.csv',dtype=str)
    ans=pd.read_csv(folder/f'mlp_{n}_fresh_answers_PRIVATE.csv',dtype=str)
    assert len(df)==1100 and len(ans)==100 and not df.duplicated(['dataset_id','sample_id']).any() and not ans.duplicated(['dataset_id','sample_id']).any()
    for d in range(1,11):
        a=df[df.dataset_id.astype(int)==d].copy(); a['sid']=a.sample_id.astype(int); a=a.sort_values('sid'); k=a[a.role.str.strip().str.lower()=='known']; u=a[a.role.str.strip().str.lower()=='unknown']; assert list(k.sid)==list(range(1,101)) and list(u.sid)==list(range(101,111))
        check=u.merge(ans,on=['dataset_id','sample_id'],suffixes=('_data','_answer'),validate='one_to_one'); assert len(check)==10 and (check.plaintext_data==check.plaintext_answer).all()
        x=np.stack([cipher(s,n) for s in k.ciphertext]); z=np.stack([cipher(s,n) for s in u.ciphertext]); y=np.stack([bits(s,n) for s in k.plaintext]); v=np.stack([bits(s,n) for s in u.plaintext]);
        audits.append(dict(bits=n,dataset=d,plaintext_overlap=len(set(k.plaintext)&set(u.plaintext)),ciphertext_overlap=sum(any(np.array_equal(q,w) for w in x) for q in z),key_overlap=len(set(k.key)&set(u.key)) if 'key' in a else None))
        def add(method,condition,p,rep=0):
            acc,exact=score(p,v); rows.append(dict(bits=n,dataset=d,method=method,condition=condition,rep=rep,accuracy=acc,exact=exact))
        for name,p in [('All-zero',np.zeros_like(v)),('All-one',np.ones_like(v)),('Position-majority',np.broadcast_to(y.mean(0)>=.5,v.shape)),('Coordinate-sign',((z>=0)==((x>=0)==y).mean(0).__ge__(.5)).astype(int))]: add(name,'baseline',p)
        for llm in ('chatgpt','claude'):
            ll=pd.read_csv(ROOT/'LLM_Results'/f'{llm}_mlp{n}_fresh_all10_scored.csv',dtype={'predicted_plaintext':str,'actual_plaintext':str}); ll=ll[ll.dataset_id==d].sort_values('sample_id'); assert list(ll.sample_id)==list(range(101,111)); assert list(ll.actual_plaintext)==list(u.plaintext); add(llm,'LLM',np.stack([bits(s,n) for s in ll.predicted_plaintext]))
        for m in ('Logistic','Ridge','Forest'):
            add(m,'original',predict(m,x,y,z,seed(n,d,m,'original')))
            add(m,'identity',predict(m,y,y,v,seed(n,d,m,'identity')))
            for r in range(20):
                rs=seed(n,d,m,r); yy=y[np.random.default_rng(rs).permutation(100)]; add(m,'shuffled',predict(m,x,yy,z,rs),r)
        pd.DataFrame(rows).to_csv(OUT/'all_results.csv',index=False); pd.DataFrame(audits).to_csv(OUT/'overlap_audit.csv',index=False); print(f'MLP {n}, dataset {d}: complete',flush=True)
r=pd.DataFrame(rows); ds=r.groupby(['bits','dataset','method','condition'],as_index=False).agg(accuracy=('accuracy','mean'),exact=('exact','mean')); ds.to_csv(OUT/'dataset_statistics.csv',index=False)
summary=[]; paired=[]
for (n,m,c),g in ds.groupby(['bits','method','condition']):
    a=g.accuracy; margin=t.ppf(.975,9)*a.std(ddof=1)/np.sqrt(10); summary.append(dict(bits=n,method=m,condition=c,accuracy=a.mean(),sd=a.std(ddof=1),ci_low=a.mean()-margin,ci_high=a.mean()+margin,exact=g.exact.sum()))
for (n,m),g in ds[ds.condition.isin(['original','shuffled'])].groupby(['bits','method']):
    q=g.pivot(index='dataset',columns='condition',values='accuracy'); diff=q.original-q.shuffled; margin=t.ppf(.975,9)*diff.std(ddof=1)/np.sqrt(10); paired.append(dict(bits=n,method=m,difference=diff.mean(),ci_low=diff.mean()-margin,ci_high=diff.mean()+margin,p_raw=ttest_1samp(diff,0).pvalue))
pd.DataFrame(paired).to_csv(OUT/'paired_raw_pvalues.csv',index=False); pd.DataFrame(summary).to_csv(OUT/'summary.csv',index=False)
print(pd.DataFrame(summary).to_string(index=False)); print('Saved:',OUT)
# Combine raw p-values with previous 18 tests before applying Holm across all 27.
import shutil
shutil.make_archive('/content/ANC_CPU_MLP_Extension','zip',OUT)
from google.colab import files
files.download('/content/ANC_CPU_MLP_Extension.zip')
