from estimate import *

d=pd.read_csv(P)
check(d)
r,c,e=did(d,details=True)
for name,rows in [('att_overall',[dict(model='Group-time',**r),dict(model='TWFE',**twfe(d))]),('att_by_cohort',c),('events',e)]:
    pd.DataFrame(rows).to_csv(T/(name+'.csv'),index=False)
