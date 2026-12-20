"""Exploratory diagnostics, separate from the main estimator."""
if __package__:
    from .estimate import did, jack, summary, pd, np, T, P
else:
    from estimate import did, jack, summary, pd, np, T, P

def decomposition(d):
    assert (d.population>0).all()
    d=d.assign(log_population=np.log(d.population))
    rows=[]
    for col in ['total','y','log_population']:
        rows.append(dict(outcome=col,**did(d,out=col)))
    rows[0]['identity_residual']=rows[0]['att']-rows[1]['att']-rows[2]['att']
    return pd.DataFrame(rows)

def composition(d):
    rows=[]
    for iso,s in d[d.g>0].groupby('iso'):
        pre=s[s.year<s.g]
        def slope(v):
            return np.polyfit(pre.year,v,1)[0] if len(pre)>1 else np.nan
        rows.append(dict(iso=iso,country=s.country.iloc[0],g=s.g.iloc[0],years=len(pre),
                         mean_tonnes=pre.co2_per_capita.mean(),log_co2_pc_slope=slope(pre.y),
                         log_population_slope=slope(np.log(pre.population))))
    c=pd.DataFrame(rows).sort_values(['g','iso'])
    for col in ['mean_tonnes','log_population_slope','log_co2_pc_slope']:
        v=c[col]
        c[col+'_flag']=np.select([v.isna(),v<=v.quantile(.1),v>=v.quantile(.9)],
                                 ['insufficient','low','high'],default='middle')
    return c

def trends(d):
    v=d.pivot(index='iso',columns='year',values='y')
    years=v.columns.to_numpy()
    y=v.to_numpy()
    g=d.groupby('iso').g.first().reindex(v.index).to_numpy()
    def fit(drop):
        active=np.arange(len(g))!=drop
        control=np.nanmean(y[active&(g==0)],axis=0)
        num=den=0
        for h in np.unique(g[active&(g>0)]):
            a=y[active&(g==h)]
            count=np.isfinite(a).sum(0)
            use=count>0
            gap=np.nansum(a,axis=0)[use]/count[use]-control[use]
            t=years[use]-h
            w=np.sqrt(count[use])
            X=np.column_stack([np.ones(len(t)),t,t>=0])
            beta=np.linalg.lstsq(X*w[:,None],gap*w,rcond=None)[0]
            weight=count[use][t>=0].sum()
            num+=weight*beta[-1]
            den+=weight
        return num/den
    post=d[d.treated==1]
    result=summary(fit(-1),jack([fit(i) for i in range(len(g))]),len(g),sum(g>0),len(post))
    main=did(d)
    horizon=(post.year-post.g+1).mean()
    result.update(mean_horizon=horizon,drift_zero=main['att']/horizon,
                  drift_ci_touches_zero=main['high']/horizon)
    return result

def extrapolate(d):
    def fit(data):
        main,_,events=did(data,details=True)
        x=np.arange(-4,0)
        slope=x@np.array([r['att'] for r in events[:4]])/(x@x)
        post=data[data.treated==1]
        return main['att']-slope*(post.year-post.g+1).mean(),slope
    att,slope=fit(d)
    loo=[fit(d[d.iso!=i])[0] for i in d.iso.unique()]
    return dict(pre_slope=slope,**summary(att,jack(loo),len(loo),d[d.g>0].iso.nunique(),d.treated.sum()))

if __name__=='__main__':
    d=pd.read_csv(P)
    e=pd.read_csv(T/'events.csv')
    e[e.event.between(-5,-2)].to_csv(T/'pretrends.csv',index=False)
    composition(d).to_csv(T/'adopters.csv',index=False)
    decomposition(d).to_csv(T/'decomposition.csv',index=False)
    pd.DataFrame([trends(d)]).to_csv(T/'trend_sensitivity.csv',index=False)
    pd.DataFrame([extrapolate(d)]).to_csv(T/'extrapolation.csv',index=False)
