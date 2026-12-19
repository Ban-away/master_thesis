"""Layout-only rendering of archived figure data, no fitting or model evaluation."""
from pathlib import Path
import sys,json
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'guide_2025_2026-11-28'))
import source_nc_plots_guide as nc
import matplotlib.pyplot as plt
nc.style()
plt.rcParams.update({'font.size':9,'pdf.fonttype':42,'axes.linewidth':.6,'axes.unicode_minus':False})
colors=['#15505A','#A84918','#496A94']
def save(f,n):
    f.savefig(root/('layout-'+n+'.pdf'),bbox_inches='tight',pad_inches=.04,dpi=330)
    plt.close(f)
def render(f,name):
    for t in list(f.texts): t.remove()
    if name.startswith('nc05'):
        a,b,cb=f.axes
        for ax in (a,b):
            ax.images[0].set_clim(-1,1)
        for t in a.texts:
            if t.get_text().startswith(('+','-')):
                val=float(t.get_text())
                t.set_color('white' if val<-.64 or val>.91 else '#121212')
        b.texts[0].set_text('(b) 传感通道间的相关性')
        cb.set_yticks(np.arange(-1,1.01,.25))
        save(f,'correlation')
    if name.startswith('nc01'):
        for ax in f.axes:
            if ax.get_legend(): ax.get_legend().remove()
            if ax.get_ylabel()=='高度 alt / kft' and len(ax.lines):
                ax.lines[0].set_linestyle('-')
            if 'Mach' in ax.get_ylabel() and len(ax.lines):ax.lines[0].set_linestyle('--')
        save(f,'envelope')
    if name.startswith('nc02'):
        a,b,c,d=f.axes[:4]
        for line in b.lines:
            if 'LPT' in line.get_label():
                assert np.all(line.get_ydata()==0)
                line.set_visible(False);line.set_label('_skip')
        b.legend(loc='lower left',fontsize=9)
        b.texts[0].set_text('(b) 高压涡轮效率修正量（1 号与 2 号）')
        next(t for t in d.texts if t.get_text().startswith('(d)')).set_text('(d) DS01 高压涡轮效率修正幅值')
        save(f,'degradation')
nc.save=render
with plt.rc_context({'font.size':11.5}):
    nc.fig_nc05()
    nc.fig_nc01()
    nc.fig_nc02()

z=np.load(Path(nc.WORK)/'nc_cruise.npz',allow_pickle=True)
f=plt.figure(figsize=(6.05,4.55))
gs=f.add_gridspec(2,2,height_ratios=[1.65,1],wspace=.21,hspace=.59)
a=f.add_subplot(gs[0,0]);b=f.add_subplot(gs[0,1]);c=f.add_subplot(gs[1,:])
idx=np.argsort(z['r2'])
y=np.arange(len(idx))
for ax,values,title,fmt,lim in [(a,z['r2'][idx],'(a) 工况回归的判定系数','.3f',(.968,1.010)),(b,z['frac'][idx]*100,'(b) 两组均值差与通道全距之比','.2f',(0,4.42))]:
    ax.set_title(title,loc='left',fontsize=9)
    ax.set_xlim(*lim);ax.set_ylim(-.6,13.6)
    ax.set_yticks(y,[str(z['names'][i]) for i in idx],fontsize=7.6)
    ax.tick_params(length=2,labelsize=7.5)
    ax.grid(axis='x',alpha=.23)
    ax.spines[['top','right']].set_visible(False)
    color=colors[int(ax==b)]
    ax.scatter(values,y,s=10,c=color,zorder=3)
    for i,v in enumerate(values):ax.annotate(format(v,fmt),(v,i),xytext=(4,0),textcoords='offset points',fontsize=7,va='center')
a.set_xticks([.97,.98,.99,1.0])
a.set_xlabel('判定系数 $R^2$',fontsize=8)
b.set_xlabel('绝对均值差 / 通道全距（%）',fontsize=8)
for key,label,col,ls in [('t50_early','剩余寿命 ≥ 80 个循环',colors[0],'-'),('t50_late','剩余寿命 ≤ 20 个循环',colors[1],'--')]:
    v=z[key];c.hist(v,bins=np.arange(np.floor(min(z['t50_early'].min(),z['t50_late'].min())),np.ceil(max(z['t50_early'].max(),z['t50_late'].max()))+1),density=True,histtype='step',lw=1,ls=ls,label=label,color=col)
    c.axvline(v.mean(),color=col,ls=':',lw=.8,ymax=.7)
c.spines[['top','right']].set_visible(False)
c.set_title('(c) 巡航区间的低压涡轮出口温度分布（竖虚线表示组内均值）',loc='left',fontsize=9)
c.set_xlabel('低压涡轮出口温度 T50 / °R',fontsize=8)
c.set_ylabel('概率密度 / (°R)$^{-1}$',fontsize=8)
c.tick_params(labelsize=7.5)
c.legend(loc='upper center',ncol=2,fontsize=7.4)
c.set_ylim(0,.073)
save(f,'condition')

def read(n):
    return json.loads((root/'style_unified_2026-11-28/output'/f'fig5_{n}_data.json').read_text(encoding='utf8'))
def grouped(ax,vals,names,title,legend,suffix='',lim=1.18):
    y=np.arange(len(names))
    ax.set_yticks(y,names,fontsize=8)
    ax.set_title(title,loc='left',fontsize=9,pad=6)
    ax.tick_params(labelsize=7.8,length=2)
    if lim<2:ax.set_xticks([0,.25,.5,.75,1])
    ax.set_xlim(0,lim);ax.set_ylim(len(y)-.49,-.55)
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='x',alpha=.18);ax.set_axisbelow(True)
    h=.73/len(vals)
    for j,vs in enumerate(vals):
        bb=ax.barh(y+(j-(len(vals)-1)/2)*h,vs,height=h*.84,color=colors[j],label=legend[j])
        ax.bar_label(bb,padding=2,fmt='%.3f' if not suffix else '%.2f',fontsize=7.3)
    if len(vals)>1:ax.legend(loc='upper center',bbox_to_anchor=(.47,-.16),ncol=len(vals),fontsize=7.6,handlelength=1,handletextpad=.4,columnspacing=.8)
v=read(7)
f,((a,b),(c,e))=plt.subplots(2,2,figsize=(6.7,3.52),gridspec_kw={'wspace':.44,'hspace':.74,'height_ratios':[1,.67]})
for ax,k,t,lim in [(a,'auc','(a) 中位 AUC',1.28),(b,'fpr_percent','(b) 最高正常误报率 / %',33)]:
    grouped(ax,[v[m+'_'+k] for m in ('film','nofilm','arx')],['UCI-MGT','Independent'],t,['FiLM','无 FiLM','ARX'],'%' if ax==b else '',lim)
b.get_legend().remove(); a.get_legend().remove()
handles,labels=a.get_legend_handles_labels()
f.legend(handles,labels,loc='center',bbox_to_anchor=(.51,.46),ncol=3,fontsize=8.5)
pos=c.get_position();c.set_position([pos.x0,pos.y0,e.get_position().x1-pos.x0,pos.height]);e.remove()
c.barh(range(4),v['calibration_fpr_percent'],color=colors[2],height=.58)
c.set_yticks(range(4),['归纳式','标定 10%','标定 20%','标定 30%'],fontsize=8)
c.set_ylim(3.5,-.5);c.set_xlim(0,45);c.spines[['top','right']].set_visible(False)
c.set_title('(c) UCI-MGT 不同标定长度下的最高正常误报率 / %',fontsize=9,loc='left')
c.bar_label(c.containers[0],fmt='%.2f',padding=2,fontsize=7.5)
save(f,'dynamic')
v=read(8)
f,((a,b),(c,e))=plt.subplots(2,2,figsize=(6.7,3.92),gridspec_kw={'wspace':.49,'hspace':.81,'height_ratios':[1.3,.71]})
grouped(a,[v[k] for k in ('fdi_auc','fdi_top1','fdi_top3')],v['fdi_datasets'],'(a) FDI 检测与定位',['AUC','Top-1','Top-3'],lim=1.25)
grouped(b,[v[k] for k in ('aero_window_auc','aero_flight_auc')],['噪声 0','噪声 2','机组 B','B 噪声 3'],'(b) AeroEngine 检测性能',['窗口 AUC','飞行级 AUC'],lim=1.34)
pos=c.get_position();c.set_position([pos.x0,pos.y0,e.get_position().x1-pos.x0,pos.height]);e.remove()
c.bar(v['gt_targets'],v['gt_mean_nrmse_gain'],color=colors[0],width=.5)
c.set_ylim(0,.45);c.spines[['top','right']].set_visible(False)
c.set_title('(c) GT-SysID 各目标的平均 NRMSE 增益',fontsize=9,loc='left')
c.bar_label(c.containers[0],fmt='%.3f',padding=2,fontsize=8)
save(f,'auxiliary')
