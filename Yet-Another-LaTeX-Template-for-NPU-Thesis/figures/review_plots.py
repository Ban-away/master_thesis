"""DS02 figures. Run from any directory with the original project layout."""
from pathlib import Path
import json
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as tick
from matplotlib.lines import Line2D

out = Path(__file__).resolve().parent
base = out.parents[2]
results = base / "方案与实验/实验结果"
g = results / "主配置消融_20261217"
raw = next(results.glob("三态C0*/raw_json"))
def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))
def save(fig, name):
    fig.savefig(out / ("review-" + name + ".pdf"), dpi=340)
    plt.close(fig)

plt.rcParams.update({"font.family":["Microsoft YaHei","DejaVu Sans"],"font.size":8.5,
    "axes.spines.top":False,"axes.spines.right":False,"axes.linewidth":.6,
    "axes.unicode_minus":False,"xtick.labelsize":8,"ytick.labelsize":8,
    "pdf.fonttype":42,"axes.axisbelow":True,"legend.frameon":False})
teal,ochre,blue="#15505A","#A84918","#486B99"
width=13.5/2.54
z=np.load(base/"1-中期考核/03_实验数据/sq_analysis_data.npz")
audit = base / "方案与实验/04_实验结果汇总/DS02_标签与基线复核_20261218"
windows = pd.read_csv(audit/"windows.csv").query("split=='test'")
assert np.array_equal(windows.unit, z["test_units"])
thr=np.percentile(z["val_scores_max"].astype(float),99)
fig,axes=plt.subplots(2,2,figsize=(width,3.48),sharex=True,sharey=True)
fig.subplots_adjust(left=.13,right=.98,top=.88,bottom=.19,hspace=.44,wspace=.13)
rates=[]
for ax,u in zip(axes.flat,[11,14,15,20]):
    mask=z["test_units"]==u
    s=z["test_scores_max"][mask].astype(float)
    y=windows.y.to_numpy()[mask].astype(bool)
    late=windows.late.to_numpy()[mask].astype(bool)
    n=len(s)
    cut=int(.05*n)
    t=np.percentile(s[:cut],99)
    x=np.arange(n)*100/n
    start=y.argmax()
    idx=np.flatnonzero(np.convolve((s>t).astype(int),np.ones(3),"valid")==3)+2
    idx=idx[idx>=cut+2]
    rates.append([(s[q]>thr).mean()*100 for q in [~y,y&~late,late]])
    ax.axvspan(0,5,color="#d5dfeb")
    ax.plot(x,np.log10(s),lw=.25,color=teal,alpha=.72,rasterized=True)
    ax.axhline(np.log10(thr),color="black",ls=":",lw=1)
    ax.axhline(np.log10(t),color=ochre,ls="--",lw=1)
    ax.axvline(x[start],color="#333333",lw=.9)
    if len(idx):
        k=idx[0]
        ax.plot(x[k],np.log10(s[k]),"o",ms=5,mec=ochre,mfc="white",mew=1.3)
    ann=f"{(idx[0]-start)/60:+.2f} h" if len(idx) else "未触发"
    ax.set_title(f"u{u}     {ann}",fontsize=9,loc="left",pad=3)
    ax.set(xticks=[0,25,50,75,100],xlim=(0,100),ylim=(-5,.75),yticks=[-4,-2,0])
fig.text(.53,.025,"运行进度 / %",ha="center")
fig.text(.014,.53,r"窗口分数的常用对数",rotation=90,va="center")
save(fig,"alarm")
fig,ax=plt.subplots(figsize=(width,2.58))
fig.subplots_adjust(left=.13,bottom=.13,right=.99,top=.82)
for i,(name,color,hatch) in enumerate(zip(["健康段","退化早段","退化晚段"],[blue,ochre,teal],["//","",".."])):
    bars=ax.bar(np.arange(4)+(i-1)*.27,np.array(rates)[:,i],width=.26,color=color,hatch=hatch,edgecolor="white",lw=.5,label=name)
    ax.bar_label(bars,fmt="%.1f",fontsize=7.4,padding=2)
ax.set(xticks=range(4),xticklabels=["u11","u14","u15","u20"],ylim=(0,116),ylabel="单窗越限率 / %",xlim=(-.5,3.5))
ax.grid(axis="y",alpha=.22)
ax.legend(loc="lower center",bbox_to_anchor=(.5,.98),ncol=3)
save(fig,"stages")

main=read(g/"T10_stats_recompute/g1_summary_recomputed.json")
pairtable = pd.read_csv(audit/"rescored.csv").query("unit=='all'").pivot(index='seed',columns='arm',values='score')
gain={"N-CMAPSS DS02":(pairtable["full"]-pairtable["no"]).dropna().tolist()}
for k,v in read(g/"G5_cross_dataset/summary/g5_maxp99_reextract.json")["datasets"].items():
    x,y=v["A_nofilm"]["per_seed"],v["D_film"]["per_seed"]
    gain["FDI-DS04" if k=="fdDS04" else "N-CMAPSS "+k]=[y[s]["paper5_full"]-x[s]["paper5_full"] for s in x if "paper5_full" in y.get(s,{})]
fig,ax=plt.subplots(figsize=(width,2.48))
fig.subplots_adjust(left=.28,bottom=.24,top=.97,right=.98)
for i,(key,v) in enumerate(gain.items()):
    ax.scatter(v,i+np.linspace(-.19,.19,len(v)),facecolor="white",edgecolor=teal,s=23)
    ax.scatter(np.mean(v),i,color=ochre,s=34,marker="D",zorder=5)
    ax.text(.103,i,f"{np.mean(v):+.4f}",ha="right",va="center",fontsize=8)
ax.set(xlim=(0,.105),ylim=(3.48,-.48),xticks=np.arange(0,.081,.02),yticks=range(4),yticklabels=gain.keys(),xlabel="综合得分差（完整调制减去无调制）")
ax.grid(axis="x",alpha=.22)
save(fig,"gain")

def series(pattern,metric):
    rows=[next(iter(read(k).values()))["all_score_results"]["max_P99"] for k in sorted(raw.rglob("p0_unified_"+pattern+"_s*.json"))]
    return [j[metric] for j in rows]
for kind,points,labels,states,field,caption in [
    ("ea5",["w300","w600","w1715"],["300","600","1715"],["ft","fz","rd"],"paper5_full","训练窗口数"),
    ("eb",["lr1e-3","lr5e-4","lr1e-4"],[r"$10^{-3}$",r"$5\times10^{-4}$",r"$10^{-4}$"],["ft","rd"],"paper5","编码器学习率"),
    ("hlr",["lr1e-3","lr5e-3","lr1e-2"],[r"$10^{-3}$",r"$5\times10^{-3}$",r"$10^{-2}$"],["ft","fz","rd"],"paper5","检测头学习率")]:
    fig,axs=plt.subplots(1,len(states),sharey=True,figsize=(width,2.35))
    fig.subplots_adjust(left=.13,bottom=.27,top=.84,right=.99,wspace=.12)
    for ax,st in zip(axs,states):
        color,name={"ft":(teal,"微调"),"fz":(blue,"冻结"),"rd":(ochre,"随机初始化")}[st]
        vals=[]; counts=[]
        for tag in points:
            if tag=="w1715":
                mean,n={"ft":(main["arms"]["full"]["paper5_full"]["mean"],5),"fz":(.8421,3),"rd":(.675,3)}[st]
            else:
                data=series(f"{kind}_{st}_{tag}",field)
                mean,n=np.mean(data),len(data)
            vals.append(mean);counts.append(n)
        print(kind,st,np.round(vals,4),counts)
        ax.plot(range(3),vals,"o-",color=color,lw=1.2,ms=4)
        for i,val in enumerate(vals):
            ax.annotate(f"{val:.3f}",(i,val),(0,6),textcoords="offset points",ha="center",fontsize=7.6)
        ax.set_xticks(range(3),[f"{l}\n({n}/{5 if kind=='ea5' else 3})" for l,n in zip(labels,counts)],fontsize=7.4)
        ax.set(xlim=(-.45,2.45),ylim={"ea5":(.59,.998),"eb":(.47,1.03),"hlr":(.75,.94)}[kind])
        ax.set_title(name,fontsize=9)
        ax.grid(axis="y",alpha=.25)
    axs[0].set_ylabel("综合得分")
    fig.text(.54,.02,caption+"（括号内为收敛次数与总次数之比）",ha="center",fontsize=8)
    save(fig,kind)

fig,ax=plt.subplots(1,2,figsize=(width,2.32))
fig.subplots_adjust(left=.12,bottom=.22,right=.98,top=.84,wspace=.38)
for a1,values,labels,title,upper in zip(ax,[[.787,.585],[.0115,.203,.077]],[["过渡态","稳态"],["正常","过渡态","稳态"]],["(a) 故障与正常的区分能力","(b) 平均超包络通道比例"],[1,.25]):
    bars=a1.bar(labels,values,width=.57,color=[blue,teal,ochre][-len(values):])
    a1.bar_label(bars,labels=[str(v) if upper==1 else f"{100*v:g}%" for v in values],padding=3,fontsize=8)
    a1.set_ylim(0,upper)
    a1.set_title(title,fontsize=8.5)
    a1.grid(axis="y",alpha=.25)
ax[0].set_ylabel("AUC")
ax[0].axhline(.5,ls="--",lw=.8,color="#444")
ax[1].yaxis.set_major_formatter(tick.PercentFormatter(1,decimals=0))
ax[1].yaxis.set_major_locator(tick.MultipleLocator(.05))

save(fig,"3w")

# Values and dispersion as reported in the C12 summary.
fig,axes=plt.subplots(1,2,figsize=(width,2.22),sharey=True)
fig.subplots_adjust(left=.205,right=.975,wspace=.14,bottom=.19,top=.82)
for ax,vs,err,name in zip(axes,[[.9812,.9818,.9878,.9831],[.0759,.0808,.2281,.0998]],[[.0033,.0036,.0002,.0032],[.0129,.0105,.0283,.0246]],["(a) 晚段 AUC","(b) 误报率"]):
    ax.errorbar(vs,range(4),xerr=err,fmt="o",color=teal,capsize=3,lw=1.1,ms=4.5)
    ax.grid(axis="x",alpha=.3)
    ax.set_title(name,fontsize=9)
    ax.set(ylim=(3.45,-.45),yticks=range(4),yticklabels=["自重构","下一窗预测","逐时刻预测","本文方法"])
axes[0].set(xticks=[.978,.982,.986,.990],xlim=(.976,.991))
axes[1].set(xticks=[0,.10,.20,.30],xlim=(0,.31))
save(fig,"targets")

src=read(results/"E3_工况处理四臂/e3_D_film_seed42.json")["all_scores"]
fig,axes=plt.subplots(2,2,figsize=(width,3.53))
fig.subplots_adjust(left=.115,right=.975,wspace=.32,hspace=.65,bottom=.16,top=.8)
for ax,metric,title in zip(axes.flat,["composite_5","f1","fpr","acc"],["(a) 早期消融得分","(b) F1 分数","(c) 误报率","(d) 准确率"]):
    for tag,label,col,mark in zip(["max","top3","latehalf","mean"],["通道最大值","前三通道均值","后半窗均值","全部均值"],[teal,ochre,blue,"#646464"],"os^D"):
        xx=[85,90,93,95,97,99]
        yy=[src[f"{tag}_P{j}"][metric] for j in xx]
        ax.plot(xx,yy,"-"+mark,label=label,c=col,lw=.95,ms=2.8)
        i=np.argmin(yy) if metric=="fpr" else np.argmax(yy)
        ax.plot(xx[i],yy[i],"o",mfc="white",mec=col,ms=5)
    ax.set_title(title,fontsize=8.5,pad=3)
    ax.set_xticks(xx)
    ax.grid(axis="y",alpha=.2)
    ax.tick_params(labelsize=7.2)
fig.legend(*axes[0,0].get_legend_handles_labels(),loc="upper center",ncol=4,fontsize=7.6,columnspacing=1,handlelength=1.6)
fig.text(.54,.02,"健康验证分数的百分位数",ha="center")
save(fig,"threshold")
