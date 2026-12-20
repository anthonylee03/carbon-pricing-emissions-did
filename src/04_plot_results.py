from common import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

blue,red,ink='#006998','#BB4800','#173449'
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
                     'axes.edgecolor':'#a1b1ba','text.color':ink,'axes.labelcolor':ink,
                     'xtick.color':ink,'ytick.color':ink,'font.size':10,'ytick.major.size':0})
d=pd.read_csv(P)
r=pd.read_csv(T/'robustness.csv')
base=r.iloc[0]
def start(h=5):
    fig,ax=plt.subplots(figsize=(9,h))
    ax.set_axisbelow(True)
    return fig,ax

def save(i,title,note):
    h=fig.get_figheight()
    fig.suptitle(f'{i:02}   {title}',x=.04,y=1-.16/h,ha='left',fontsize=16,weight='bold')
    fig.text(.04,1-.64/h,note,fontsize=10)
    fig.text(.04,.17/h,f'Base panel   {len(d):,} country-years  /  {d.iso.nunique()} country clusters  /  {d[d.g>0].iso.nunique()} adopters      •      OWID CO2 + WCPD v2025.0.0',fontsize=9)
    fig.tight_layout(rect=(.025,.42/h,.97,1-.78/h))
    fig.savefig(f'outputs/figures/Fig{i}.png',dpi=240)
    plt.close(fig)

fig,ax=start(9)
c=d[d.g>0].drop_duplicates('iso').sort_values(['g','country'])
ax.grid(axis='x',alpha=.2)
ax.hlines(c.country,1990,c.g,color='#b7d6e2')
ax.scatter(c.g,c.country,color=blue)
for row in c.itertuples(): ax.text(row.g+.55,row.country,str(row.g),va='center',fontsize=9)
ax.set_xlim(1990,2025)
ax.invert_yaxis()
save(1,'First recorded national carbon pricing','First sector or fuel covered by a national tax or ETS in the estimation sample. EU ETS alone is excluded.')

fig,ax=start(5.6)
e=pd.read_csv(T/'events.csv')
ax.axvspan(-5.5,-.5,color='#e1eff5')
ax.text(-3,.16,"Pre-adoption",ha="center",weight="bold",color=ink)
ax.axhline(0,color=ink,lw=.9)
ax.axvline(-.5,color=ink,ls=':',lw=1)
ax.errorbar(e.event,e.att,yerr=e.se*1.96,fmt='o-',capsize=3,color=blue)
ax.scatter(-1,0,color=red,zorder=5)
ax.set(xticks=e.event,xlim=(-5.5,10.5),xlabel='Years relative to first coverage',ylabel='Log CO2 per person relative to year −1')
save(2,'Emissions around adoption','Shading marks pre-adoption years. Bars show pointwise 95% intervals. The orange point is the reference.')

def forest(tab,labels):
    ax.axvline(0,c=ink,lw=1)
    ax.grid(axis='x',alpha=.2)
    for i,t in enumerate(tab.itertuples()):
        ax.errorbar(t.att,i,xerr=t.se*1.96,fmt='o',color=red if i==0 else blue,capsize=3)
        ax.text(1.02,i,f'{t.att:+.3f}    {int(t.adopters):2} / {int(t.clusters)}',transform=ax.get_yaxis_transform(),va='center',family='monospace',fontsize=9)
    ax.set_yticks(range(len(tab)),labels)
    ax.set_ylim(len(tab)-.5,-.5)
    ax.set_xlabel('Estimate in log points with 95% interval')

fig,ax=start(3.5)
m=pd.read_csv(T/'att_overall.csv')
forest(m,m.model)
save(3,'Two estimates of the adoption association','Orange marks the group-time estimate. Right columns give the estimate and adopters / clusters.')

fig,ax=start(13)
s=r[~r.spec.str.startswith('Shuffle')]
forest(s,s.spec)
ax.axvline(base.att,color=red,ls=':',lw=1)
drops=s[s.spec.str.startswith("Drop ")]
assert len(drops)==d[d.g>0].iso.nunique()
save(4,"Sensitivity to design choices",f"Leave-one-out range {drops.att.min():.3f} to {drops.att.max():.3f}. Right columns show estimates and adopters / clusters.")

fig,ax=start()
z=r[r.spec.str.startswith('Shuffle')].att
ax.hist(z,bins=30,color=blue,edgecolor='white')
ax.axvline(base.att,color=red,lw=2,label=f'Observed estimate  {base.att:.3f}')
ax.legend(frameon=False)
ax.set(xlabel='Group-time estimate in log points',ylabel='Number of assignments')
save(5,'Random reassignment of adoption years',f'{len(z)} permutations preserve cohort sizes and reassign never-adopter status. The comparison is descriptive.')

fig,ax=start(5.5)
pop=d.pivot(index='iso',columns='year',values='population').dropna()
groups=d.groupby('iso').g.first().reindex(pop.index)
for mask,label,color in [(groups>0,'Adopters',blue),(groups==0,'Never adopters',red)]:
    sub=pop.loc[mask]
    idx=100*np.exp(np.log(sub.div(sub.iloc[:,0],axis=0)).mean())
    ax.plot(idx.index,idx,lw=2.5,color=color,label=f'{label} ({len(sub)})')
ax.set(xlabel='Calendar year',ylabel='Population index (1990 = 100)')
ax.grid(axis='y',alpha=.2)
ax.legend(frameon=False)
d=d[d.iso.isin(pop.index)]
save(6,'Population growth by adoption status','Exploratory • Geometric mean of country indices for complete histories. Groups are fixed across years.')
