"""Run in the ablation results root. Reconstruct the UCI525 comparison directly from hourly observations."""
import os,json,numpy as np,pandas as pd
from pathlib import Path
from sklearn.decomposition import PCA
from sklearn.neighbors import NearestNeighbors
from sklearn.metrics import roc_auc_score,average_precision_score,f1_score,precision_score
out=Path(__file__).parent
files=sorted(Path(os.environ.get('PAPER_ROOT','D:/Development/paper')).glob('data/main/UCI525*/gt_20*.csv'))
assert len(files)==5
X=[pd.read_csv(x)[['TIT','TAT','CDP','GTEP','AFDP','TEY']].to_numpy(dtype=np.float32) for x in files]
tr=np.concatenate(X[:4]);te=X[-1];mx=tr.mean(0);sx=tr.std(0)+1e-6
def windows(x,skip):
 t=np.arange(59,len(x)-2,60)[skip:]
 return np.stack([((x[j-59:j+1]-mx)/sx).T for j in t]),t
base=json.loads(next(Path('..').glob('三态C0*/gt_baselines.json')).read_text(encoding="utf-8").strip().removesuffix('[exit code: 0]'))['summary']
rows=[];arrays={}
for stage in ['legacy','pca_validation','aligned']:
 x,_=windows(tr,int(stage!='aligned'))
 nv=int(.2*len(x));train=x[:-nv];val=x[-nv:]
 print(stage,len(train),len(val))
 flat=train.reshape(len(train),-1)
 pca=PCA(n_components=10,svd_solver='full').fit(flat)
 med=np.median(train,(0,2));mad=np.median(abs(train-med[None,:,None]),(0,2))+1e-6
 nn=NearestNeighbors(n_neighbors=5).fit(train.mean(2))
 def score(x):
  rec=pca.inverse_transform(pca.transform(x.reshape(len(x),-1))).reshape(x.shape)
  return {'PCA':((x-rec)**2).mean(2).max(1),'KNN':nn.kneighbors(x.mean(2))[0].mean(1),
  'MAD':(abs(x-med[None,:,None])/mad[None,:,None]).mean(2).max(1),
  'ARX':((x[:,:,-1]-x[:,:,:-1].mean(2))**2).max(1)}
 v=score(val)
 for mode in ('drift','bias','gain','stuck'):
  t=int(.3*len(te));raw=te.copy()
  for j in range(3):
   if mode=='drift':raw[t:,j]+=sx[j]*np.linspace(0,1,len(te)-t)
   elif mode=='bias':raw[t:,j]+=sx[j]
   elif mode=='gain':raw[t:,j]*=1.1
   elif mode=='stuck':raw[t:,j]=raw[t,j]
  test,ix=windows(raw,1);y=ix+1>=t;yl=2*(ix+1)>=len(raw)+t
  for k,s in score(test).items():
   threshold=np.percentile(s if stage=='legacy' and k=='PCA' else v[k],99)
   p=s>threshold;fpr=p[~y].mean()
   auc=roc_auc_score(yl,s);score5=np.mean([f1_score(y,p),precision_score(y,p,zero_division=0),1-fpr,average_precision_score(y,s),auc])
   old=base[mode+'_'+k]
   if stage=='legacy' and (abs(old['paper5_late']-score5)>.0001 or abs(old['auc_late']-auc)>.0001):print('mismatch',mode,k,score5,old['paper5_late'],auc,old['auc_late'])
   rows.append(dict(protocol=stage,injection=mode,method=k,train=len(train),val=len(val),test=len(s),p99=threshold,score=score5,late_auc=auc,full_auc=roc_auc_score(y,s),fpr=fpr))
   if stage=='aligned':arrays.update({mode+'_'+k:s,'val_'+k:v[k]})
d=pd.DataFrame(rows);d.to_csv(out/'uci_audit.csv',index=False)
np.savez(out/'uci_scores.npz',**arrays,wt=ix,y=y,yl=yl)
print(d[d.injection=='drift'].round(6).to_string(index=False))
