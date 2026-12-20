"""Part A1 + A6: confound-robustness runs on the existing estimation sample.

Runs (all PPML, product-year + dest-year FE, cluster hs6 unless noted):
  R01  baseline re-estimate (sanity anchor, = old T1)
  R02-R07  drop one covered sector at a time (steel 72/73, aluminium 76,
           fertilisers 31, cement 25, hydrogen+other 26/28, electricity 2716)
  R08  baseline + war-exposure control: eu x post x s_rbu_1921 (pre-war
       2019-2021 EU import share from Russia, Belarus, Ukraine)
  R09  war control event study (i(year, cov_eu) + continuous war control)
  R10  quantity: baseline + war control
  R11  unit values (OLS log v/q), baseline spec
  R12  unit values + war control
  R13-R15  timing: post=2022+ only (baseline), post=2024+ alone (no ann),
           reporting-inclusive 2023+ (annual proxy for Oct-2023 start;
           quarterly data do NOT exist in BACI - annual only)
  R16  extensive margin: LPM on 1{v>0} (entry), baseline spec
Writes tidy tables to output/tables/ and appends to output/estimate_logA.txt.
"""
import pandas as pd, numpy as np, pyfixest as pf, sys

PANEL = 'data/clean/panel_india.parquet'
OUT = 'output/tables'
LOG = open('output/estimate_logA.txt', 'w')

panel = pd.read_parquet(PANEL,
    columns=['hs6','iso3','year','v_th_usd','q','eu','covered','carbon'])
panel = panel[panel['year'] >= 2013].copy()
for c in ['v_th_usd','q','carbon']:
    panel[c] = panel[c].astype('float32')

# --- war exposure control (script 08) ---
war = pd.read_csv('data/clean/war_exposure_hs6.csv', dtype={'hs6': str})
war['s_rbu'] = war['s_rbu_1921'].astype('float32')
war['hs6'] = war['hs6'].str.zfill(6)
panel = panel.merge(war[['hs6','s_rbu']], on='hs6', how='left')
panel['s_rbu'] = panel['s_rbu'].fillna(0.0)

# --- estimation sample (identical to 04: seed 42, 3x uncovered-nonEU) ---
rng = np.random.RandomState(42)
cov_mask = panel['covered'] == 1
eu_mask = panel['eu'] == 1
unex_nonEU = panel['hs6'][~cov_mask & ~eu_mask].unique()
cov_nonEU_prods = panel['hs6'][cov_mask & ~eu_mask].unique()
n_keep = min(len(unex_nonEU), 3 * len(cov_nonEU_prods))
keep_prods = set(rng.choice(unex_nonEU, size=n_keep, replace=False))
panel = panel[cov_mask | eu_mask | panel['hs6'].isin(keep_prods)].reset_index(drop=True)
print('estimation sample rows', len(panel)); LOG.write(f'estimation sample rows {len(panel)}\n')

panel['cov_eu'] = panel['covered'] * panel['eu']
panel['post22'] = (panel['year'] >= 2022).astype(int)
panel['post24'] = (panel['year'] >= 2024).astype(int)
panel['post23'] = (panel['year'] >= 2023).astype(int)  # reporting-inclusive (annual proxy)
panel['did22'] = panel['cov_eu'] * panel['post22']
panel['did24'] = panel['cov_eu'] * panel['post24']
panel['did23'] = panel['cov_eu'] * panel['post23']
panel['war_eu_post'] = panel['s_rbu'] * panel['eu'] * panel['post22']
panel['war_eu'] = panel['s_rbu'] * panel['eu']
panel['hs6'] = panel['hs6'].astype('category')
panel['iso3'] = panel['iso3'].astype('category')

def _exists(name):
    import os
    return os.path.exists(f'{OUT}/{name}.md')

def run(fml, name, data=None, vcov={'CRV1': 'hs6'}, note=''):
    import gc, os
    if os.path.exists(f'{OUT}/{name}.md'):
        print('='*80); print(name, 'SKIP (exists)'); return None
    d = panel if data is None else data
    fml = fml.replace('^', ':')
    m = pf.fepois(fml, data=d, vcov=vcov)
    m.coef()
    print('='*80, flush=True); print(name, note, flush=True)
    t = m.tidy()
    print(t, flush=True)
    t.to_markdown(f'{OUT}/{name}.md')
    LOG.write(f'\n==== {name} {note}\n{t.to_string()}\n'); LOG.flush()
    del m
    gc.collect()
    return None

def run_lin(fml, name, data=None, note=''):
    import gc, os, warnings
    if os.path.exists(f'{OUT}/{name}.md'):
        print('='*80); print(name, 'SKIP (exists)'); return None
    d = panel if data is None else data
    fml = fml.replace('^', ':')
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        m = pf.feols(fml, data=d, vcov={'CRV1': 'hs6'})
    print('='*80, flush=True); print(name, note, flush=True)
    t = m.tidy()
    print(t, flush=True)
    t.to_markdown(f'{OUT}/{name}.md')
    LOG.write(f'\n==== {name} {note}\n{t.to_string()}\n'); LOG.flush()
    del m
    gc.collect()
    return None

def guarded(fn, *a, **k):
    try:
        return fn(*a, **k)
    except MemoryError:
        print(f'MEMORY ERROR in {k.get("name", a[1] if len(a) > 1 else "?")} - skipped', flush=True)
        LOG.write(f'\n==== MEMORY ERROR {k.get("name", "")}\n')
    except Exception as e:
        print(f'FAILED {k.get("name", "")}: {str(e)[:150]}', flush=True)
        LOG.write(f'\n==== FAILED {k.get("name", "")}: {str(e)[:150]}\n')

# R01 anchor
guarded(run, 'v_th_usd ~ did22 + cov_eu | hs6^year + iso3^year', name='R01_baseline_anchor',
    note='= old T1')

# R02-R07 drop-one-sector
SECTORS = {'steel': ['72','73'], 'aluminium': ['76'], 'fertilisers': ['31'],
           'cement': ['25'], 'hydrogen_other': ['26','28'], 'electricity': ['2716']}
for sname, prefs in SECTORS.items():
    drop = panel['hs6'].astype(str).str.startswith(tuple(prefs))
    sub = panel[~drop]
    guarded(run, 'v_th_usd ~ did22 + cov_eu | hs6^year + iso3^year', name=f'R_drop_{sname}',
        data=sub, note=f'sample drops sector {sname} ({prefs})')

# R08 baseline + war control
guarded(run, 'v_th_usd ~ did22 + cov_eu + war_eu_post | hs6^year + iso3^year',
    name='R08_war_control', note='adds eu x post22 x prewar RU/BY/UA EU-import share')

# R09 war-control event study (ref 2020, 2021 explicit)
import gc
if not _exists('R09_war_event_study.md'):
    ev = panel.copy()
    ev['war_eu'] = ev['s_rbu'] * ev['eu']
    try:
        m9 = pf.fepois('v_th_usd ~ i(year, cov_eu, ref=2020) + i(year, war_eu, ref=2020) | hs6^year + iso3^year'.replace('^',':'),
                       data=ev, vcov={'CRV1': 'hs6'})
        print('='*80); print('R09_war_event_study', flush=True)
        t = m9.tidy(); print(t, flush=True)
        t.to_markdown(f'{OUT}/R09_war_event_study.md')
        LOG.write(f'\n==== R09_war_event_study\n{t.to_string()}\n'); LOG.flush()
    except Exception as e:
        print('R09 FAILED:', str(e)[:150], flush=True)
        LOG.write(f'\n==== R09 FAILED {str(e)[:150]}\n')
    del ev; gc.collect()

# R10 quantity + war control
guarded(run, 'q ~ did22 + cov_eu + war_eu_post | hs6^year + iso3^year', name='R10_qty_war')

# R11-R12 unit values (ln(v/q)), positive flows only
uv = panel[(panel['v_th_usd'] > 0) & (panel['q'] > 0)].copy()
uv['ln_uv'] = np.log(uv['v_th_usd'] / uv['q'])
guarded(run_lin, 'ln_uv ~ did22 + cov_eu | hs6^year + iso3^year', name='R11_unitvalue_base',
        data=uv, note='OLS log unit values, positive flows')
guarded(run_lin, 'ln_uv ~ did22 + cov_eu + war_eu_post | hs6^year + iso3^year',
        name='R12_unitvalue_war', data=uv)
del uv; gc.collect()

# R13-R15 timing
guarded(run, 'v_th_usd ~ did24 + cov_eu | hs6^year + iso3^year', name='R13_timing_2024only',
    note='post = 2024+ alone (no 2022-23 anticipation component)')
guarded(run, 'v_th_usd ~ did23 + cov_eu | hs6^year + iso3^year', name='R14_timing_2023plus',
    note='post = 2023+ (annual proxy for Oct-2023 reporting start)')
guarded(run, 'v_th_usd ~ did22 + did23 + cov_eu | hs6^year + iso3^year', name='R15_timing_22_23split',
    note='split 2023 increment from 2022 anticipation')

# R16 extensive margin (LPM entry)
panel['pos'] = (panel['v_th_usd'] > 0).astype('int8')
guarded(run_lin, 'pos ~ did22 + cov_eu | hs6^year + iso3^year', name='R16_extensive_LPM',
        note='LPM 1{v>0}, cluster hs6')

LOG.close()
print('DONE 09')
