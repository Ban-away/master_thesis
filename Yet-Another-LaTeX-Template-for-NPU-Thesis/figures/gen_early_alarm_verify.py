# -*- coding: utf-8 -*-
import numpy as np, glob, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
for fp in [r"C:\Windows\Fonts\simhei.ttf"]:
    if os.path.exists(fp): font_manager.fontManager.addfont(fp)
plt.rcParams["font.family"]="SimHei"; plt.rcParams["axes.unicode_minus"]=False
root=r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文"
f=[x for x in glob.glob(os.path.join(root,"**","attn_eval_data.npz"),recursive=True) if "site-packages" not in x][0]
d=np.load(f,allow_pickle=True)
ts=d["test_scores_max"]; y=d["test_y"]; yl=d["test_yl"]; u=d["test_units"]
vs=d["val_scores_max"]; thr=np.percentile(vs,99)
TEAL="#1f4b52"; GOLD="#c08a3e"; RED="#9a4a4a"; GREY="#8a8a8a"
units=[11,14,15,20]
fig,axes=plt.subplots(4,1,figsize=(13.5/2.54*2.2,10),sharex=False)
fig.subplots_adjust(hspace=0.55,left=0.09,right=0.97,top=0.93,bottom=0.07)
for ax,un in zip(axes,units):
    m=u==un; s=ts[m]; yy=y[m]; ll=yl[m]
    x=np.arange(len(s))
    onset=int(np.argmax(yy)) if yy.any() else len(s)
    early=yy&~ll; late=ll
    # 背景分区
    ax.axvspan(0,onset,color="#eef3f0",zorder=0)
    ax.axvspan(onset,onset+int(early.sum()),color="#f7efe0",zorder=0)
    ax.axvspan(onset+int(early.sum()),len(s),color="#f6e6e6",zorder=0)
    # 分数曲线(log)
    ax.plot(x,np.maximum(s,1e-4),color=TEAL,lw=0.6,zorder=2)
    ax.axhline(thr,color=GREY,ls="--",lw=0.8,zorder=3)
    ax.axvline(onset,color=GOLD,lw=1.0,zorder=3)
    # 早期告警点
    ea=early&(s>=thr)
    ax.scatter(x[ea],s[ea],color=RED,s=10,zorder=4,label=f"早期告警 {ea.sum()}窗")
    ax.set_yscale("log")
    ax.set_ylabel("重构误差",fontsize=10.4)
    ax.set_title(f"机组 {un}：早期告警 {ea.sum()} / 早段 {early.sum()} 窗（越线率 {ea.sum()/max(early.sum(),1):.0%}）",fontsize=11.6)
    ax.tick_params(labelsize=9.4)
    for sp in ["top","right"]: ax.spines[sp].set_visible(False)
    for sp in ["left","bottom"]: ax.spines[sp].set_color(GREY); ax.spines[sp].set_linewidth(0.7)
    ax.grid(color="#eaeaea",lw=0.6,zorder=0)
    ax.legend(fontsize=9.4,loc="upper left",frameon=False)
axes[-1].set_xlabel("窗口序号",fontsize=11.6)
fig.suptitle(f"早期缓慢退化告警核验（阈值=验证P99={thr:.4f}；绿=健康 黄=早段 红=晚段；金线=退化起点）",fontsize=12)
out=r"D:\Personal\wxw\西北工业大学\学习\0-毕业论文\2-论文过程\Yet-Another-LaTeX-Template-for-NPU-Thesis\figures\fig-early-alarm-verify.png"
fig.savefig(out,dpi=330); print("saved",out)
# 统计
print("阈值",round(thr,5))
for un in units:
    m=u==un; s=ts[m]; yy=y[m]; ll=yl[m]; early=yy&~ll
    ea=early&(s>=thr)
    print(f"机组{un}: 早段{early.sum()} 早期告警{ea.sum()} 越线率{ea.sum()/max(early.sum(),1):.2f} 健康尖峰max{s[~yy].max():.3f}")
