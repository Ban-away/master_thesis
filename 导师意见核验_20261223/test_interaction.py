"""Frozen-checkpoint audit of latent/condition interaction. Run from the main ablation results folder on CPU.
The holdout sample is stratified for mechanism diagnosis, not a replacement for full-test performance.
"""
import os,sys,time,torch,numpy as np,h5py
import pandas as pd
from sklearn.metrics import roc_auc_score
from pathlib import Path
sys.path.insert(0,str(Path('_server_code').resolve()))
from ablation_lib import IdentityNorm,UnifiedHead
from chronos import Chronos2Pipeline
from chronos.chronos_bolt import InstanceNorm
torch.set_num_threads(5)
torch.set_num_interop_threads(1)
root=Path(os.environ.get('PAPER_ROOT','D:/Development/paper'))
out=Path(__file__).resolve().parent
pipe=Chronos2Pipeline.from_pretrained(str(root/'models/amazon/chronos-2'),device_map='cpu',local_files_only=True)
for nm,mod in list(pipe.model.named_modules()):
    if isinstance(mod,InstanceNorm):
        parent=pipe.model
        for p in nm.split('.')[:-1]:parent=getattr(parent,p)
        setattr(parent,nm.split('.')[-1],IdentityNorm())
z=dict(np.load('P1A_strict/raw_scores/p1a_full_s42.npz'))
tr=[]; va=[]; te=[]
stages=z['y'].astype(int)+z['yl'].astype(int)
chosen=[]
with h5py.File(root/'data/main/N-CMAPSS/data_set/N-CMAPSS_DS02-006.h5') as h:
    for part in ('dev','test'):
        a=h['A_'+part][:]
        for u in np.unique(a[:,0]).astype(int):
            ids=np.flatnonzero(a[:,0]==u)
            assert ids[-1]-ids[0]+1==len(ids)
            x=h['X_s_'+part][ids[0]:ids[-1]+1].astype(np.float32)
            w=h['W_'+part][ids[0]:ids[-1]+1,:4].astype(np.float32)
            if u in [2,5,10,16,18]:
                t=np.arange(59,len(ids)-2,60)
                t=t[a[ids[t+1],1]<3]
                pairs=[(x[j-59:j+1], w[j-59:j+1].mean(0)) for j in t]
                va.extend(pairs[:len(t)//5]);tr.extend(pairs[len(t)//5:])
            else:
                for stage in (0,1,2):
                    ii=np.flatnonzero((stages==stage)&(z['units']==u))
                    assert len(ii)>=128
                    jj=ii[np.linspace(0,len(ii)-1,128).round().astype(int)]
                    chosen.extend(jj)
                    for j in z['wt'][jj].astype(int):
                        te.append((x[j-59:j+1],w[j-59:j+1].mean(0)))
assert (len(tr),len(va),len(te))==(1715,427,1536)
Y=stages[chosen]
pd.DataFrame(dict(index=chosen,unit=z['units'][chosen],t=z['wt'][chosen],stage=Y)).to_csv(out/'selection.csv',index=False,lineterminator='\n')
xx,ww=map(np.stack,zip(*(tr+va+te)))
labels=['full','linearized','fixed']
rows=[];mech=[]
for seed in (42,123,456,789,2024):
    start=time.time()
    prefix=f'P1A_strict/checkpoints/p1a_full_s{seed}'
    ck=torch.load(prefix+'.head.pt',map_location='cpu',weights_only=False)
    assert ck['seed']==seed and ck['mod_position']=='latent' and ck['film_mode']=='full'
    assert not ck['rep_film'] and not ck['out_res']
    assert np.allclose(ww[:1715].mean(0,dtype=float),ck['mw'])
    assert np.allclose(xx[:1715].mean((0,1),dtype=float),ck['mx'])
    pipe.model.load_state_dict(torch.load(prefix+'.encoder.pt',map_location='cpu',weights_only=True),strict=True)
    head=UnifiedHead(14,768,60,64,4,0.,use_film=True,use_vae=True,concat=False,film_mode='full',vae_mode='legacy',ns_out=None)
    head.load_state_dict(ck['head'],strict=True)
    head.eval();pipe.model.eval();head.vae_mode='deterministic'
    Z=[];base_rec=[]
    with torch.inference_mode():
        X=torch.tensor(((xx-ck['mx'])/ck['sx']).transpose(0,2,1),dtype=torch.float32)
        C=torch.tensor((ww-ck['mw'])/ck['sw'],dtype=torch.float32)
        for j in range(0,len(X),64):
            x,c=X[j:j+64],C[j:j+64]
            h=pipe.model.encode(context=x.reshape(-1,60),group_ids=torch.arange(len(x)).repeat_interleave(14))[0].last_hidden_state
            rec,mu,lv=head(h,c)
            Z.append(mu);base_rec.append(rec)
        Z=torch.cat(Z);ref=torch.cat(base_rec)
        z0=Z[:1715].mean(0)
        g,b=head.film(C).chunk(2,dim=-1)
        g0,b0=head.film(torch.zeros_like(C)).chunk(2,dim=-1)
        fixed=Z*(1+g0)+b0
        additive=(g-g0)*z0+(b-b0)
        interaction=(g-g0)*(Z-z0)
        def decode(v):
            return head.recon(head.from_latent(v).reshape(-1,14,768))
        recs=[decode(fixed+additive+interaction),decode(fixed+additive),decode(fixed)]
        err=(recs[0]-ref).abs().max().item()
        assert err<1e-4,err
        recs[0]=ref
        delta=(recs[0]-recs[1]).numpy()
        tot=(recs[0]-recs[2]).numpy()
        for name,mask in [('validation',slice(1715,2142)),('healthy',np.flatnonzero(Y==0)+2142),('early',np.flatnonzero(Y==1)+2142),('late',np.flatnonzero(Y==2)+2142)]:
            rms=lambda x:float(np.sqrt(np.mean(x[mask]**2)))
            mech.append(dict(seed=seed,stage=name,maxerr=err,rms_interaction=rms(delta),rms_condition=rms(tot),ratio=rms(delta)/rms(tot)))
        for label,rec in zip(labels,recs):
            scores=(X-rec).square().mean(2).amax(1).numpy()
            v,s=scores[1715:2142],scores[2142:]
            assert np.isfinite(scores).all()
            thresh=np.percentile(v.astype(float),99)
            rows.append(dict(seed=seed,arm=label,auc=roc_auc_score(Y>0,s),
                auc_early=roc_auc_score(Y[Y<2],s[Y<2]),
                auc_late=roc_auc_score(Y==2,s),p99=thresh,fpr=(s[Y==0]>thresh).mean(),
                early=(s[Y==1]>thresh).mean(),late=(s[Y==2]>thresh).mean()))
        pd.DataFrame(rows).to_csv(out/'diagnostic.csv',index=False,lineterminator='\n')
        pd.DataFrame(mech).to_csv(out/'interaction.csv',index=False,lineterminator='\n')
        print('done',seed,round(time.time()-start,1),[round(x['auc'],5) for x in rows[-3:]],flush=True)
print(pd.DataFrame(rows).groupby('arm').mean().round(5).to_string())
print(pd.DataFrame(mech).groupby('stage').mean().round(5).to_string())
