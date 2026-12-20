"""Clean 2018 placebo: restrict sample to <= 2021 so the fake post window
(2018-2021) does not overlap the true post period (2022-2024)."""
import pandas as pd, numpy as np
import pyfixest as pf

panel = pd.read_parquet('data/clean/panel_india.parquet',
    columns=['hs6','iso3','year','v_th_usd','eu','covered'])
panel = panel[(panel['year'] >= 2013) & (panel['year'] <= 2021)].copy()
panel['v_th_usd'] = panel['v_th_usd'].astype('float32')
panel['hs6'] = panel['hs6'].astype('category')
panel['iso3'] = panel['iso3'].astype('category')

rng = np.random.RandomState(42)
cov_mask = panel['covered'] == 1
eu_mask = panel['eu'] == 1
unex_nonEU = panel['hs6'][~cov_mask & ~eu_mask].unique()
cov_nonEU_prods = panel['hs6'][cov_mask & ~eu_mask].unique()
n_keep = min(len(unex_nonEU), 3 * len(cov_nonEU_prods))
keep_prods = set(rng.choice(unex_nonEU, size=n_keep, replace=False))
panel = panel[cov_mask | eu_mask | panel['hs6'].isin(keep_prods)].reset_index(drop=True)

panel['cov_eu'] = panel['covered'] * panel['eu']
panel['placebo'] = panel['cov_eu'] * (panel['year'] >= 2018).astype('int8')
m = pf.fepois('v_th_usd ~ placebo + cov_eu | hs6:year + iso3:year',
              data=panel, vcov={'CRV1': 'hs6'})
print('rows', len(panel))
print(m.tidy())
m.tidy().to_markdown('output/tables/T6b_placebo2018_clean.md')
