import pandas as pd
import numpy as np
import yaml
from pathlib import Path

T=Path('outputs/tables')
P=Path('data/processed/panel.csv')
cfg=yaml.safe_load(Path('config/params.yaml').read_text())
for folder in [T,P.parent,Path('outputs/figures')]:
    folder.mkdir(exist_ok=True, parents=True)

def check(d):
    assert not d.duplicated(['iso','year']).any()
    assert d.groupby('iso').g.nunique().eq(1).all()
    assert d.sort_values('year').groupby('iso').treated.diff().dropna().ge(0).all()
    assert d.treated.eq((d.g>0)&(d.year>=d.g)).all()
