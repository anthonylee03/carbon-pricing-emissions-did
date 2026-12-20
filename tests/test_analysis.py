from src.estimate import did,twfe,check,pd,np
import pytest

def synthetic():
    rows=[]
    for i,g in enumerate([0]*8+[2006]*3+[2010]*4):
        for t in range(2000,2022):
            on=int(g>0 and t>=g)
            rows.append([str(i),t,g,on,i/5+np.sin(t)+on*np.log(.95)])
    return pd.DataFrame(rows,columns=['iso','year','g','treated','y'])

def test_recover():
    d=synthetic()
    for r in [did(d),twfe(d)]:
        assert abs(r['att']-np.log(.95))<1e-6

def test_integrity():
    d=synthetic()
    check(d)
    with pytest.raises(AssertionError): check(pd.concat([d,d.iloc[:1]]))

def test_absorbing():
    d=synthetic()
    d.loc[d.index[-1],'treated']=0
    with pytest.raises(AssertionError): check(d)

def test_seed():
    d=synthetic()
    def draws():
        rng=np.random.default_rng(31415)
        return [did(d,shuffle=rng)['att'] for _ in range(5)]
    assert draws()==draws() and len(set(draws()))>1

def test_dynamic():
    d=synthetic()
    d.y+=np.maximum(d.year-d.g,0)*d.treated*.02
    truth=np.log(.95)+.02*(d.year-d.g)[d.treated==1].mean()
    assert abs(did(d)['att']-truth)<1e-6
    assert abs(twfe(d)['att']-truth)>.001

if __name__=='__main__':
    d=synthetic()
    pd.DataFrame([dict(model=name,target=np.log(.95),estimate=f(d)['att'],error=f(d)['att']-np.log(.95)) for name,f in [('Group-time',did),('TWFE',twfe)]]).to_csv('outputs/tables/simulation.csv',index=False)

def test_population_decomposition():
    from src.explore import decomposition
    d=synthetic()
    d['population']=np.exp(12+.01*(d.year-2000)+np.log(.95)*d.treated)
    d['total']=d.y+np.log(d.population)-np.log(1e6)
    tab=decomposition(d).set_index('outcome')
    assert abs(tab.loc['log_population','att']-np.log(.95))<1e-6
    assert abs(tab.loc['total','identity_residual'])<1e-6
