from pathlib import Path
import numpy as np,pandas as pd,h5py
out=Path(__file__).parent
rows=[];masks=[];whole=[]
with h5py.File("D:/Development/paper/data/main/N-CMAPSS/data_set/N-CMAPSS_DS02-006.h5") as h:
 for part in ('dev','test'):
  a=h['A_'+part][:]
  for u in (11,14,15,20):
   if u not in a[:,0]:continue
   n=a[a[:,0]==u];r=np.flatnonzero(n[:,3]==0)[0];t=np.arange(119,len(n)-1,60);cycles=n[:,1]
   m=(cycles[t-59]==cycles[t])&(cycles[t]==cycles[t+1])
   z=dict(np.load('P1A_strict/raw_scores/p1a_full_s42.npz'));ix=z['units']==u
   assert np.array_equal(t,z['wt'][ix])
   assert np.array_equal(t+1>=r,z['y'][ix])
   assert np.array_equal((t+1)*2>=len(n)+r,z['yl'][ix])
   print(u,len(n),len(t),r,sum(m),sum(t+1<r))
for seed in (42,123,456,789,2024):
 z=np.load(f'P1A_strict/raw_scores/p1a_full_s{seed}.npz')
 for u in (11,14,15,20):
  m=z['units']==u;x=z['scores'][m];y=z['y'][m]
  for mode,tau in [('global',np.percentile(z['val_scores'],99)),('unit300',np.percentile(x[:300],99))]:
   p=x[300:]>tau
   onset=np.flatnonzero(y[300:])[0]
   ix=np.flatnonzero((~np.r_[False,p[:-3]])&p[:-2]&p[1:-1]&p[2:])+2
   pnew=ix[ix>=onset]
   rows.append(dict(mode=mode,seed=seed,unit=u,events=sum(ix<onset),r100=sum(ix<onset)*6000/onset,delay=(pnew[0]-onset)/60 if len(pnew) else np.nan))
d=pd.DataFrame(rows)
r=pd.read_csv(next(Path('..').glob('P1C*/per_unit_metrics.csv')))
j=d.merge(r[r.arm=='full'],on=['mode','seed','unit'])
assert len(j)==40
print('nfa different',sum(j.events!=j.n_fa));print(j[~np.isclose(j.delay,j.first_det_delay_hours,equal_nan=True)][['mode','seed','unit','delay','first_det_delay_hours','n_cross']].to_string())
print(d.groupby(['mode','unit']).agg({'r100':'mean','delay':['min','max','median','count']}).round(5).to_string())
d.to_csv(out/'fixed300.csv',index=False)
