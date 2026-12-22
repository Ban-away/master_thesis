from pathlib import Path
import numpy as np,pandas as pd,glob,json
from sklearn.metrics import roc_auc_score,average_precision_score
out=Path(__file__).parent
rows=[]
def metric(z):
 s=z['scores'];t=np.percentile(z['val_scores'].astype(float),99)
 y=z['y'].astype(bool);l=z['yl'].astype(bool);e=y&~l;h=~y;p=s>t;tp=(p&y).sum()
 assert np.isfinite(s).all() and np.isfinite(t) and (y[l]).all()
 fpr=p[h].mean()
 v=np.mean([tp/max(1,p.sum()),2*tp/(p.sum()+y.sum()),1-fpr,average_precision_score(y,s),roc_auc_score(l,s)])
 cut=np.sort(s[h])[-1-int(h.sum()*.01)]
 return [v,(s[e]>cut).mean(),(s[l]>cut).mean(),fpr]
for d in 'DS01 DS02 DS03 DS04 DS05 DS06 DS07 DS08a DS08c HPT HPC HPTLPT LPCHPC ALL'.split():
 for n in [42,123,456,789,2024]:
  files={};row=dict(dataset=d,seed=n)
  for m in ['full','no','cnnae']:
   if m=='cnnae' and d!='DS02':p=f'T34_cnnae/raw_scores/t34_cnnae_{d}_s{n}.npz'
   elif d.startswith('DS'):p=f'T21_non*/raw_scores/nc_{d}_{m}_s{n}.npz'
   else:p=('T19_unit_holdout' if n==42 else 'T19_multiseed')+f'/raw_scores/t19_{d}_{m}_s{n}.npz'
   paths=glob.glob(p);assert len(paths)<2
   if not paths:continue
   with np.load(paths[0]) as z:
    g=[z[k] for k in ('units','wt','y','yl')]
    if files:assert all(np.array_equal(a,b) for a,b in zip(g,ref)),(d,n,m)
    else:ref=g
    files[m]=paths[0]
    row[m+'_file']=paths[0]
    for k,v in zip(['score','early','late','fpr'],metric(z)):row[m+'_'+k]=v
  rows.append(row)
t=pd.DataFrame(rows)
t['delta']=t.full_score-t.no_score;t['delta_cnn']=t.full_score-t.cnnae_score
t['e']=t.full_early-t.no_early;t['l']=t.full_late-t.no_late
t.to_csv(out/'crosscheck.csv',index=False)
print(t.groupby('dataset')[['delta','delta_cnn','e','l']].mean().round(5).to_string())
print('n,positive',[(t[k].count(),sum(t[k]>0)) for k in ['delta','delta_cnn']])
