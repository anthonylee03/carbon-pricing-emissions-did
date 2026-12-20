from common import *
from policy import policies

a,b=cfg['start'],cfg['end']
p=policies()
assert p.tax.eq(p.tax_id.notna()).all()
assert p.ets.eq(p.ets_id.notna() | p.ets_2_id.notna()).all()
assert p.groupby('jurisdiction').year.max().min()>=b
s=p.melt(['jurisdiction','year'],['tax_id','ets_id','ets_2_id'],value_name='scheme').dropna().drop_duplicates()
eu=set(s.loc[s.scheme=='eu_ets','jurisdiction'])
s=s[s.scheme!='eu_ets']
first=s.groupby('jurisdiction').year.min()
s.groupby(['jurisdiction','scheme']).year.agg(['min','max','nunique']).to_csv(T/'scheme_spans.csv')
gaps=[]
for (j,k),d in s.groupby(['jurisdiction','scheme']):
    for t in sorted(set(d.year)):
        if t<b and t+1 not in set(d.year):
            gaps.append([j,k,t+1])
pd.DataFrame(gaps,columns=['jurisdiction','scheme','first_absent']).to_csv(T/'possible_interruptions.csv',index=False)
ow=pd.read_csv('data/raw/owid-co2-data.csv',usecols=['country','year','iso_code','population','gdp','co2','co2_per_capita','co2_per_gdp']).rename(columns={'iso_code':'iso'})
ow=ow[ow.iso.str.fullmatch('[A-Z]{3}',na=False)&ow.year.between(a,b)]
mapping=pd.read_csv('config/country_name_map.csv').set_index('jurisdiction').iso
assert mapping.is_unique
missing=[]
excluded=[]
panels=[]
for j in sorted(p.jurisdiction.unique()):
    iso=mapping.get(j)
    d=ow[ow.iso==iso].copy()
    g=first.get(j,0)
    reasons=[]
    if d.empty:
        missing.append([j,'No verified OWID ISO match'])
        reasons.append('unmatched')
    else:
        for col,v in [('y',d.co2_per_capita),('total',d.co2),('intensity',d.co2_per_gdp),('income',d.gdp/d.population)]:
            d[col]=np.log(v.where((v>0)&np.isfinite(v)))
        if not d.population.median()>=cfg['population']: reasons.append('population')
        d=d.dropna(subset=['y'])
        if len(d)<cfg['coverage']*(b-a+1): reasons.append('coverage')
        if g and g<=a: reasons.append('already treated')
        elif g and (g-1 not in set(d.year) or not (d.year>=g).any()): reasons.append('missing baseline/post')
    if reasons:
        excluded.append([j,' | '.join(reasons)])
    else:
        panels.append(d.assign(g=g,treated=((g>0)&(d.year>=g)).astype(int),eu=int(j in eu)))
for name,rows in [('unmatched_countries',missing),('sample_exclusions',excluded)]:
    pd.DataFrame(rows,columns=['jurisdiction','reason']).to_csv(T/(name+'.csv'),index=False)
panel=pd.concat(panels).sort_values(['iso','year'])
check(panel)
panel.to_csv(P,index=False)
counts=panel.groupby('g').iso.nunique()
print(counts)
counts.to_csv(T/'cohorts.csv',header=['countries'])
