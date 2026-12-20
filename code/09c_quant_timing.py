"""R10-R16 (fresh processes): quantity+war, unit values, timing, extensive margin.
Also resume-safe. Run each block; if killed, rerun - completed tables skipped."""
import pandas as pd, numpy as np, pyfixest as pf, gc, os, warnings

OUT = 'output/tables'
panel = pd.read_parquet('data/clean/panel_india.parquet',
    columns=['hs6','iso3','year','v_th_usd','q','eu','covered'])
panel = panel[panel['year'] >= 2013].copy()
for c in ['v_th_usd', 'q']:
    panel[c] = panel[c].astype('float32')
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
panel['post22'] = (panel['year'] >= 2022).astype(int)
panel['post24'] = (panel['year'] >= 2024).astype(int)
panel['post23'] = (panel['year'] >= 2023).astype(int)
panel['did22'] = panel['cov_eu'] * panel['post22']
panel['did24'] = panel['cov_eu'] * panel['post24']
panel['did23'] = panel['cov_eu'] * panel['post23']
panel['war_eu_post'] = panel['s_rbu'] * panel['eu'] * panel['post22']
panel['hs6'] = panel['hs6'].astype('category')
panel['iso3'] = panel['iso3'].astype('category')
del war, cov_mask, eu_mask, unex, cn, keep
gc.collect()

def go(fml, name, note='', data=None, lin=False):
    if os.path.exists(f'{OUT}/{name}.md'):
        print(name, 'SKIP'); return
    fml = fml.replace('^', ':')
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            m = (pf.feols if lin else pf.fepois)(fml, data=panel if data is None else data,
                                                vcov={'CRV1': 'hs6'})
        m.coef()
        t = m.tidy(); print('=' * 40, flush=True); print(name, note, flush=True)
        print(t, flush=True)
        t.to_markdown(f'{OUT}/{name}.md')
    except Exception as e:
        print(f'FAILED {name}: {str(e)[:150]}', flush=True)
    gc.collect()

# R10
go('q ~ did22 + cov_eu + war_eu_post | hs6^year + iso3^year', 'R10_qty_war',
   'quantity margin with war control')
# R11-R12 unit values
uv = panel[(panel['v_th_usd'] > 0) & (panel['q'] > 0)].copy()
uv['ln_uv'] = np.log(uv['v_th_usd'] / uv['q'])
go('ln_uv ~ did22 + cov_eu | hs6^year + iso3^year', 'R11_unitvalue_base',
   'OLS log unit values', data=uv, lin=True)
go('ln_uv ~ did22 + cov_eu + war_eu_post | hs6^year + iso3^year', 'R12_unitvalue_war',
   'OLS log unit values + war control', data=uv, lin=True)
del uv; gc.collect()
# R13-R15 timing
go('v_th_usd ~ did24 + cov_eu | hs6^year + iso3^year', 'R13_timing_2024only',
   'post = 2024+ alone')
go('v_th_usd ~ did23 + cov_eu | hs6^year + iso3^year', 'R14_timing_2023plus',
   'post = 2023+ (annual proxy for Oct-2023 reporting start)')
go('v_th_usd ~ did22 + did23 + cov_eu | hs6^year + iso3^year', 'R15_timing_22_23split',
   'split 2023 increment')
# R16 extensive margin
panel['pos'] = (panel['v_th_usd'] > 0).astype('int8')
go('pos ~ did22 + cov_eu | hs6^year + iso3^year', 'R16_extensive_LPM',
   'LPM 1{v>0}', lin=True)
print('DONE 09c')
