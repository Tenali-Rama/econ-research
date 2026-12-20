"""I12: baseline with a 10x control sample (closer to full), seeds 1/2/3.
Full-sample fit is infeasible on this machine (3 GB RAM; see log_11_full*.txt)."""
import pandas as pd, numpy as np, pyfixest as pf, gc, os

OUT = 'output/tables'
panel = pd.read_parquet('data/clean/panel_india.parquet',
    columns=['hs6','iso3','year','v_th_usd','eu','covered'])
panel = panel[panel['year'] >= 2013].copy()
panel['v_th_usd'] = panel['v_th_usd'].astype('float32')
cov_mask = panel['covered'] == 1
eu_mask = panel['eu'] == 1
unex = panel['hs6'][~cov_mask & ~eu_mask].unique()
cn = panel['hs6'][cov_mask & ~eu_mask].unique()
MULT = min(10, len(unex) // len(cn))

for seed in [1, 2, 3]:
    tag = f'I12_ctrl10x_seed{seed}'
    if os.path.exists(f'{OUT}/{tag}.md'):
        print(tag, 'SKIP'); continue
    rs = np.random.RandomState(seed)
    keep = set(rs.choice(unex, size=min(len(unex), MULT * len(cn)), replace=False))
    d = panel[cov_mask | eu_mask | panel['hs6'].isin(keep)].reset_index(drop=True)
    d['cov_eu'] = d['covered'] * d['eu']
    d['did22'] = d['cov_eu'] * (d['year'] >= 2022).astype(int)
    d['hs6'] = d['hs6'].astype('category')
    d['iso3'] = d['iso3'].astype('category')
    m = pf.fepois('v_th_usd ~ did22 + cov_eu | hs6^year + iso3^year'.replace('^', ':'),
                  data=d, vcov={'CRV1': 'hs6'})
    m.coef()
    t = m.tidy(); print('=' * 40, flush=True); print(tag, 'rows', len(d), flush=True)
    print(t, flush=True)
    t.to_markdown(f'{OUT}/{tag}.md')
    del d, m
    gc.collect()
print('DONE 12')
