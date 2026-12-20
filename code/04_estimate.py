"""Estimation: PPML gravity triple-difference for CBAM anticipation/reporting effects.

Baseline equation (see paper methodology):
  X_pjt = exp( b1 DID_pjt + b2 (covered_p x EU_j) + FEp_t + FEj_t ) * e_pjt
  with FEp_t = product-year FE (absorbs covered x post, sector demand shocks)
       FEj_t = dest-year FE (absorbs EU x post, GDP, demand)
  DID = covered x EU x post  (post_ann: 2022+ after July 2021 proposal; post_rep: 2024+)
Cluster: product (hs6).
Event study: covered x EU x year dummies (ref 2021), 2013-2024.
Continuous: covered intensity: EU x post x carbon (default tCO2e/t).
"""
import pandas as pd, numpy as np
import pyfixest as pf

PANEL = 'data/clean/panel_india.parquet'
OUT = 'output/tables'

panel = pd.read_parquet(PANEL,
    columns=['hs6','iso3','year','v_th_usd','q','eu','covered','carbon','post_ann','post_rep','did_ann','did_rep'])
panel = panel[panel['year'] >= 2013].copy()
for c in ['v_th_usd','q','carbon']:
    panel[c] = panel[c].astype('float32')
panel['hs6'] = panel['hs6'].astype('category')
panel['iso3'] = panel['iso3'].astype('category')
panel['year'] = panel['year'].astype('int16')
print('rows', len(panel), 'mem GB', round(panel.memory_usage(deep=True).sum()/1e9, 2))

# --- computational sample (log D12): keep ALL eu cells, ALL covered cells, plus a
# fixed random sample of uncovered-nonEU HS6 products equal to 3x the covered-nonEU
# product count ---
rng = np.random.RandomState(42)
cov_mask = panel['covered'] == 1
eu_mask = panel['eu'] == 1
unex_nonEU = panel['hs6'][~cov_mask & ~eu_mask].unique()
cov_nonEU_prods = panel['hs6'][cov_mask & ~eu_mask].unique()
n_keep = min(len(unex_nonEU), 3 * len(cov_nonEU_prods))
keep_prods = set(rng.choice(unex_nonEU, size=n_keep, replace=False))
ctrl_mask = panel['hs6'].isin(keep_prods)
panel = panel[cov_mask | eu_mask | ctrl_mask].reset_index(drop=True)
print('estimation sample rows', len(panel), flush=True)

panel['cov_eu'] = panel['covered'] * panel['eu']




def run(fml, name, data=None):
    import os
    if os.path.exists(f'{OUT}/{name}.md'):
        print('='*80); print(name, 'SKIP (exists)')
        return None
    d = panel if data is None else data
    fml = fml.replace('^', ':')
    m = pf.fepois(fml, data=d, vcov={'CRV1': 'hs6'})
    m.coef()  # estimate
    print('='*80); print(name, flush=True)
    print(m.tidy(), flush=True)
    m.tidy().to_markdown(f'{OUT}/{name}.md')
    return m

# Baseline triple-diff, announcement window
m1 = run('v_th_usd ~ did_ann + cov_eu | hs6^year + iso3^year', 'T1_baseline_ann')
# Reporting window
m2 = run('v_th_usd ~ did_rep + did_ann + cov_eu | hs6^year + iso3^year', 'T2_baseline_rep')

# Quantity margin (tonnes)
m3 = run('q ~ did_ann + cov_eu | hs6^year + iso3^year', 'T3_quantity_ann')

# Continuous treatment: carbon intensity
panel['postc_ann'] = panel['eu'] * panel['post_ann'] * panel['carbon']
panel['cov_postc'] = panel['cov_eu'] * panel['carbon']
m4 = run('v_th_usd ~ postc_ann + cov_postc | hs6^year + iso3^year', 'T4_continuous_ann')

# Event study (interactive est with year dummies) via linearization: DID for each year
import os
if not os.path.exists(f'{OUT}/T5_event_study.md'):
    ev = panel.copy()
    fml_ev = 'v_th_usd ~ i(year, cov_eu, ref=2021) | hs6:year + iso3:year'
    m5 = pf.fepois(fml_ev, data=ev, vcov={'CRV1': 'hs6'})
    print('='*80); print('EVENT STUDY', flush=True); print(m5.tidy(), flush=True)
    m5.tidy().to_markdown(f'{OUT}/T5_event_study.md')

# Robustness: placebo date (post 2018 fake)
panel['placebo'] = panel['covered'] * panel['eu'] * (panel['year'] >= 2018).astype('int8')
m6 = run('v_th_usd ~ placebo + cov_eu | hs6^year + iso3^year', 'T6_placebo2018')

# alternative clustering: dest
if not os.path.exists(f'{OUT}/T7_cluster_dest.md'):
    m7 = pf.fepois('v_th_usd ~ did_ann + cov_eu | hs6:year + iso3:year',
                   data=panel, vcov={'CRV1': 'iso3'})
    print('='*80); print('cluster by dest', flush=True); print(m7.tidy(), flush=True)
    m7.tidy().to_markdown(f'{OUT}/T7_cluster_dest.md')

# Robustness: drop top-5 value products
if not os.path.exists(f'{OUT}/T8_droptop.md'):
    top = panel.groupby('hs6')['v_th_usd'].sum().nlargest(5).index
    sub = panel[~panel['hs6'].isin(top)]
    m8 = pf.fepois('v_th_usd ~ did_ann + cov_eu | hs6:year + iso3:year', data=sub, vcov={'CRV1': 'hs6'})
    print('='*80); print('drop top products', flush=True); print(m8.tidy(), flush=True)
    m8.tidy().to_markdown(f'{OUT}/T8_droptop.md')

print('DONE')

# T9: EU-only sample robustness (all EU cells, covered vs uncovered products)
import os as _os
if not _os.path.exists(f'{OUT}/T9_euonly.md'):
    sub_eu = panel[panel['eu'] == 1].copy()
    sub_eu['cov_post'] = sub_eu['covered'] * sub_eu['post_ann']
    m9 = pf.fepois('v_th_usd ~ cov_post | hs6 + iso3 + year', data=sub_eu, vcov={'CRV1': 'hs6'})
    print('='*80); print('EU-only sample', flush=True); print(m9.tidy(), flush=True)
    m9.tidy().to_markdown(f'{OUT}/T9_euonly.md')
print('DONE9')
