if __package__:
    from .common import *
else:
    from common import *
from scipy.stats import chi2

def summary(att,se,n,nt,obs):
    return dict(att=att,se=se,low=att-1.96*se,high=att+1.96*se,clusters=n,adopters=nt,obs=obs)

def jack(v):
    n=len(v)
    return np.std(v,axis=0)*np.sqrt(n-1)

def did(d,out='y',future=False,adjust=False,shift=0,details=False,shuffle=None):
    v=d.pivot(index='iso',columns='year',values=out)
    g=d.groupby('iso').g.first().reindex(v.index).to_numpy().copy()
    if shuffle is not None:
        g=shuffle.permutation(g)
    y=v.to_numpy()
    if adjust:
        x=d.pivot(index='iso',columns='year',values='income').reindex_like(v).to_numpy()
        y=np.where(np.isfinite(x),y,np.nan)
    n=len(g)
    years=v.columns.to_numpy()
    cells=[]
    for h in np.unique(g[g>0]):
        base=h-shift-1
        if base not in years: continue
        delta=y-y[:,years==base]
        valid=np.isfinite(delta)
        treated=(g[:,None]==h)&valid
        control=(g[:,None]==0)&valid
        if future:
            control |= (g[:,None]>np.maximum(years,base))&(g[:,None]!=h)&valid
        event=years-base-1
        keep=(treated.sum(0)>0)&(control.sum(0)>2)&(event>=(-5 if details else 0))
        if shift: keep &= years<h
        if not keep.any(): continue
        # Row zero uses all countries. Other rows delete one country each.
        def sums(z):
            z=np.vstack([np.zeros(keep.sum()),np.where(valid,z,0)[:,keep]])
            return z.sum(0)-z
        nc=sums(control)
        nt=sums(treated)
        cy=sums(control*delta)/nc
        diff=sums(treated*delta)-nt*cy
        if adjust:
            dx=x-x[:,years==base]
            cx=sums(control*dx)/nc
            slope=(sums(control*dx*delta)-nc*cx*cy)/(sums(control*dx**2)-nc*cx**2)
            diff-=slope*(sums(treated*dx)-nt*cx)
        for i,e in enumerate(event[keep]):
            cells.append((h,e,diff[:,i],nt[:,i],(treated|control)[:,keep][:,i],treated[:,keep][:,i]))
    def pool(group):
        num=sum(c[2] for c in group)
        den=sum(c[3] for c in group)
        use=np.any([c[4] for c in group],0)
        nt=np.any([c[5] for c in group],0).sum()
        est=np.divide(num,den,out=np.full_like(num,np.nan),where=den>0)
        se=jack(est[1:][use])
        return summary(est[0],se,use.sum(),nt,int(den[0])),est[1:]
    post=[c for c in cells if c[1]>=0]
    overall=pool(post)[0]
    if not details: return overall
    cohorts=[dict(g=h,**pool([c for c in post if c[0]==h])[0]) for h in sorted(set(c[0] for c in post))]
    events=[]
    leads=[]
    for e in range(-5,11):
        r,loo=pool([c for c in cells if c[1]==e])
        events.append(dict(event=e,**r))
        if e<-1: leads.append(loo)
    cov=np.cov(leads,bias=True)*(n-1)
    q=np.array([r['att'] for r in events[:4]])
    w=q@np.linalg.pinv(cov)@q
    df=np.linalg.matrix_rank(cov)
    overall.update(wald=w,df=df,p=chi2.sf(w,df))
    return overall,cohorts,events

def twfe(d):
    z=d[['treated','y']].astype(float)
    for _ in range(100):
        old=z
        for k in ['iso','year']:
            z=z-z.groupby(d[k]).transform('mean')
        if (z-old).abs().max().max()<1e-12: break
    x,y=z.treated,z.y
    b=x@y/(x@x)
    score=(x*(y-b*x)).groupby(d.iso).sum()
    n=len(score)
    se=np.linalg.norm(score)/(x@x)*np.sqrt(n/(n-1))
    return summary(b,se,n,d[d.g>0].iso.nunique(),len(d))
