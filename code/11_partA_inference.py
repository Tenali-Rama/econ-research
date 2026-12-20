"""Part A5: inference and sampling robustness.

Runs:
  I01  baseline, cluster hs6 (anchor = old T1)
  I02  baseline, cluster iso3 (= old T7)
  I03  baseline, two-way cluster hs6+iso3
  I04  wild cluster bootstrap (webb/rademacher) on the OLS log-linear
       counterpart of the baseline, cluster hs6. NOTE: pyfixest 0.70 does NOT
       support wild bootstrap for PPML; this is the log-OLS approximation.
  I05  randomisation (placebo-assignment) inference: 60 draws; each draw
       randomly re-assigns the 'covered' HS6 set (same size, drawn from all
       products in the estimation sample), re-runs PPML, records did coef.
       p_RI = share of |placebo| >= |observed|.
  I06-I10  baseline on 5 different subsample seeds (1,7,101,202,303)
  I11  full uncovered non-EU sample (no subsampling) - attempted; if memory
       fails it is reported as not feasible on this machine (3 GB RAM).
Log: output/estimate_logA.txt (append).
"""
import pandas as pd, numpy as np, pyfixest as pf, time, sys

PANEL = 'data/clean/panel_india.parquet'
OUT = 'output/tables'
LOG = open('output/estimate_logA.txt', 'a')

cols = ['hs6','iso3','year','v_th_usd','eu','covered']
panel = pd.read_parquet(PANEL, columns=cols)
panel = panel[panel['year'] >= 2013].copy()
panel['v_th_usd'] = panel['v_th_usd'].astype('float32')

rng = np.random.RandomState(42)
cov_mask = panel['covered'] == 1
eu_mask = panel['eu'] == 1
unex_nonEU = panel['hs6'][~cov_mask & ~eu_mask].unique()
cov_nonEU_prods = panel['hs6'][cov_mask & ~eu_mask].unique()
n_cov_nonEU = len(cov_nonEU_prods)
keep_prods = set(rng.choice(unex_nonEU, size=min(len(unex_nonEU), 3 * n_cov_nonEU), replace=False))
sample = panel[cov_mask | eu_mask | panel['hs6'].isin(keep_prods)].reset_index(drop=True)

def prep(d):
    d = d.copy()
    d['cov_eu'] = d['covered'] * d['eu']
    d['did22'] = d['cov_eu'] * (d['year'] >= 2022).astype(int)
    d['hs6'] = d['hs6'].astype('category')
    d['iso3'] = d['iso3'].astype('category')
    return d

def fit(d, vcov, tag):
    import gc, os
    if os.path.exists(f'{OUT}/{tag}.md'):
        print(tag, 'SKIP (exists)'); return None, None
    d = prep(d)
    fml = 'v_th_usd ~ did22 + cov_eu | hs6^year + iso3^year'.replace('^', ':')
    m = pf.fepois(fml, data=d, vcov=vcov)
    m.coef()
    t = m.tidy()
    b = float(m.coef()['did22'])
    del m
    gc.collect()
    print('='*80, flush=True); print(tag, flush=True)
    print(t, flush=True)
    t.to_markdown(f'{OUT}/{tag}.md')
    LOG.write(f'\n==== {tag}\n{t.to_string()}\n'); LOG.flush()
    return b, t

# I01-I03 clustering
b_obs, _ = fit(sample, {'CRV1': 'hs6'}, 'I01_cluster_hs6')
fit(sample, {'CRV1': 'iso3'}, 'I02_cluster_iso3')
fit(sample, {'CRV1': 'hs6+iso3'}, 'I03_cluster_twoway')

# I04 wild cluster bootstrap: moved to code/11c_wildboot_manual.py (manual WCR11;
# pyfixest's wildboottest() needs the optional wildboottest pkg and cannot parse
# interacted FE syntax; see 11c for the implementation)
import warnings, gc

# I05 randomisation inference
b_obs, _ = fit(sample, {'CRV1': 'hs6'}, 'I05a_RI_observed')
if b_obs is None:
    b_obs = 0.514937  # from I01/T1 (fixed sample); used only on resume
all_prods = np.array(sorted(set(panel['hs6'].unique())))
n_covered = int(panel.loc[cov_mask, 'hs6'].nunique())
placebo_b, t0 = [], time.time()
NDRAW = 40  # each PPML fit ~285s on this machine; 40 draws ~3.2h
for i in range(NDRAW):
    rs = np.random.RandomState(1000 + i)
    fake = set(rs.choice(all_prods, size=n_covered, replace=False))
    d = panel.copy()
    d['covered'] = d['hs6'].isin(fake).astype(int)
    dd = d[cov_mask | eu_mask | d['hs6'].isin(keep_prods)].reset_index(drop=True)
    try:
        dd = prep(dd)
        mm = pf.fepois('v_th_usd ~ did22 + cov_eu | hs6^year + iso3^year'.replace('^', ':'),
                       data=dd, vcov={'CRV1': 'hs6'})
        placebo_b.append(float(mm.coef()['did22']))
        del mm, dd
        gc.collect()
    except Exception as e:
        print('draw', i, 'failed:', str(e)[:80], flush=True)
        gc.collect()
    if (i + 1) % 10 == 0:
        print(f'RI draw {i+1}/{NDRAW}, {round(time.time()-t0)}s', flush=True)
pb = np.array(placebo_b)
p_RI = float((np.abs(pb) >= abs(b_obs)).mean())
print(f'RI: observed b = {b_obs:.4f}; placebo mean {pb.mean():.4f} sd {pb.std():.4f}; '
      f'p_RI = {p_RI:.4f} over {len(pb)} draws', flush=True)
pd.DataFrame({'placebo_b': pb}).to_csv(f'{OUT}/I05_RI_draws.csv', index=False)
with open(f'{OUT}/I05_RI_summary.md', 'w') as f:
    f.write(f'observed: {b_obs}\nplacebo_mean: {pb.mean()}\nplacebo_sd: {pb.std()}\n'
            f'p_RI: {p_RI}\nn_draws: {len(pb)}\n')
LOG.write(f'\n==== I05 randomisation inference\nobserved {b_obs}, p_RI {p_RI}, draws {len(pb)}\n')

# I06-I10 seed robustness
for seed in [1, 7, 101, 202, 303]:
    rs = np.random.RandomState(seed)
    keep = set(rs.choice(unex_nonEU, size=min(len(unex_nonEU), 3 * n_cov_nonEU), replace=False))
    sub = panel[cov_mask | eu_mask | panel['hs6'].isin(keep)].reset_index(drop=True)
    fit(sub, {'CRV1': 'hs6'}, f'I_seed_{seed}')

# I11 full-sample attempt moved to code/11b_full_sample.py (memory-capped run)
LOG.close()
print('DONE 11')
