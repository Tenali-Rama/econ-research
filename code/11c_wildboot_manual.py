"""I04 (manual): wild cluster bootstrap t-WCR(11), null imposed,
on the OLS log-linear counterpart of the baseline: ln v ~ did22 + cov_eu |
hs6^year + iso3^year, cluster hs6, B=999, seed 42.
FWL: residualise ln_v, did22, cov_eu on the FEs with pyfixest, then bootstrap
on the residualised (X'X) problem with per-hs6 wild weights.

2026-12-20 fix: the earlier version drew weights from {-1, 0.5, 0.5, 0.5, 0.5}
(uniform), which is NOT the Webb 6-point distribution: it is asymmetric with
E[w] = +0.2 and E[w^2] = 0.4, which shrinks the bootstrap-t distribution and
inflates the p-value. Weights are now the proper Webb 6-point distribution
{-sqrt(3/2), -1, -sqrt(1/2), sqrt(1/2), 1, sqrt(3/2)} (symmetric, mean zero),
matching wildboottest/weights.py; a Rademacher run is also reported (I04b).
"""
import pandas as pd, numpy as np, pyfixest as pf, gc, warnings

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
panel['cov_eu'] = panel['covered'] * panel['eu']
panel['did22'] = panel['cov_eu'] * (panel['year'] >= 2022).astype(int)
panel = panel[panel['v_th_usd'] > 0].copy()
panel['ln_v'] = np.log(panel['v_th_usd']).astype('float64')
panel['hs6c'] = panel['hs6'].astype('category')
panel['iso3c'] = panel['iso3'].astype('category')
hs6_codes = panel['hs6c'].cat.codes.to_numpy()
G = hs6_codes.max() + 1
print('rows', len(panel), 'clusters', G, flush=True)

with warnings.catch_warnings():
    warnings.simplefilter('ignore')
    def resid(col):
        m = pf.feols(f'{col} ~ 1 | hs6^year + iso3^year', data=panel, vcov='HC1',
                     fixef_rm='none')  # keep singletons so resid aligns with rows
        r = np.asarray(m.resid()).reshape(-1)
        del m; gc.collect()
        return r
    yr = resid('ln_v')
    x1 = resid('did22')
    x2 = resid('cov_eu')

X = np.column_stack([x1, x2])
XtX_inv = np.linalg.inv(X.T @ X)
b = XtX_inv @ (X.T @ yr)
u = yr - X @ b
# cluster-robust (CRV1) t_obs for the unrestricted model
Gs = np.bincount(hs6_codes)
Xu = X * u.reshape(-1, 1)
s = np.vstack([np.bincount(hs6_codes, Xu[:, j], minlength=G) for j in range(2)]).T  # G x 2
meat = s.T @ s
c = G / (G - 1) * (len(yr) - 1) / (len(yr) - 2)
V = XtX_inv @ (c * meat) @ XtX_inv
t_obs = b[0] / np.sqrt(V[0, 0])
# restricted (imposed-null) residuals: drop did22 from the residualised regression
br = float((x2 @ yr) / (x2 @ x2))
ur = yr - x2 * br

B, seed = 999, 42

def wildboot(wdraw, tag, outfile):
    """WCR11 with null imposed (Cameron-Gelbach-Miller / MacKinnon-Webb):
    bootstrap the RESTRICTED residuals only (yb = ur * w), regress on the
    UNWEIGHTED residualised X, cluster-robust variance on the bootstrap
    residuals. (The previous draft also weighted X, which with +/-1 weights
    makes every product w_i*w_j*w_i*w_j deterministic and collapses the
    bootstrap-t to t_obs; see log 2026-12-20.)"""
    rs = np.random.RandomState(seed)
    count = 0
    tbs = []
    for i in range(B):
        w = wdraw(G, rs)[hs6_codes]
        yb = ur * w                       # restricted residuals under imposed null
        bb = XtX_inv @ (X.T @ yb)         # X unweighted
        ub = yb - X @ bb
        sb = np.vstack([np.bincount(hs6_codes, (X * ub.reshape(-1, 1))[:, j], minlength=G) for j in range(2)]).T
        meatb = sb.T @ sb
        Vb = XtX_inv @ (c * meatb) @ XtX_inv
        tb = bb[0] / np.sqrt(Vb[0, 0])
        tbs.append(tb)
        if abs(tb) >= abs(t_obs):
            count += 1
        if (i + 1) % 100 == 0:
            print(tag, 'boot', i + 1, 'p so far', count / (i + 1), flush=True)
    p_boot = (count + 1) / (B + 1)
    tbs = np.array(tbs)
    print(f'WILD CLUSTER BOOTSTRAP ({tag}, null imposed): t_obs={t_obs:.4f}, '
          f'p={p_boot:.4f}, B={B}, mean tb={tbs.mean():.3f}, sd tb={tbs.std():.3f}', flush=True)
    with open(outfile, 'w') as f:
        f.write(f'method: wild cluster bootstrap t-WCR11, {tag} weights, null imposed, residuals only\n'
                f'spec: OLS ln_v ~ did22 + cov_eu | hs6^year + iso3^year (OLS counterpart of baseline)\n'
                f'cluster: hs6 (G={G})\nB: {B}\nseed: {seed}\nt_obs: {t_obs}\np_boot: {p_boot}\n'
                f'boot_t_mean: {tbs.mean()}\nboot_t_sd: {tbs.std()}\n')

def webb(G, rs):
    return rs.choice(np.concatenate([-np.sqrt(np.array([3.,2.,1.])/2),
                                     np.sqrt(np.array([1.,2.,3.])/2)]), size=G)

def rademacher(G, rs):
    return rs.choice([-1.0, 1.0], size=G)

wildboot(webb, 'WCR11-Webb6', 'output/tables/I04_wildboot_OLS.md')
wildboot(rademacher, 'WCR11-Rademacher', 'output/tables/I04b_wildboot_rad.md')
