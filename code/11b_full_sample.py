"""Part A5 / I11: baseline PPML on the FULL sample (all uncovered non-EU cells,
no subsampling), 13,215,203 rows x 2013-2024. Memory-capped (ulimit) because
this machine has 3 GB RAM; fails fast with MemoryError instead of swapping."""
import pandas as pd, numpy as np, pyfixest as pf

panel = pd.read_parquet('data/clean/panel_india.parquet',
    columns=['hs6','iso3','year','v_th_usd','eu','covered'])
panel = panel[panel['year'] >= 2013].copy()
panel['v_th_usd'] = panel['v_th_usd'].astype('float32')
panel['cov_eu'] = panel['covered'] * panel['eu']
panel['did22'] = panel['cov_eu'] * (panel['year'] >= 2022).astype(int)
panel['hs6'] = panel['hs6'].astype('category')
panel['iso3'] = panel['iso3'].astype('category')
print('rows', len(panel), flush=True)
m = pf.fepois('v_th_usd ~ did22 + cov_eu | hs6^year + iso3^year'.replace('^', ':'),
              data=panel, vcov={'CRV1': 'hs6'})
m.coef()
t = m.tidy(); print(t, flush=True)
t.to_markdown('output/tables/I11_full_sample.md')
