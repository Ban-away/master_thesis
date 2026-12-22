from pathlib import Path
import numpy as np,pandas as pd
from sklearn.metrics import roc_auc_score
out=Path(__file__).parent
rows=[]
def event(x,p,y):
 ix=np.flatnonzero((~np.r_[False,p[:-3]])&p[:-2]&p[1:-1]&p[2:])+2
 return ix
def unit(u,n,x,y,t):
 onset=np.flatnonzero(y)[0];p=x>t;ix=event(x,p,y);i=ix[ix>=onset]
 return dict(unit=u,seed=n,auc=roc_auc_score(y,x),fpr=p[~y].mean(),events=(ix<onset).sum(),first=(ix[0]-onset)/60 if len(ix) else np.nan,after=(i[0]-onset)/60 if len(i) else np.nan)
for seed in (42,123,456,789,2024):
 z=np.load(f'P1A_strict/raw_scores/p1a_full_s{seed}.npz')
 for u in (11,14,15,20):
  m=z['units']==u;rows.append(unit(u,seed,z['scores'][m],z['y'][m],np.percentile(z['val_scores'],99)))
d=pd.DataFrame(rows);d.to_csv(out/'units.csv',index=False)
print(d.groupby('unit').agg({'auc':'mean','fpr':'mean','events':['min','max'],'first':['min','max'],'after':['min','max','count']}).round(5).to_string())
print(d.groupby('seed').events.sum())
for f in out.glob('mc*.npz'):
 mc=np.load(f);rows=[]
 for j in range(10):
  x,v=[mc[k][j] if j<9 else mc[k][1:].mean(0) for k in ('s','v')]
  for u in (11,14,15,20):
   m=z['units']==u;rows.append(unit(u,j,x[m],z['y'][m],np.percentile(v,99)))
 e=pd.DataFrame(rows).rename(columns={"seed":"draw"});e.to_csv(out/(f.stem+'_units.csv'),index=False)
 print(e.pivot(index='seed',columns='unit',values='after'),e.groupby('draw').events.sum())
