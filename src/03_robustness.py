from estimate import *

d=pd.read_csv(P)
rows=[]
def add(label,data=d,**kw):
    rows.append(dict(spec=label,**did(data,**kw)))

add('Baseline')
add('Log GDP per capita',adjust=True)
add('Future controls',future=True)
for i in [3,4,5]: add(f'Advance {i} years',shift=i)
for label,years in [('Omit 2008–09',[2008,2009]),('Omit 2020',[2020]),('Omit both',[2008,2009,2020])]:
    add(label,d[~d.year.isin(years)])
add('Exclude EU ETS',d[d.eu==0])
add('Total CO2',out='total')
add('CO2 per GDP',out='intensity')
for iso in sorted(d[d.g>0].iso.unique()):
    add('Drop '+iso,d[d.iso!=iso])
rng=np.random.default_rng(cfg['seed'])
for i in range(cfg['draws']):
    add(f'Shuffle {i+1}',shuffle=rng)
pd.DataFrame(rows).to_csv(T/'robustness.csv',index=False)
