"""Extract India-pair gravity covariates from CEPII Gravity V202211 zip (streaming, low disk).

Output: data/clean/gravity_india_pairs.csv (iso_o=IND for all partners)
Columns kept: iso_o, iso_d, year, dist, distcap, contig, comlang_off, colony, comcol, col45, hego...
"""
import zipfile, csv, io, sys

KEEP = ['iso3_o','iso3_d','year','dist','distcap','contig','comlang_off','comlang_ethno','comcol','col45','comrelig','rta','rta_type','wto_o','wto_d','gdp_o','gdp_d','pop_o','pop_d']

zin = zipfile.ZipFile('data/raw/Gravity_csv_V202211.zip')
names = [n for n in zin.namelist() if n.endswith('.csv') and 'Gravity' in n]
print('files:', names)
out = open('data/clean/gravity_india_pairs.csv', 'w', newline='')
w = None
n = 0
for name in names:
    with zin.open(name) as f:
        reader = csv.reader(io.TextIOWrapper(f, 'utf-8'))
        header = next(reader)
        idx = {c: header.index(c) for c in header}
        keep_idx = [idx[c] for c in KEEP if c in idx]
        keep_cols = [c for c in KEEP if c in idx]
        if w is None:
            w = csv.writer(out)
            w.writerow(keep_cols)
        for row in reader:
            if len(row) > max(keep_idx) and row[idx['iso3_o']] == 'IND':
                w.writerow([row[i] for i in keep_idx])
                n += 1
out.close()
print('rows:', n)
