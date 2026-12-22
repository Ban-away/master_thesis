from pathlib import Path
import numpy as np
import pandas as pd
import h5py
from sklearn.cluster import KMeans
from sklearn.metrics import roc_auc_score, average_precision_score, f1_score, precision_score
from threadpoolctl import threadpool_limits

out = Path(__file__).parent
base = Path('D:/Development/paper')
data = np.load(base/'code/docs/V5/实验数据/sq_analysis_data.npz')
z = np.load('P1A_strict/raw_scores/p1a_full_s42.npz')
units = z['units']
assert np.array_equal(units, data['test_units'])
y, late = z['y'].astype(bool), z['yl'].astype(bool)
early = y & ~late
print('label changes', (y != data['test_y']).sum(), (late != data['test_yl']).sum())
# Verify archived condition order up to the training-set affine transform.
cond = []
with h5py.File(base/'data/main/N-CMAPSS/data_set/N-CMAPSS_DS02-006.h5') as h:
    for u in (11,14,15,20):
        part = 'test' if u in h['A_test'][:,0] else 'dev'
        group = h['A_'+part][:,0]
        idx = np.flatnonzero(group == u)
        w = h['W_'+part][idx[0]:idx[-1]+1,:4].astype('float32')
        cond.extend(w[t-59:t+1].mean(0) for t in z['wt'][units==u])
def scale(x):
    x = np.asarray(x, dtype=float)
    return (x-x.mean(0))/x.std(0)
err = np.abs(scale(cond)-scale(data['test_conds'])).max()
print('condition alignment', err)
assert err < 0.0001
v, t = data['val_sq_sensor'], data['test_sq_sensor']
assert v.shape == (427,14) and t.shape == (33692,14)
assert np.array_equal(t.max(1), data['test_scores_max'])
inv = 1/(v.mean(0)+1e-8)
inv /= inv.sum()
std = v.std(0)+1e-8
rows = []
def evaluate(rule, score, threshold=None, mask=None):
    if mask is None:
        mask = np.ones(len(y), bool)
    r = dict(rule=rule, n=int(mask.sum()), auc=roc_auc_score(y[mask],score[mask]),
             late_auc=roc_auc_score(late[mask],score[mask]))
    if threshold is not None:
        pred = score > threshold
        fpr = pred[~y].mean()
        sc = np.mean([r['late_auc'],average_precision_score(y,score),precision_score(y,pred),
                      f1_score(y,pred),1-fpr])
        r.update(score=sc, fpr=fpr, early=pred[early].mean(), late=pred[late].mean())
    rows.append(r)
with threadpool_limits(limits=1):
    model = KMeans(n_clusters=5,random_state=42,n_init=10).fit(data['val_conds'])
    cv = model.labels_
    ct = model.predict(data['test_conds'])
print('validation sizes', np.bincount(cv))
for name, fn in [('max',lambda x:x.max(1)), ('inv',lambda x:(x*inv).sum(1)),
                 ('scale',lambda x:(x/std).mean(1))]:
    vs, ts = fn(v), fn(t)
    th = np.percentile(vs,99)
    evaluate(name,ts,th)
    if name != 'inv':
        thresholds = [np.percentile(vs[cv==i],99) if (cv==i).sum()>10 else th for i in range(5)]
        evaluate(name+'_cluster',ts,np.array(thresholds)[ct])
# Use the same post-calibration interval for every temporal comparator.
s = t.max(1).astype(float)
keep = np.zeros(len(y),bool)
zz, rz, dz = np.zeros((3,len(s)))
for u in np.unique(units):
    i = np.flatnonzero(units==u)
    keep[i[300:]] = True
    assert not y[i[:300]].any()
    x = s[i]
    def norm(a):
        return (a-a[:300].mean())/(a[:300].std()+1e-8)
    zz[i] = norm(x)
    med = np.median(x[:300])
    rz[i] = (x-med)/(np.median(abs(x[:300]-med))*1.4826+1e-8)
    b = pd.Series(x).ewm(alpha=.05,adjust=False).mean().to_numpy()
    dz[i] = norm(x-b)
for key,x in [('raw',s),('z',zz),('mad',rz),('ewma_z',dz),('fusion',(zz+dz)/2)]:
    evaluate(key,x,mask=keep)
frame = pd.DataFrame(rows)
print(frame.round(6).to_string(index=False))
frame.to_csv(out/'postprocess.csv',index=False,lineterminator='\n')
