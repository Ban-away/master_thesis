import numpy as np, json, os

base = r'D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据'
d = np.load(os.path.join(base, 'sq_analysis_data.npz'))
U = d['test_units']; SC = d['test_scores_max'].astype(float)
Y = d['test_y']; YL = d['test_yl']
print('dtypes:', Y.dtype, YL.dtype, '| Y sum', int(Y.sum()), '| YL sum', int(YL.sum()))
thr = 0.0010165901621803641


def first_alarm(sc, thr, k):
    above = sc > thr
    c = np.concatenate([[0], np.cumsum(~above)])
    for i in range(len(sc) - k + 1):
        if c[i + k] - c[i] == 0:
            return i
    return None


print()
print('unit  n      onset  onset%%  anomaly_ratio   k=1(det,pct,inAnom,onset-det)   k=3   k=5')
for u in [11, 14, 15, 20]:
    m = U == u
    n = int(m.sum())
    sc = SC[m]; y = Y[m]
    onset = int(np.argmax(y))
    row = ['u%d' % u, '%d' % n, '%d' % onset, '%.1f%%' % (100 * onset / n), '%.2f' % y.mean()]
    for k in (1, 3, 5):
        det = first_alarm(sc, thr, k)
        if det is None:
            row.append('k%d=None' % k)
        else:
            row.append('k%d=(%d, %.2f%%, %s, %+d)' % (k, det, 100 * det / n, bool(y[det]), onset - det))
    print('  '.join(row))

print()
print('--- how many windows exceed threshold inside healthy (Y==False) region ---')
for u in [11, 14, 15, 20]:
    m = U == u
    sc = SC[m]; y = Y[m]
    h = ~y
    print('u%-3d healthy_windows=%-6d exceed_in_healthy=%-5d (%.2f%%)  exceed_total=%d'
          % (u, int(h.sum()), int((sc[h] > thr).sum()), 100 * (sc[h] > thr).mean(),
             int((sc > thr).sum())))

print()
print('--- if alarm restricted to anomaly region only (first k-consecutive inside Y==True) ---')
for u in [11, 14, 15, 20]:
    m = U == u
    sc = SC[m]; y = Y[m]
    onset = int(np.argmax(y))
    for k in (1, 3, 5):
        det = first_alarm(sc[onset:], thr, k)
        print('u%-3d k=%d  det_in_anom=%s  onset-det=%s' % (u, k, det, (0 - det) if det is not None else None))

print()
p = os.path.join(base, 'detection_delay.json')
print('exists', os.path.exists(p))
if os.path.exists(p):
    with open(p) as f:
        print(json.dumps(json.load(f), ensure_ascii=False)[:1500])
