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

## 2026-12-20 — Revision: honest reporting of sensitivity results (branch `revision-honest-reporting`)

All numbers below come from `output/tables/` and `output/log_*.txt`; no estimate was changed or re-run.

1. **Added the previously omitted robustness results** to `paper/paper.tex` (new Table 3, "Sensitivity of the announcement-window estimate") and mirrored in `paper/paper.md` (§9.3):
   - Control-sample seed re-draws: I_seed_1/7/101/202/303 (did22 = 0.002, 0.020, 0.142, −0.101, 0.053; all p ≥ 0.47).
   - 10× control samples: I12_ctrl10x_seed1/2/3 (0.031, 0.166, 0.163; all p ≥ 0.31).
   - Wild-cluster bootstrap: I04_wildboot_OLS (t_obs = 2.54, p = 0.223).
   - Randomization inference: I05_RI_summary (p = 0.25, 40 draws; flagged as approximate).
   - Extensive-margin LPM: R16_extensive_LPM (−0.0077, p = 0.24).
   - War/energy-shock control: R08_war_control (did22 = 0.590, p = 0.004).
   - Timing splits: R13 (did24 = 0.456, p = 0.016), R14 (did23 = 0.434, p = 0.032), R15 (did22 = 0.516, p = 0.003; did23 ≈ 0).
   Why: the headline +0.515 is sensitive to the seed-42 control draw; the paper previously omitted this.
2. **Reframed claims to match the evidence** (abstract, highlights, §7.2–7.4 tex / §9 md, conclusion): the defensible finding is now "no evidence that covered exports to the EU fell"; the positive point estimate is explicitly flagged as not robust to control redraws or wild-bootstrap/RI inference. Removed "+67% relative to counterfactual" as a headline (only a qualified mention remains, immediately flagged as not robust). Removed "clean pre-trends" language (2020 coefficient −0.224, SE 0.309; 2022 p=0.050; 2023 p=0.20 per T5_event_study). Sources: T5_event_study, T1/T2.
3. **H4 scorecard changed to NOT SUPPORTED** (2024 increment +0.096, p=0.38 per T2_baseline_rep; H4 predicted strengthening in the reporting phase). H1 changed from REJECTED to NOT SUPPORTED; H2 downgraded to partially/suggestively supported.
4. **Carbon-gradient section downgraded to "suggestive"** (§7.4 tex / §9.4 md): E11_event_gradient pre-period is not flat (cov_eu −1.29 to −2.35, p<0.001, 2013–2021; cov_eu_c control +0.29 to +0.52 pre-period, all p<0.001); the +0.439 covered×EU×carbon control is explained as netting out a pre-existing differential trend; E12_gradient_sectorFE (cov_eu_c +0.069, p=0.43; cov_post −0.261, p=0.47) and all six E_grad_drop_* checks (+0.006 to +0.183, all p ≥ 0.26) reported.
5. **Policy implications (§8.2 tex / §10.2 md) rewritten** so none relies on +0.515 as a robust finding; each implication now rests on the mechanism design, the null, or explicitly suggestive evidence.
6. **Novelty softened**: "first study" → "to our knowledge, among the first" (abstract, contributions, gap §4.6/§6.6).
7. **Clean-ups**: removed all "professor-required structure" / "professor's rule" wording from tex and md. Reference list: inserted paragraph breaks between `\findent` entries so each reference renders as its own hanging-indent paragraph (previously one run-on block). Added AI-use disclosure paragraph (placeholder, TODO for human author) to both files. TODO comments added for the email that does not match the author name (name/email left unchanged). Kept Vriz et al. (2026) as is.
8. **Citation check**: new `docs/citation_check.md` — one row per reference with verified/unverified status and DOI checks (Crossref/doi.org; web search was unavailable, HTTP 402). Discrepancies flagged, not silently edited: Kumar & Sen 2025 (Crossref byline is Rai & Sen), Böhringer et al. CESifo WP (unverified), Goldar ICRIER WP 433 (unverified), Reg. 2025/2083 (unverified). Vriz et al. 2026 independently confirmed (Nature Climate Change 16(6), 737–741).
9. **Build**: paper.tex rebuilt with pdflatex (twice); document class 12pt→11pt and margins 2.5→2.2 cm to keep the paper within 13–15 pages after the added robustness content (now 15 pages; was 13). Figures verified rendering (3 images), no LaTeX errors. `paper/CBAM_India_Paper.pdf` deleted; `paper/paper.pdf` is the single PDF. `paper/CBAM_India_Paper.docx` regenerated via `code/06_to_docx.py` from the updated `paper.md`.
10. **Not done / open**: RI draws limited to 40 (log_11 output); docx still uses the generic md converter (tables not journal-styled); the four citation items above need human verification.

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
