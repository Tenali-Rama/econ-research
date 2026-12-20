"""R09 (fresh process): war-control event study, ref 2020."""
import pandas as pd, numpy as np, pyfixest as pf, gc

panel = pd.read_parquet('data/clean/panel_india.parquet',
    columns=['hs6','iso3','year','v_th_usd','eu','covered'])
panel = panel[panel['year'] >= 2013].copy()
panel['v_th_usd'] = panel['v_th_usd'].astype('float32')
rng = np.random.RandomState(42)
cov_mask = panel['covered'] == 1
eu_mask = panel['eu'] == 1
unex = panel['hs6'][~cov_mask & ~eu_mask].unique()
cn = panel['hs6'][cov_mask & ~eu_mask].unique()
keep = set(rng.choice(unex, size=min(len(unex), 3 * len(cn)), replace=False))
panel = panel[cov_mask | eu_mask | panel['hs6'].isin(keep)].reset_index(drop=True)
war = pd.read_csv('data/clean/war_exposure_hs6.csv', dtype={'hs6': str})
war['hs6'] = war['hs6'].str.zfill(6)
panel = panel.merge(war[['hs6', 's_rbu_1921']], on='hs6', how='left')
panel['s_rbu'] = panel['s_rbu_1921'].fillna(0.0).astype('float32')
panel['cov_eu'] = panel['covered'] * panel['eu']
panel['war_eu'] = panel['s_rbu'] * panel['eu']
panel['hs6'] = panel['hs6'].astype('category')
panel['iso3'] = panel['iso3'].astype('category')
del war, cov_mask, eu_mask, unex, cn, keep
gc.collect()
m = pf.fepois('v_th_usd ~ i(year, cov_eu, ref=2020) + i(year, war_eu, ref=2020) | hs6^year + iso3^year'.replace('^', ':'),
              data=panel, vcov={'CRV1': 'hs6'})
m.coef()
t = m.tidy(); print(t, flush=True)
t.to_markdown('output/tables/R09_war_event_study.md')
