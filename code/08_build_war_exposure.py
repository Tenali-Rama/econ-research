"""Part A1: build pre-war EU import-exposure control from full BACI V202601.

For each HS6 product k, compute s_k = EU27 imports from {RUS, BLR, UKR} /
EU27 total imports, averaged over 2019-2021 (pre-war), in value (thousand USD).
Streamed from data/raw/BACI_HS12_V202601.zip (per-year members); filter
importer j in EU27 codes and exporter i in {RU 643, BY 112, UA 804, plus all
others only to get the denominator}.

Denominator needs ALL exporters -> must scan each full year file and keep
(j in EU27) rows with a flag rbu = 1{i in (643,112,804)}. Aggregate on the fly.

Output: data/clean/war_exposure_hs6.csv  (hs6, s_rbu_1921)
"""
import zipfile, io, csv, pandas as pd

ZIP = 'data/raw/BACI_HS12_V202601.zip'
EU27_ISO = {'AUT','BEL','BGR','HRV','CYP','CZE','DNK','EST','FIN','FRA','DEU',
            'GRC','HUN','IRL','ITA','LVA','LTU','LUX','MLT','NLD','POL','PRT',
            'ROU','SVK','SVN','ESP','SWE'}
cc = pd.read_csv('data/raw/country_codes_V202601.csv')
iso_of = dict(zip(cc['country_code'].astype(int), cc['country_iso3']))
eu_codes = {c for c, i in iso_of.items() if i in EU27_ISO}
RBU = {643, 112, 804}
YEARS = [2019, 2020, 2021]

# hs6 <- product code k is 8-digit HS in HS12 files; use first 6 digits
agg = {}  # hs6 -> [v_all_eu, v_rbu_eu]
zf = zipfile.ZipFile(ZIP)
for yr in YEARS:
    name = f'BACI_HS12_Y{yr}_V202601.csv'
    print('scanning', name, flush=True)
    with zf.open(name) as raw:
        f = io.TextIOWrapper(raw, encoding='utf-8', errors='replace')
        r = csv.reader(f)
        header = next(r)
        ix = {c: n for n, c in enumerate(header)}
        ci, cj, ck, cv = ix['i'], ix['j'], ix['k'], ix['v']
        for row in r:
            j = int(row[cj])
            if j not in eu_codes:
                continue
            k = row[ck]
            if len(k) < 6:
                continue
            h = k[:6]
            v = float(row[cv])
            a = agg.get(h)
            if a is None:
                agg[h] = [v, v if int(row[ci]) in RBU else 0.0]
            else:
                a[0] += v
                if int(row[ci]) in RBU:
                    a[1] += v
    print(yr, 'done; hs6 so far', len(agg), flush=True)

out = pd.DataFrame([(h, a[0], a[1]) for h, a in agg.items()],
                   columns=['hs6', 'v_eu_all_1921', 'v_eu_rbu_1921'])
out['s_rbu_1921'] = out['v_eu_rbu_1921'] / out['v_eu_all_1921']
out.to_csv('data/clean/war_exposure_hs6.csv', index=False)
print('products', len(out), 'mean share', out['s_rbu_1921'].mean(),
      'top:'); print(out.nlargest(10, 's_rbu_1921').to_string())
