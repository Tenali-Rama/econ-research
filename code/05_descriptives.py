"""Descriptives: sector exposure tables + trend figures."""
import pandas as pd, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

panel = pd.read_parquet('data/clean/panel_india.parquet',
    columns=['hs6','iso3','year','v_th_usd','eu','covered'])
panel['year'] = panel['year'].astype('int16')

EU27 = {'AUT','BEL','BGR','HRV','CYP','CZE','DNK','EST','FIN','FRA','DEU','GRC','HUN','IRL','ITA','LVA','LTU','LUX','MLT','NLD','POL','PRT','ROU','SVK','SVN','ESP','SWE'}

# Table D1: India's covered exports to EU vs non-EU
p = panel[panel['covered'] == 1]
agg = p.groupby(['year','eu'])['v_th_usd'].sum().unstack() / 1e6  # bn USD
agg.columns = ['nonEU', 'EU']
agg.to_csv('output/tables/D1_covered_eu_noneu.csv')
print(agg.tail(6))

# covered share of India's exports to EU
tot_eu = panel[panel['eu'] == 1].groupby('year')['v_th_usd'].sum() / 1e6
cov_eu = p[p['eu'] == 1].groupby('year')['v_th_usd'].sum() / 1e6
share = (cov_eu / tot_eu * 100).round(2)
share.to_csv('output/tables/D2_covered_share_eu.csv')
print('covered share of EU exports (%):'); print(share.tail(6))

# Figure 1: covered exports EU vs non-EU
fig, ax = plt.subplots(figsize=(8, 4.5))
agg.plot(ax=ax, marker='o')
ax.set_ylabel('Exports (USD bn)')
ax.set_title('India\'s CBAM-covered exports: EU vs non-EU destinations')
ax.set_xlabel('')
fig.tight_layout(); fig.savefig('output/figures/fig1_covered_eu_noneu.png', dpi=150)

# Figure 2: covered share of EU exports
fig, ax = plt.subplots(figsize=(8, 4.5))
share.plot(ax=ax, marker='o', color='#7a2e0e')
ax.set_ylabel('% of India\'s exports to EU')
ax.set_title('CBAM-covered share of India\'s exports to the EU')
ax.set_xlabel('')
ax.axvline(2021.5, ls='--', c='grey'); ax.text(2021.6, ax.get_ylim()[1]*0.9, 'CBAM proposal', fontsize=9, color='grey')
ax.axvline(2023.75, ls='--', c='grey'); ax.text(2023.85, ax.get_ylim()[1]*0.8, 'reporting', fontsize=9, color='grey')
fig.tight_layout(); fig.savefig('output/figures/fig2_covered_share.png', dpi=150)

# Table D3: number of covered products exported, top products 2024
p24 = p[p['year'] == 2024].groupby('iso3')['v_th_usd'].sum().sort_values(ascending=False)
p24.head(15).to_csv('output/tables/D3_top_dest_covered_2024.csv')
n_prod = p.groupby(['year','eu'])['hs6'].nunique().unstack()
n_prod.to_csv('output/tables/D4_n_products_covered.csv')
print('DONE descriptives')
