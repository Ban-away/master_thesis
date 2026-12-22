from pathlib import Path
import numpy as np,torch,os,h5py,csv
out=Path(__file__).parent
tr=[]
with h5py.File("D:/Development/paper/data/main/N-CMAPSS/data_set/N-CMAPSS_DS02-006.h5") as h:
 a=h['A_dev'][:]
 for u in [2,5,10,16,18]:
  idx=np.flatnonzero(a[:,0]==u);ix=np.arange(59,len(idx)-2,60);ix=ix[a[idx[ix+1],1]<3];ix=ix[len(ix)//5:]
  x=h['X_s_dev'][idx[0]:idx[ix[-1]]+1].astype(np.float32)
  w=h['W_dev'][idx[0]:idx[ix[-1]]+1,:4].astype(np.float32)
  tr.extend([(x[t-59:t+1],w[t-59:t+1].mean(0)) for t in ix])
X,C=map(np.stack,zip(*tr));assert X.shape==(1715,60,14)
X=X.reshape(-1,14)
v=[X.mean(0,dtype=float),X.std(0,dtype=float)+1e-6,C.mean(0,dtype=float),C.std(0,dtype=float)+1e-6]
keys=['mx','sx','mw','sw'];checks=[]
for f in Path("P1A_strict/checkpoints").glob("*.head.pt"):
 d=torch.load(f,map_location="cpu",weights_only=False)
 row=[f.name]+[np.max(abs(d[k]-e)) for k,e in zip(keys,v)]
 checks.append(row);print(*row)
assert len(checks)==9 and np.max(np.array([r[1:] for r in checks]))==0
with (out/'stats_frozen.csv').open('w',newline='') as h:
 w=csv.writer(h);w.writerow(['checkpoint']+keys);w.writerows(checks)
