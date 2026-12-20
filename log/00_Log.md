# Project Log — CBAM & Indian Export Competitiveness

Role split: The AI orchestrates everything (gap search, data, code, analysis, writing).
The human verifies citations, numbers and final quality before submission.
Ground rule: never invent references, data or results. All results come from code actually run.

## Key decisions

- D1 (scope): EU CBAM only (UK CBAM noted in limitations). Covered sectors: iron & steel, aluminium, cement, fertilisers, hydrogen, electricity. Unit: HS6 product x destination x year, India as exporter. Data 2013-2024 (HS12 revision) to capture CBAM announcement 2021 (treatment) and transitional reporting 2023.
- D2 (research question, narrow and testable): "Did India's exports of CBAM-covered products to the EU underperform (i) uncovered products and (ii) covered products sent to non-EU destinations, after the July 2021 CBAM announcement / February 2023 legislative adoption?" Final wording to be locked after the gap stage.
- D3 (identification): PPML gravity baseline with exporter-year (India-year covered in DiD variant), importer-year, pair-product FEs; triple difference (covered x EU x post); event study for pre-trends; continuous treatment = CBAM default carbon value x post. Justifications logged per method.
- D4 (deliverable): full 11-section paper per professor's structure, Markdown + .docx. No cover letter / journal-fit extras per user instruction.
- D5 (sources): CEPII BACI (HS12), CEPII Gravity database, World Bank WDI, EU Commission CBAM Annex I + default carbon values.

## Open items / to verify
- BACI latest release URL and coverage years (verify on cepii.fr).
- Official CBAM Annex I HS code list (verify on EUR-Lex / taxation-customs site).
- EU default embedded emissions values per good (verify on Commission site).
- All literature citations: verify each.

## Data register
- BACI HS12 V202601 (release 22 Jan 2026, CEPII; years 1995-2024 available, HS12 covers 2012-2024). Downloaded 2026-11-18, `data/raw/BACI_HS12_V202601.zip` (1.27 GB, md5 cafe1b1b8107fe6ca191d1f7829ed502). India-as-exporter rows extracted (exporter code 699): 3,924,945 rows 2012-2024 → `data/raw/baci_hs12_india_exports.csv`. v = thousand USD, q = tonnes. 2012 is thin (157k rows vs ~300k later) → estimation window 2013-2024.
- CEPII Gravity V202211 (Conte, Cotterlaz & Mayer 2022). India-pair rows extracted (18,648): dist, distcap, contig, comlang_off, comcol, col45, rta (to 2020), wto. `data/clean/gravity_india_pairs.csv`.
- WDI API (downloaded 2026-11-18): NY.GDP.MKTP.KD (GDP const US$), SP.POP.TOTL, 2011-2024, all countries. `data/raw/wdi_gdp.json`, `wdi_pop.json`.
- CBAM Regulation (EU) 2023/956 official text (Publications Office, celex 32023R0956): `data/raw/cbam_reg.html`. Annex I parsed.
- CBAM default embedded emissions, definitive period (Impl. Reg (EU) 2025/2621 as corrected by Impl. Reg (EU) 2026/1740; Commission Excel dated 6 Aug 2026): `data/raw/cbam_default_values.xlsx` → India sheet parsed: 283 CN8 rows (steel 221, fertilisers 29, aluminium 24, cement 8, hydrogen 1) → `data/clean/cbam_default_india.csv`.

## Build decisions
- D7 (treatment timing): post_ann = years ≥ 2022 (first full years after the 14 July 2021 proposal = anticipation margin); post_rep = years ≥ 2024 (first full calendar year of transitional reporting, which started 1 Oct 2023). Definitive regime (2026) has no data yet in BACI → the paper estimates ANTICIPATION and REPORTING-phase effects, not payment effects. Stated openly as a limitation; Karuppiah (2026) finds reporting-phase effects already large, which supports this margin.
- D8 (panel margin): grid = {dests India exports to in year t} × {products India exports in year t}; zeros filled within this active margin (13,725,815 cells, 2013-2024 usable). Justification: product-year and dest-year FEs absorb all other cells; keeps the file usable.
- D9 (treatment definition): covered HS6 = CN8 codes in the India default-values sheet (first 6 digits) + electricity 271600. Continuous treatment = mean default total embedded emissions (tCO2e/t) across CN8 routes within HS6.
- D10 (EU destination): EU27 member states individually (BACI has no EU aggregate for these years). Gravity covariates time-invariant (from Gravity 2020 rows); GDP/pop from WDI.
- D11 (gravity covariates): distance, contiguity, common language, common colonizer, 1945+ colony ties. RTA variable from Gravity ends 2020 → used only as robustness note, not baseline (limitation logged).


## Method justifications (one line each)

## Results register (2026-11-18, from output/tables/)
- T1 baseline: did_ann = +0.515 (SE 0.185, p=0.005) → covered×EU exports ≈ +67% post-announcement (2013-2024 sample, PPML, product-year + dest-year FE, cluster hs6).
- T2: did_rep (increment) = +0.096 (p=0.38); did_ann +0.486 (p=0.005).
- T3 quantity margin: did_ann = +0.940 (p=0.001).
- T4 continuous: EU×post×default-carbon = −0.214 (p=0.002); cov×EU×carbon control +0.439.
- T5 event study: 2013-2020 all ≈0 and insignificant (clean pre-trends, 8 coefficients); 2022 +0.447 (p=0.0497); 2023 +0.384 (p=0.20); 2024 +0.513 (p=0.073).
- T6 placebo 2018: original full-sample version +0.242 (p=0.18) is CONTAMINATED (fake window overlaps true post). Re-run on pre-2022 sample (04b_placebo_clean.py → T6b_placebo2018_clean.md): +0.040 (p=0.82) — clean pass; paper now cites T6b.
- T7 cluster by destination: did_ann +0.515 (p<0.001).
- T8 drop top-5 products: did_ann +0.433 (p=0.012).
- T9 EU-only 2x2 (three-FE): cov×post = +0.133 (p=0.26) — weaker; destination contrast needed for the precise estimate (honest reporting).
- Estimation sample (D12): all EU cells + all covered cells + fixed-seed random uncovered-nonEU subset (seed 42); 3,154,863 rows; 206k separated zero cells dropped by PPML (standard).

## Method justifications (one line each, professor's requirement)
- PPML (Santos Silva & Tenreyro 2006): trade data are heteroskedastic and zero-filled; OLS log-trade drops zeros and is inconsistent under heteroskedasticity.
- Product-year FE: absorbs Indian supply trends and global product demand, including covered×post.
- Destination-year FE: absorbs EU-wide import demand shocks, GDP, exchange rates, EU policy (incl. safeguards' aggregate incidence).
- covered×EU control: nets out pre-existing EU specialisation in covered goods.
- Triple difference: identifies the covered-EU-specific change net of both margins.
- Event study: professor's pre-trend requirement; all 8 pre-coefficients (2013-2020) ≈ 0.
- Continuous treatment: theory says the wedge scales with embedded emissions; defaults are the official CBAM proxy.
- Placebo 2018: fake-date test; passes.
- Clustering by product (robustness destination): policy varies within product across destinations; product-level errors correlated via Indian supply shocks.
- T9 EU-only: checks the result is not an artifact of the computational control sample.

## Hostile referee pass (2026-11-18) — 10 objections and dispositions
1. Sample restriction (D12) biases FE → T9 all-EU check added; all treated cells retained; disclosed.
2. Anticipatory stock-piling before 2026 → mechanism (b) rewritten; 2024 persistence noted; firm-data follow-up listed (future research 2).
3. EU steel safeguards confound → FE incidence argument + limitation (viii) added.
4. UK CBAM contaminates non-EU control → limitation (ix): biases against the finding.
5. HS6 hides within-product carbon quality → limitation (vi); intensity gradient stated as between-product.
6. RTA post-2020 absent → limitation (iv); dest-year FE argument.
7. Two-way clustering not run → product and destination clustering both reported; two-way left as refinement.
8. 2012 thin BACI data → estimation starts 2013; disclosed.
9. Separation of zero cells in PPML → standard PPML behaviour; disclosed in log.
10. "Positive effect contradicts all CGE literature — suspicious" → that IS the finding: anticipation phase ≠ definitive phase; positioned as the paper's headline contribution; H1 explicitly rejected in anticipation window.

## To-verify list for the human co-author
- Kumari & Ganguly (2025) full text (Springer blocked fetch) — read and check our differentiation.
- ⚠-marked DOIs in references (marked after OpenAlex checks).
- CSEP 2025 WP details (authors/year) — cited in text only as policy analysis.
- Re-check T5 event-study 2023 coefficient (p=0.20) wording: "persists" is qualitative; keep magnitudes honest.
