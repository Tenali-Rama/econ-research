"""I04 (manual): wild cluster bootstrap t-WCR(11), Webb weights, null imposed,
on the OLS log-linear counterpart of the baseline: ln v ~ did22 + cov_eu |
hs6^year + iso3^year, cluster hs6, B=999, seed 42.
FWL: residualise ln_v, did22, cov_eu on the FEs with pyfixest, then bootstrap
on the residualised (X'X) problem with per-hs6 rademacher/webb weights.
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
rs = np.random.RandomState(seed)
count = 0
for i in range(B):
    w = rs.choice([-1.0, 0.5, 0.5, 0.5, 0.5], size=G)[hs6_codes]  # webb
    yb = ur * w  # restricted residuals under imposed null
    Xb = X * w.reshape(-1, 1)
    bb = np.linalg.inv(Xb.T @ Xb) @ (Xb.T @ yb)
    ub = yb - Xb @ bb
    Xub = Xb * ub.reshape(-1, 1)
    sb = np.vstack([np.bincount(hs6_codes, Xub[:, j], minlength=G) for j in range(2)]).T
    meatb = sb.T @ sb
    Vb = np.linalg.inv(Xb.T @ Xb) @ (c * meatb) @ np.linalg.inv(Xb.T @ Xb)
    tb = bb[0] / np.sqrt(Vb[0, 0])
    if abs(tb) >= abs(t_obs):
        count += 1
    if (i + 1) % 100 == 0:
        print('boot', i + 1, 'p so far', count / (i + 1), flush=True)

p_boot = (count + 1) / (B + 1)
print(f'WILD CLUSTER BOOTSTRAP (WCR11, Webb, null imposed): t_obs={t_obs:.4f}, p={p_boot:.4f}, B={B}', flush=True)
with open('output/tables/I04_wildboot_OLS.md', 'w') as f:
    f.write(f'method: wild cluster bootstrap t-WCR11, Webb weights, null imposed\n'
            f'spec: OLS ln_v ~ did22 + cov_eu | hs6^year + iso3^year (OLS counterpart of baseline)\n'
            f'cluster: hs6 (G={G})\nB: {B}\nseed: {seed}\nt_obs: {t_obs}\np_boot: {p_boot}\n')
