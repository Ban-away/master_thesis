from pathlib import Path
import numpy as np,pandas as pd
from sklearn.metrics import roc_auc_score,average_precision_score
from scipy.stats import ttest_rel,binomtest,t
out=Path(__file__).parent
rows=[]
def measures(scores,val_scores,y,yl,units,**_):
 h=scores[y==0];th=np.percentile(val_scores,99);cut=np.sort(h)[-1-int(.01*len(h))]
 p=scores>th;early=(y==1)&(yl==0);late=yl==1;yt=y==1;hu=~yt
 pr=yt[p].mean();f1=2*yt[p].sum()/(p.sum()+yt.sum());spec=1-p[hu].mean();ap=average_precision_score(y,scores);al=roc_auc_score(yl,scores)
 au=roc_auc_score(y,scores);ae=roc_auc_score(yt[~late],scores[~late])
 comp=np.mean([pr,f1,spec,ap,al]);r=p[early].mean();l=p[late].mean()
 v=dict(p99=th,fpr=1-spec,early=r,late=l,auc=au,auc_early=ae,auc_late=al,ap=ap,score=comp,off1=(scores[early]>cut).mean(),off1l=(scores[late]>cut).mean(),dropP=(5*comp-pr)/4,dropL=(5*comp-al)/4,split=(pr+f1+spec)/6+(ap+al)/4,withEarly=(5*comp+ae)/6)
 for u in [11,14,15,20]:
  ix=units==u;events=np.flatnonzero(np.convolve(p[ix].astype(int),np.ones(3),mode='valid')==3)+2
  onset=np.where(yt[ix])[0][0];v['delay'+str(u)]=(events[0]-onset)/60 if len(events) else np.nan
  v['post'+str(u)]=(events[events>=onset+2][0]-onset)/60 if (events>=onset+2).any() else np.nan
 return v
for arm in ['full','no','cnnae']:
 for i in [42,123,456,789,2024]:
  if arm=='no' and i==456:continue
  z=dict(np.load(f'P1A_strict/raw_scores/p1a_{arm}_s{i}.npz'))
  if not rows:ref=z;print('y yl',np.unique(z['y'],return_counts=True),np.unique(z['yl'],return_counts=True))
  for k in ('units','wt','y','yl'):assert np.array_equal(ref[k],z[k])
  rows.append(dict(arm=arm,seed=i,**measures(**z)))
d=pd.DataFrame(rows);d.to_csv(out/'scores.csv',index=False)
print(d.groupby('arm').mean().T.round(5))
x,y,z=[d[d.arm==arm].set_index("seed").drop(columns='arm') for arm in ['full','no','cnnae']]
print(x.score.std(),x[['score','off1','early','post11','post14','post15','post20']].round(5))
for model in (y,z):
 delta=(x-model).dropna(subset=['score'])
 print(delta.shape,delta.mean().round(5).values,delta.score.round(5).values)
 print(t.interval(.95,len(delta)-1,loc=delta.score.mean(),scale=delta.score.sem()),ttest_rel(x.loc[model.index].score,model.score).pvalue,binomtest(int((delta.score>0).sum()),len(delta)).pvalue)
for q in sorted(out.glob('mc*.npz')):
 mc=np.load(q);rr=[]
 for j in range(10):
  s,v=[mc[k][j] if j<9 else mc[k][1:].mean(0) for k in ('s','v')]
  rr.append(dict(draw=j,**measures(**dict(ref,scores=s,val_scores=v))))
 m=pd.DataFrame(rr);m.to_csv(q.with_suffix('.csv'),index=False);print(q.name,m.round(6).to_string(index=False))
