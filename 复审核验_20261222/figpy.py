from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np,pandas as pd
from scipy.stats import t
out=Path(__file__).parent
d=pd.read_csv(out/'scores.csv').pivot(index='seed',columns='arm',values='score')
plt.rcParams.update({'font.sans-serif':['SimSun','Microsoft YaHei'], 'font.family':'sans-serif','font.size':10,'pdf.fonttype':42,'axes.unicode_minus':False,'axes.linewidth':.6})
fig,axs=plt.subplots(1,2,figsize=(6.15,2.77),sharey=True)
fig.subplots_adjust(left=.085,right=.983,top=.81,bottom=.22,wspace=.115)
for ax,k,title,c,m in zip(axs,('no','cnnae'),('(a) 相对无调制模型','(b) 相对 CNN-AE'),('#165380','#a34217'),('o','s')):
 delta=d.full-d[k];y=np.arange(5)
 ax.axvline(0,color='.22',linestyle='--',linewidth=.75)
 ax.axhline(4.6,color='.6',lw=.5)
 ax.hlines(y,0,delta,lw=1.2,color=c)
 ax.plot(delta,y,m,color=c,ms=4)
 dd=delta.dropna()
 ax.errorbar(dd.mean(),5.3,xerr=dd.sem()*t.ppf(.975,len(dd)-1),fmt='D',ms=4.8,capsize=3,color=c,linewidth=1.2)
 ax.set_yticks([0,1,2,3,4,5.3],['42','123','456','789','2024','均值'])
 ax.set_ylim(5.9,-.6)
 ax.set_xticks([-.03,0,.03,.06],['-0.03','0','0.03','0.06'])
 ax.set_xlim(-.037,.075)
 ax.set_title(title,fontsize=10,pad=8)
 ax.spines[['right','top']].set_visible(False)
 ax.tick_params(length=2.7,pad=3,labelsize=9)
 if k=='no':ax.text(.006,2,'对照未收敛',va='center',color='.28',fontsize=8.5)
fig.text(.534,.03,'综合得分差（完整模型减去参照模型）',ha='center')
fig.savefig('figures/healthy-pairs.pdf')

colors=['#135376','#377965','#ac4817']
models=['微调','冻结','随机初始化']
markers=['o','s','^']
def render(panel):
 fig,axes=plt.subplots(1,2,figsize=(6.15,2.88))
 fig.subplots_adjust(left=.10,right=.984,top=.75,bottom=.22,wspace=.31)
 for i,(ax,(title,ticks,values,inds,ylab,lims,step)) in enumerate(zip(axes,panel)):
  for k,y in zip(inds,values):
   ax.plot(range(3),y,color=colors[k],marker=markers[k],label=models[k],ms=4.5,linewidth=1.2,linestyle=['-','--','-.'][k])
  ax.set_xlim(-.19,2.19);ax.set_xticks(range(3),ticks)
  ax.set_yticks(np.arange(lims[0],lims[1]+.0001,step));ax.set_ylim(lims)
  ax.set_ylabel(ylab,fontsize=9.5,labelpad=3)
  ax.set_xlabel(['(a) ','(b) '][i]+title,labelpad=5,fontsize=9.5)
  ax.spines[['top','right']].set_visible(False)
  ax.tick_params(length=2.7,pad=3,labelsize=9)
  ax.grid(axis='y',linewidth=.45,color='.83');ax.set_axisbelow(True)
 fig.legend(*axes[1].get_legend_handles_labels(),loc='upper center',bbox_to_anchor=(.53,.975),frameon=False,ncol=3,fontsize=9.6)
 return fig
budget=[['300','600','1715']]*2
fig=render([('训练窗口数',budget[0],[[.877,.899,.922],[.852,.862,.842],[.717,.653,.675]],[0,1,2],'综合得分',(.6,1.),.1),('训练窗口数',budget[1],[[4,5,5],[5,5,3],[1,2,3]],[0,1,2],'收敛次数',(0,5.4),1)])
fig.savefig('figures/healthy-budget.pdf')
fig=render([('编码器学习率',[r'$10^{-4}$',r'$5\times10^{-4}$',r'$10^{-3}$'],[[.889,.899,.912],[.887,.515,.626]],[0,2],'综合得分',(.45,.95),.10),('检测头学习率',[r'$10^{-3}$',r'$5\times10^{-3}$',r'$10^{-2}$'],[[.894,.854,.852],[.894,.889,.896],[.885,.867,.793]],[0,1,2],'综合得分',(.75,.95),.05)])
fig.savefig('figures/healthy-learning.pdf')
