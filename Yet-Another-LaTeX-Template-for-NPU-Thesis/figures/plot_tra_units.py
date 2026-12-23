from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

# Run from 2-论文过程/Yet-Another-LaTeX-Template-for-NPU-Thesis
source=Path('../../方案与实验/实验结果/主配置消融_20261217/codex_tail_20261221/tra_dist.npz')
q=dict(np.load(source))
plt.rcParams.update({'font.family':['Times New Roman','SimSun'],'font.size':10.2,'axes.unicode_minus':False,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'axes.linewidth':.8,'xtick.direction':'in','ytick.direction':'in','axes.axisbelow':True})
fig,axes=plt.subplots(1,2,figsize=(6.1,2.95),layout='constrained')
train=q['tr']
test=q['te'][q['y']==0]
assert len(train)==1710 and len(test)==10347
cut=np.percentile(train[:,2],75)
assert (test[:,2]>cut).sum()==2369
for b,arr,title in zip(axes,[train,test],['（a）健康训练窗口','（b）健康测试窗口']):
    b.scatter(arr[:,1],arr[:,2],s=4,alpha=.27,lw=0,c='#185383',rasterized=True)
    b.axhline(cut,lw=1,ls='--',color='#b44e25')
    b.set_xlabel('油门杆位置均值 / %')
    b.set_ylabel('油门杆位置极差（百分点）')
    b.set_title(title,fontsize=10)
    b.grid(axis='y',color='.86',lw=.5)
    b.set_xlim(20,90)
    b.set_ylim(-1,max(train[:,2].max(),test[:,2].max())+2)
fig.savefig('figures/evidence-tra.pdf',bbox_inches='tight',pad_inches=.05,dpi=300)
plt.close(fig)
