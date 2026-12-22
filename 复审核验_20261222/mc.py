"""DS02 P1A. Run in results root, fixed checkpoints only. Pass PAPER_ROOT if needed."""
import os,sys,time,torch,numpy as np,h5py
from pathlib import Path
sys.path.insert(0,str(Path('_server_code').resolve()))
from ablation_lib import IdentityNorm,UnifiedHead
from chronos import Chronos2Pipeline
from chronos.chronos_bolt import InstanceNorm
torch.set_num_threads(6)
torch.set_num_interop_threads(1)
root=Path(os.environ.get("PAPER_ROOT","D:/Development/paper"))
out=Path(__file__).parent
pipe=Chronos2Pipeline.from_pretrained(str(root/'models/amazon/chronos-2'),device_map="cpu",local_files_only=True)
for nm,mod in list(pipe.model.named_modules()):
 if isinstance(mod,InstanceNorm):
  parent=pipe.model
  for p in nm.split('.')[:-1]:parent=getattr(parent,p)
  setattr(parent,nm.split('.')[-1],IdentityNorm())
z=dict(np.load('P1A_strict/raw_scores/p1a_full_s42.npz'))
tr=[];va=[];te={}
with h5py.File(root/'data/main/N-CMAPSS/data_set/N-CMAPSS_DS02-006.h5') as h:
 for part in ('dev','test'):
  a=h['A_'+part][:]
  for u in np.unique(a[:,0]).astype(int):
   ids=np.flatnonzero(a[:,0]==u);assert ids[-1]-ids[0]+1==len(ids)
   x=h['X_s_'+part][ids[0]:ids[-1]+1].astype(np.float32)
   w=h['W_'+part][ids[0]:ids[-1]+1,:4].astype(np.float32)
   if u in [2,5,10,16,18]:
    t=np.arange(59,len(ids)-2,60);t=t[a[ids[t+1],1]<3]
    assert np.all(a[ids[t[:,None]+np.arange(-59,2)],3]==1)
    pairs=[(x[j-59:j+1],w[j-59:j+1]) for j in t];va.extend(pairs[:len(t)//5]);tr.extend(pairs[len(t)//5:])
   else:
    t=z['wt'][z['units']==u].astype(int)
    te[u]=(x,w,t)
assert (len(tr),len(va))==(1715,427)
xr,wr=map(np.concatenate,zip(*tr))
mx=xr.mean(0,dtype=float);sx=xr.std(0,dtype=float)+1e-6

print(np.unique(z['units'],return_counts=True), np.unique(z['wt'])[:10])
for seed in [42,123,456]:
 if (out/f'mc{seed}.npz').exists():continue
 prefix=f'P1A_strict/checkpoints/p1a_full_s{seed}'
 ck=torch.load(prefix+'.head.pt',map_location='cpu',weights_only=False)
 mw,sw=ck['mw'],ck['sw']
 print(ck.keys(), np.max(abs(ck['mx']-mx)),np.max(abs(ck['sx']-sx)),np.max(abs(mw-wr.mean(0,dtype=float))))
 mx,sx=ck['mx'],ck['sx']
 pipe.model.load_state_dict(torch.load(prefix+'.encoder.pt',map_location='cpu',weights_only=True),strict=True)
 head=UnifiedHead(14,768,60,64,4,0.,use_film=True,use_vae=True,concat=False,film_mode="full",vae_mode="legacy",ns_out=None)
 head.load_state_dict(ck["head"],strict=True);head.eval();pipe.model.eval()
 start=time.time()
 def blocks():
  for i in range(0,len(va),64):yield tuple(map(np.stack,zip(*va[i:i+64])))
  for u in sorted(te):
   x,w,t=te[u]
   for i in range(0,len(t),64):
    ii=t[i:i+64,None]+np.arange(-59,1);yield x[ii],w[ii]
 assert np.all(np.diff(z['units'])>=0)
 outsc=[];torch.manual_seed(20261222)
 with torch.inference_mode():
  for j,(xx,ww) in enumerate(blocks()):
   b=len(xx)
   x=torch.tensor(((xx-mx)/sx).transpose(0,2,1),dtype=torch.float32)
   c=torch.tensor((ww.mean(1)-mw)/sw,dtype=torch.float32)
   h=pipe.model.encode(context=x.reshape(-1,60),group_ids=torch.arange(b).repeat_interleave(14))[0].last_hidden_state
   head.vae_mode='deterministic'
   rec,mu,lv=head(h,c)
   rr=[(x-rec).square().mean(2).amax(1)]
   head.vae_mode='legacy'
   for _ in range(8):rr.append((x-head(h,c)[0]).square().mean(2).amax(1))
   outsc.append(torch.stack(rr).numpy())
   if j in [0,5,20] or j%100==99:print(seed,j,round(time.time()-start,1))
 scores=np.concatenate(outsc,axis=1)
 assert scores.shape==(9,427+len(z['wt'])) and np.isfinite(scores).all()
 np.savez(out/f'mc{seed}.npz',v=scores[:,:427],s=scores[:,427:])
 print('done',seed,np.corrcoef(scores[0,427:],np.load(f'P1A_strict/raw_scores/p1a_full_s{seed}.npz')['scores'])[0,1])
