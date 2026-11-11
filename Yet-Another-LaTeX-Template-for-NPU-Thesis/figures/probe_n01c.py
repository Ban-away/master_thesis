import numpy as np, os

base = r'D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据'
d = np.load(os.path.join(base, 'sq_analysis_data.npz'))
U = d['test_units']; SC = d['test_scores_max'].astype(float); Y = d['test_y']
VAL = d['val_scores_max'].astype(float)
THR_P99 = float(np.percentile(VAL, 99))


def first_alarm(sc, thr, k):
    above = sc > thr
    c = np.concatenate([[0], np.cumsum(~above)])
    for i in range(len(sc) - k + 1):
        if c[i + k] - c[i] == 0:
            return i
    return None


print('global P99 threshold from val = %.9f  (val n=%d)' % (THR_P99, len(VAL)))
print()
print('self-calibrated on each unit: threshold = P99 of that unit first r%% windows')
print(' r     unit  thr        k3_det(step,pct,inAnom,onset-det)      k5_det')
for r in (0.05, 0.10, 0.20, 0.30):
    for u in [11, 14, 15, 20]:
        m = U == u; sc = SC[m]; y = Y[m]; n = len(sc)
        b = int(n * r)
        thr = float(np.percentile(sc[:b], 99))
        onset = int(np.argmax(y))
        tail = sc[b:]
        out = []
        for k in (3, 5):
            det = first_alarm(tail, thr, k)
            if det is None:
                out.append('None')
            else:
                g = b + det
                out.append('(%d, %.1f%%, %s, %+d)' % (g, 100 * g / n, bool(y[g]), onset - g))
        print('%.2f  u%-3d %.3e  %-24s %s' % (r, u, thr, out[0], out[1]))
    print()

print('--- exceed rate in healthy region under each scheme (k irrelevant, per-window) ---')
for r in (0.05, 0.10, 0.20):
    for u in [11, 14, 15, 20]:
        m = U == u; sc = SC[m]; y = Y[m]; n = len(sc)
        b = int(n * r)
        thr = float(np.percentile(sc[:b], 99))
        h = ~y
        print('r=%.2f u%-3d healthy=%-5d exceed=%.2f%%' % (r, u, int(h.sum()), 100 * (sc[h] > thr).mean()))
