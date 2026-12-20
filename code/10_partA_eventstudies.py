"""Part A2 + A3 + A4 event studies / decomposition / carbon gradient.

Usage: python 10_partA_eventstudies.py <job>
Jobs (each run in a fresh process, resume-safe via output-file existence):
  E01_event_ref2020        E02_event_drop2021     E04_2021_partly_treated
  E03_event_ref2021        E05_2021_fully_treated
  E06_decomp_EUonly        E07_decomp_nonEUonly
  E08_decomp_EUonly_ref2020  E09_decomp_nonEUonly_ref2020
  E10_event_terciles       E11_event_gradient     E12_gradient_sectorFE
  E_grad_drop_steel ... E_grad_drop_electricity
All PPML, cluster hs6. Logs appended to output/estimate_logA.txt.
"""
import pandas as pd, numpy as np, pyfixest as pf, sys, os, gc

PANEL = 'data/clean/panel_india.parquet'
OUT = 'output/tables'
LOG = open('output/estimate_logA.txt', 'a')
job = sys.argv[1]

panel = pd.read_parquet(PANEL,
    columns=['hs6','iso3','year','v_th_usd','eu','covered','carbon'])
panel = panel[panel['year'] >= 2013].copy()
for c in ['v_th_usd','carbon']:
    panel[c] = panel[c].astype('float32')

rng = np.random.RandomState(42)
cov_mask = panel['covered'] == 1
eu_mask = panel['eu'] == 1
unex_nonEU = panel['hs6'][~cov_mask & ~eu_mask].unique()
cov_nonEU_prods = panel['hs6'][cov_mask & ~eu_mask].unique()
keep_prods = set(rng.choice(unex_nonEU, size=min(len(unex_nonEU), 3 * len(cov_nonEU_prods)), replace=False))
panel = panel[cov_mask | eu_mask | panel['hs6'].isin(keep_prods)].reset_index(drop=True)
del cov_mask, eu_mask, unex_nonEU, cov_nonEU_prods, keep_prods, rng

panel['cov_eu'] = panel['covered'] * panel['eu']
panel['cov_eu_c'] = panel['cov_eu'] * panel['carbon'].fillna(0)
panel['did21'] = panel['cov_eu'] * (panel['year'] >= 2021).astype(int)
cov_c = panel.loc[panel['covered'] == 1, 'carbon'].dropna()
q1, q2 = cov_c.quantile([1/3, 2/3])
panel['cterc'] = np.where(panel['covered'] == 0, 0,
                  np.where(panel['carbon'] <= q1, 1,
                  np.where(panel['carbon'] <= q2, 2, 3))).astype('int8')
panel['cov_eu_t1'] = panel['cov_eu'] * (panel['cterc'] == 1)
panel['cov_eu_t2'] = panel['cov_eu'] * (panel['cterc'] == 2)
panel['cov_eu_t3'] = panel['cov_eu'] * (panel['cterc'] == 3)
panel['hs2'] = panel['hs6'].astype(str).str[:2]
panel['year'] = panel['year'].astype('int16')
panel['hs6'] = panel['hs6'].astype('category')
panel['iso3'] = panel['iso3'].astype('category')
del cov_c
gc.collect()
print('sample rows', len(panel), 'tercile cuts', q1, q2, flush=True)

JOBS = {
 'E01_event_ref2020':      ('v_th_usd ~ i(year, cov_eu, ref=2020) | hs6^year + iso3^year', None, 'ref 2020; 2021 reported'),
 'E02_event_drop2021':     ('v_th_usd ~ i(year, cov_eu, ref=2020) | hs6^year + iso3^year', panel[panel['year'] != 2021], '2021 excluded from sample'),
 'E03_event_ref2021':      ('v_th_usd ~ i(year, cov_eu, ref=2021) | hs6^year + iso3^year', None, '= old T5, for comparison'),
 'E05_2021_fully_treated': ('v_th_usd ~ did21 + cov_eu | hs6^year + iso3^year', None, 'post = 2021+ (2021 pooled with post)'),
 'E06_decomp_EUonly':      ('v_th_usd ~ i(year, covered, ref=2021) | hs6 + iso3 + year', panel[panel['eu'] == 1], 'EU dests only, covered vs uncovered, ref 2021, three-way FE'),
 'E07_decomp_nonEUonly':   ('v_th_usd ~ i(year, covered, ref=2021) | hs6 + iso3 + year', panel[panel['eu'] == 0], 'non-EU dests only, ref 2021, three-way FE'),
 'E08_decomp_EUonly_ref2020':   ('v_th_usd ~ i(year, covered, ref=2020) | hs6 + iso3 + year', panel[panel['eu'] == 1], 'EU only, ref 2020, three-way FE'),
 'E09_decomp_nonEUonly_ref2020': ('v_th_usd ~ i(year, covered, ref=2020) | hs6 + iso3 + year', panel[panel['eu'] == 0], 'non-EU only, ref 2020, three-way FE'),
 'E10a_event_tercile_low':  ('v_th_usd ~ i(year, cov_eu_t1, ref=2020) | hs6^year + iso3^year', None, 'low-carbon tercile event study, ref 2020'),
 'E10b_event_tercile_mid':  ('v_th_usd ~ i(year, cov_eu_t2, ref=2020) | hs6^year + iso3^year', None, 'mid-carbon tercile event study, ref 2020'),
 'E10c_event_tercile_high': ('v_th_usd ~ i(year, cov_eu_t3, ref=2020) | hs6^year + iso3^year', None, 'high-carbon tercile event study, ref 2020'),
 'E11_event_gradient':     ('v_th_usd ~ i(year, cov_eu, ref=2020) + i(year, cov_eu_c, ref=2020) | hs6^year + iso3^year', None, 'continuous gradient event study'),
 'E12_gradient_sectorFE':  ('v_th_usd ~ eu_post_c + cov_eu_c + cov_post + cov_eu | hs2^year + iso3^year', None, 'gradient with HS2 x year FE'),
}
SECTORS = {'steel': ['72','73'], 'aluminium': ['76'], 'fertilisers': ['31'],
           'cement': ['25'], 'hydrogen_other': ['26','28'], 'electricity': ['2716']}
for sname, prefs in SECTORS.items():
    JOBS[f'E_grad_drop_{sname}'] = (
        'v_th_usd ~ eu_post_c + cov_eu_c + cov_post + cov_eu | hs2^year + iso3^year',
        None, f'gradient, drop sector {sname}')

if job == 'E04_2021_partly_treated':
    if os.path.exists(f'{OUT}/{job}.md'):
        print('SKIP'); sys.exit()
    p = panel.copy()
    p['did_half'] = p['cov_eu'] * ((p['year'] >= 2022).astype(int) + 0.5 * (p['year'] == 2021))
    m = pf.fepois('v_th_usd ~ did_half + cov_eu | hs6^year + iso3^year'.replace('^', ':'),
                  data=p, vcov={'CRV1': 'hs6'})
    m.coef(); t = m.tidy(); print(t, flush=True)
    t.to_markdown(f'{OUT}/{job}.md')
    LOG.write(f'\n==== {job} 2021 weighted 0.5\n{t.to_string()}\n'); LOG.close(); sys.exit()
elif job == 'E12_gradient_sectorFE' or job.startswith('E_grad_drop'):
    p = panel.copy()
    p['eu_post_c'] = p['eu'] * (p['year'] >= 2022).astype(int) * p['carbon'].fillna(0)
    p['cov_post'] = p['covered'] * (p['year'] >= 2022).astype(int)
    panel = p
    del p

if job not in JOBS:
    print('unknown job', job); sys.exit(1)
fml, data, note = JOBS[job]
if job.startswith('E_grad_drop'):
    drop = panel['hs6'].astype(str).str.startswith(tuple(SECTORS[job.replace('E_grad_drop_','')]))
    panel = panel[~drop].reset_index(drop=True)
    print('dropped', job, 'rows', len(panel), flush=True)
if os.path.exists(f'{OUT}/{job}.md'):
    print(job, 'SKIP'); LOG.close(); sys.exit()
m = pf.fepois(fml.replace('^', ':'), data=panel if data is None else data, vcov={'CRV1': 'hs6'})
m.coef()
t = m.tidy(); print('='*80, flush=True); print(job, note, flush=True)
print(t, flush=True)
t.to_markdown(f'{OUT}/{job}.md')
LOG.write(f'\n==== {job} {note}\n{t.to_string()}\n')
LOG.close()
