"""Build the analysis panel: India HS6 x destination x year, 2012-2024.

Inputs:
  data/raw/baci_hs12_india_exports.csv   (BACI V202601, India = 699; v in thousand USD, q in tonnes)
  data/raw/country_codes_V202601.csv     (CEPII code -> ISO3)
  data/clean/cbam_default_india.csv      (CN8-level CBAM coverage + default emissions, India sheet)
  data/clean/gravity_india_pairs.csv     (distance etc., iso_o=IND)
  data/raw/wdi_gdp.json, wdi_pop.json
Outputs:
  data/clean/panel_india.csv   product x dest x year with treatment variables
Log decisions in log/00_Log.md as D-numbers.
"""
import pandas as pd, numpy as np, json

RAW, CLEAN = 'data/raw', 'data/clean'

# ---------- trade flows ----------
baci = pd.read_csv(f'{RAW}/baci_hs12_india_exports.csv', dtype={'k': str})
baci['k'] = baci['k'].str.zfill(6)
print('baci rows', len(baci), 'years', baci.t.min(), baci.t.max())

cc = pd.read_csv(f'{RAW}/country_codes_V202601.csv', dtype={'country_code': str})
cc['country_code'] = cc['country_code'].str.zfill(4)
cc['j4'] = cc['country_code'].str.lstrip('0')  # BACI prints codes without leading zeros? keep both maps
code_to_iso = dict(zip(cc['country_code'].astype(int), cc['country_iso3']))

baci['iso_d'] = baci['j'].map(code_to_iso)
missing = baci['iso_d'].isna().mean()
print('unmapped importers share:', round(missing, 4))
baci = baci.dropna(subset=['iso_d'])

# ---------- treatment: coverage + continuous intensity ----------
dv = pd.read_csv(f'{CLEAN}/cbam_default_india.csv', dtype={'cn8': str})
dv['hs6'] = dv['cn8'].str[:6]
covered = set(dv['hs6'])
# electricity from Annex I (no default values sheet)
covered.add('271600')
intensity = dv.groupby('hs6')['dv_total'].mean().to_dict()  # mean over CN8 routes

baci['covered'] = baci['k'].isin(covered).astype(int)
baci['carbon'] = baci['k'].map(intensity)

# ---------- EU destination ----------
EU27 = {'AUT','BEL','BGR','HRV','CYP','CZE','DNK','EST','FIN','FRA','DEU','GRC','HUN','IRL','ITA','LVA','LTU','LUX','MLT','NLD','POL','PRT','ROU','SVK','SVN','ESP','SWE'}
baci['eu'] = baci['iso_d'].isin(EU27).astype(int)

# ---------- collapse to product x dest x year (defensive; BACI should be unique) ----------
panel = (baci.groupby(['t','k','iso_d'], as_index=False)
         .agg(v=('v','sum'), q=('q','sum'), eu=('eu','max'),
              covered=('covered','max'), carbon=('carbon','max')))
panel = panel.rename(columns={'t':'year','k':'hs6','iso_d':'iso3'})

# ---------- fill zeros within the active margin: dests India exports to in year t x products exported in year t ----------
# (see log D8: product-year and dest-year FEs absorb the rest; keeps panel to ~7M rows)
try:
    import pyarrow  # noqa
    fmt = 'parquet'
except ImportError:
    fmt = 'csv'
print('output format:', fmt)

parts = []
for yr in sorted(panel['year'].unique()):
    p = panel[panel['year'] == yr]
    dests = sorted(p.loc[p.v > 0, 'iso3'].unique())
    prods = sorted(p.loc[p.v > 0, 'hs6'].unique())
    grid = pd.MultiIndex.from_product([prods, dests], names=['hs6','iso3']).to_frame(index=False)
    grid['year'] = yr
    g = grid.merge(p, how='left', on=['year','hs6','iso3'])
    g['eu'] = g['iso3'].isin(EU27).astype(int)
    g['covered'] = g['hs6'].isin(covered).astype(int)
    g['carbon'] = g['hs6'].map(intensity)
    g['v'] = g['v'].fillna(0)
    parts.append(g)
    print(yr, len(g), flush=True)
panel = pd.concat(parts, ignore_index=True)
panel = panel.rename(columns={'v': 'v_th_usd'})
panel['value_usd'] = panel['v_th_usd'] * 1000

# treatment windows (see log D7)
panel['post_ann'] = (panel['year'] >= 2022).astype(int)   # after July 2021 announcement
panel['post_rep'] = (panel['year'] >= 2024).astype(int)   # transitional reporting in force (Oct 2023 start; 2024 = first full year)
panel['did_ann'] = panel['covered'] * panel['eu'] * panel['post_ann']
panel['did_rep'] = panel['covered'] * panel['eu'] * panel['post_rep']

# ---------- gravity covariates ----------
grav = pd.read_csv(f'{CLEAN}/gravity_india_pairs.csv')
grav = grav[grav['year'] == grav['year'].max()]  # time-invariant vars: take latest year row per pair
grav = grav.rename(columns={'iso3_d': 'iso3'})
gcols = ['iso3','dist','distcap','contig','comlang_off','comcol','col45']
grav = grav.drop_duplicates(subset=['iso3'])
panel = panel.merge(grav[gcols], on='iso3', how='left')

# ---------- WDI ----------
def wdi(path, var):
    d = json.load(open(path))
    recs = [(x['countryiso3code'], x['date'], x['value']) for x in d[1] if x['value'] is not None]
    df = pd.DataFrame(recs, columns=['iso3','year',var])
    df['year'] = df['year'].astype(int)
    return df
gdp = wdi(f'{RAW}/wdi_gdp.json','gdp')
pop = wdi(f'{RAW}/wdi_pop.json','pop')
panel = panel.merge(gdp, on=['iso3','year'], how='left').merge(pop, on=['iso3','year'], how='left')

# India GDP for product-year FE proxy (not needed: India-year FE absorbs it)

panel.to_parquet(f'{CLEAN}/panel_india.parquet', index=False)
panel.to_csv(f'{CLEAN}/panel_india.csv', index=False)
print('panel rows', len(panel), 'cols', list(panel.columns))
print(panel.groupby('year')['v_th_usd'].sum() / 1e6)  # in bn USD
