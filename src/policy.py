import pandas as pd
from zipfile import ZipFile

def policies():
    rows=[]
    with ZipFile('data/raw/wcpd.zip') as z:
        for n in z.namelist():
            if '/data/CO2/national/' not in n or not n.endswith('.csv'):
                continue
            d=pd.read_csv(z.open(n))
            ids=['tax_id','ets_id','ets_2_id']
            rows.append(d[['jurisdiction','year','tax','ets',*ids]].drop_duplicates())
    print(d.columns.tolist())
    return pd.concat(rows,ignore_index=True)

if __name__=='__main__':
    p=policies()
    print(p.groupby('jurisdiction').year.agg(['min','max','nunique']).value_counts())
    for c in ['tax','ets','tax_id','ets_id','ets_2_id']:
        print(c,p[c].unique())
    print(p.query('tax>0 and tax_id.isna() or ets>0 and ets_id.isna()').jurisdiction.unique())
    ow=pd.read_csv('data/raw/owid-co2-data.csv',usecols=['country','iso_code']).dropna().drop_duplicates()
    print(set(p.jurisdiction)-set(ow.country))
