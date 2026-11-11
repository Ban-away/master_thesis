import numpy as np, json, os

base = r'D:\Personal\wxw\西北工业大学\学习\0-毕业论文\1-中期考核\实验数据'
d = np.load(os.path.join(base, 'sq_analysis_data.npz'))
u = d['test_units']; s = d['test_scores_max']; yl = d['test_yl']; y = d['test_y']
thr = 0.0010165901621803641

print('keys:', list(d.keys()))
print('yl  range %.4f .. %.4f' % (yl.min(), yl.max()), 'yl[:6]=', np.round(yl[:6], 4))
print('y   unique', np.unique(y), 'count_pos', int(y.sum()))
print()
print('--- per unit: first window exceeding threshold (no k-confirmation) ---')
for unit in np.unique(u):
    m = (u == unit)
    n = int(m.sum())
    pos = np.where(m)[0]
    hit = s[pos] > thr
    if hit.any():
        li = int(np.argmax(hit))
        gi = int(pos[li])
        print('u%-3d n=%-6d first_local=%-6d first_global=%-6d score=%.6g  yl_at_first=%.4f  yl_min=%.4f yl_max=%.4f  pos_y=%d  first_pos_y_idx=%s'
              % (int(unit), n, li, gi, s[gi], yl[gi], yl[pos].min(), yl[pos].max(), int(y[pos].sum()),
                 int(np.argmax(y[pos]))))
    else:
        print('u%-3d n=%-6d NO EXCEED' % (int(unit), n))

print()
print('--- step offset: first_local * 60 ---')
for unit in np.unique(u):
    m = (u == unit); pos = np.where(m)[0]
    hit = s[pos] > thr
    if hit.any():
        li = int(np.argmax(hit))
        print('u%-3d first_step=%d  (%.2f h @1Hz)' % (int(unit), li * 60, li * 60 / 3600))

print()
dd_path = os.path.join(base, 'detection_delay.json')
if os.path.exists(dd_path):
    with open(dd_path) as f:
        dd = json.load(f)
    print('--- detection_delay.json ---')
    print(json.dumps(dd, ensure_ascii=False)[:2000])
else:
    print('no detection_delay.json in', base)
