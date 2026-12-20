"""Extract CBAM Annex I coverage and India default embedded emissions.

Inputs:
  data/raw/cbam_reg.html            Regulation (EU) 2023/956 official text (Publications Office)
  data/raw/cbam_default_values.xlsx Definitive-period default values (Impl. Reg 2025/2621 as corrected by 2026/1740)
Outputs:
  data/clean/annex1_cn8.csv   CN8 codes covered by CBAM, parsed from the regulation text
  data/clean/cbam_default_india.csv  CN-code level default total emissions (tCO2e/t) for India
"""
import re, html
import openpyxl

RAW = 'data/raw'
CLEAN = 'data/clean'

# ---------- 1. Annex I CN codes from the regulation text ----------
raw = open(f'{RAW}/cbam_reg.html', encoding='utf-8').read()
text = re.sub(r'<[^>]+>', ' ', raw)
text = html.unescape(text)
text = re.sub(r'\s+', ' ', text)
start = text.find('ANNEX I')
end = text.find('ANNEX II')
annex = text[start:end]
# CN codes appear as e.g. "2523 10 00", "2814", "72", "7301", ranges like "2601 12 00"
codes = re.findall(r'\b(\d{4}(?: \d{2} \d{2})?)\b', annex)
codes = [c.replace(' ', '') for c in codes]
print('raw candidate codes:', len(codes))

with open(f'{CLEAN}/annex1_cn8_raw.txt', 'w') as f:
    f.write('\n'.join(codes))

# ---------- 2. India default values ----------
wb = openpyxl.load_workbook(f'{RAW}/cbam_default_values.xlsx', read_only=True)
ws = wb['India']
rows = list(ws.iter_rows(values_only=True))
sector = ''
out = []
for r in rows[2:]:
    cells = [c.strip() if isinstance(c, str) else c for c in r]
    if all(c in (None, '') for c in cells):
        continue
    code = cells[0]
    if isinstance(code, str) and re.fullmatch(r'[A-Za-z].*', code) and cells[1] in (None, ''):
        sector = code.strip()
        continue
    if code is None:
        continue
    def num(x):
        if x in (None, '-', ''):
            return None
        if isinstance(x, (int, float)):
            return float(x)
        s = str(x).strip().replace(',', '.')
        try:
            return float(s)
        except ValueError:
            return None
    out.append({
        'sector': sector,
        'cn8': str(code).strip().replace(' ', ''),
        'desc': cells[1],
        'dv_direct': num(cells[2]),
        'dv_indirect': num(cells[3]),
        'dv_total': num(cells[4]),
        'route': cells[5],
    })

import csv
with open(f'{CLEAN}/cbam_default_india.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
    w.writeheader()
    w.writerows(out)
print('india default rows:', len(out))
sec_counts = {}
for o in out:
    sec_counts[o['sector']] = sec_counts.get(o['sector'], 0) + 1
print(sec_counts)
print('sample:', out[:3])
