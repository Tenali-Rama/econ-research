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

## 2026-12-20 (follow-up round) — bootstrap diagnosis, consistency fixes, title, citations, submission prep (branch `revision-honest-reporting`, appended only)

1. **Wild-cluster bootstrap diagnosis (Task 1).** Read `code/11c_wildboot_manual.py`, `code/11_partA_inference.py`, `output/log_11c.txt`, `output/log_11d*.txt`. TWO bugs found in the earlier I04 implementation:
   (a) The "Webb" weights were drawn from {-1 (p=1/5), +0.5 (p=4/5)} — not Webb's symmetric 6-point distribution {-sqrt(3/2), -1, -sqrt(1/2), +sqrt(1/2), +1, +sqrt(3/2)} (ground truth: `wildboottest/weights.py` of the wildboottest package used by pyfixest). The implemented distribution is asymmetric (E[w]=+0.2) and has E[w^2]=0.4, which shrinks the bootstrap-t distribution and inflates the p-value.
   (b) More fundamentally, the bootstrap weighted the regressors (Xb = X*w) as well as the residuals. In WCR11 with the null imposed, only the RESTRICTED residuals should be re-weighted (yb = ur*w) with X held fixed. Weighting X too makes every product w_i*w_j enter squared; with Rademacher ±1 weights (w^2 = 1 identically) the bootstrap-t collapses to a constant: the diagnostic rerun gave mean tb = 2.539, sd tb = 0.000, p = 0.001 — a degenerate distribution. This is what produced the anomalous p = 0.223 reported in the previous version.
   - Fix: code/11c_wildboot_manual.py rewritten (proper Webb 6-point + Rademacher; residuals-only weighting; t_obs still the CRV1 t from the unrestricted OLS-log counterpart, compared two-sided; p = (count+1)/(B+1)). Rerun on the same data (`output/log_11c_rerun2.txt`, 1,061,337 rows, G = 5,097, B = 999, seed 42):
     I04_wildboot_OLS.md (Webb 6-point): t_obs = 2.5394, p = 0.012, mean tb = -0.021, sd tb = 0.999.
     I04b_wildboot_rad.md (Rademacher): t_obs = 2.5394, p = 0.012, mean tb = -0.008, sd tb = 0.972.
   - Conclusion: with G ≈ 5,100 clusters the corrected bootstrap agrees with the asymptotic clustered p-value (≈ 0.011 two-sided). The earlier "bootstrap undermines significance" claim was an artifact of the bugs and has been REMOVED. The paper's fragility case now rests on the control-sample re-draws (I_seed_*, I12_ctrl10x_*) alone, which are unchanged. No estimate was altered; this is a correction of an inference procedure. The bootstrap is on the OLS-log counterpart, not PPML — stated in the paper.
2. **Randomization inference wording (Task 1).** `code/11_partA_inference.py` reassigns pseudo-coverage (40 draws, PPML re-fit each draw; log_11c.txt: p_RI = 0.25, placebo mean 0.148, sd 0.535). Kept p = 0.25; text now states with 40 draws the smallest attainable p-value is 1/40 = 0.025, so the test is coarse and, as implemented, cannot reject at conventional levels. Implementation itself looks correct (same-size placebo coverage sets, same sample restriction, same specification).
3. **Extensive-margin wording (Task 2).** All statements ("no extensive-margin exit", Sections 7.3/7.4/7.5/8 tex and md) now qualified with "within the active margin: products India exports somewhere in that year"; limitation (xi) kept. Sources: R16_extensive_LPM.md (−0.0077, p=0.24).
4. **Title (Task 3).** Three options in docs/title_options.md; option 1 "Covered, Not Yet Cut: India's CBAM-Covered Exports to the EU Through the Announcement and Reporting Phases" now in paper.tex/paper.md/docx; original title kept as a comment.
5. **Citations (Task 4).** See docs/citation_check.md (second pass). Verified: Goldar et al. ICRIER WP 433 (ICRIER listing, Jun 2026, author list matches); Reg. (EU) 2025/2083 published OJ 17.10.2025 (paper's "9.10.2025" corrected); Impl. Regs 2025/2621 (OJ 31.12.2025) and 2026/1740 (OJ 31.7.2026) confirmed on EUR-Lex; Böhringer et al. CESifo WP confirmed via DOI 10.65864/txmg55siv6 (+ WB PRWP 11500) — reference updated, unconfirmed WP number dropped. Rai & Sen byline confirmed via Crossref — reference and in-text citation changed from "Kumar and Sen" to "Rai and Sen". Triantafyllou World Bank blog piece NOT found (blogs.worldbank.org, worldbank.org search, OpenAlex author and title searches) — flagged for the human; "among the first" wording unchanged pending the link.
6. **Author details / AI declaration (Task 5).** Email changed everywhere to bsdsai25satvikg@iimsambalpur.ac.in (name unchanged). "Declaration on the use of AI" removed from paper.tex, paper.md, docx and PDF; text preserved verbatim (with TODOs) in docs/ai_use_declaration.md. Nothing in this log or elsewhere was deleted or rewritten to disguise how the project was produced; entries are appended only.
7. **Self-contained PDF (Task 6).** Removed internal file IDs (I_seed_*, E11/E12, E_grad_drop_*, R16, T1–T9, "output/tables/", script names) from the compiled text; plain descriptions + "available from the author on request" added; appendix Reproducibility paragraph rewritten in words (data sources/versions, sample construction, Python/pyfixest, seeds); \hypersetup pdftitle/pdfauthor set; appendix table labels "Did_ann" replaced with descriptive labels. Figures are referenced by number.
8. **Rebuild & verification (Task 7).** pdflatex ×2, docx regenerated from paper.md via code/06_to_docx.py. PDF text greps: no "[TODO", no "professor", new email present / old absent, no "github", no "/home/", no internal file IDs; Table 3 numbers re-checked against output/tables; page count 15.

## 2026-12-20 (follow-up round 2) — Triantafyllou (2026) added (append-only)

- Fetched and read the job-market-paper PDF (https://vaiostriantafyllou.github.io/docs/jmp_triantafyllou.pdf). Exact title from the first page: "Taxing carbon across borders: Trade, pass-through, and green technology adoption"; Vaios Triantafyllou, Cornell University, title page dated 28 November 2026, "Job Market Paper (updated regularly)". All described findings taken from the document: exposed Indian firms (2021 covered share of EU exports, per 10pp) discontinue some EU export lines and enter other markets; the EU decline begins the quarter after the December 2022 political agreement; diversion offsets only about one fifth of the EU-bound contraction; border prices flat; green capital +18%; grid-electricity substitution; GE model: 1.9% global emissions cut in covered industries at USD 11/t. The author's blog summary matches the PDF.
- Added to literature review §6.3 (next to Vriz et al. 2026), the evidence fact, the gap statement, a new reconciliation paragraph (c') in the discussion, and the references, as a working paper. No estimate changed anywhere.
- Reconciliation paragraph flags (does not resolve): firm vs product aggregation and within-product composition, treatment difference (firm covered-share intensity vs binary coverage × destination), quarterly vs annual data windows, destination-year and product-year fixed effects hiding cross-exporter reallocation, and this paper's own seed fragility (§7.3).
- "Among the first product-level, destination-counterfactual" wording kept: still accurate, because Triantafyllou's unit is the firm (firm-product lines), not the product × destination margin; the gap statement now cites him explicitly.
- Keywords: "anticipation effects" replaced by "null result".
- docs/citation_check.md: Triantafyllou removed from "Still unverified"; verification details recorded.
- Rebuilt paper.pdf (pdflatex ×2) and docx; verification greps repeated (clean).

## 2026-12-20 (follow-up round 3) — plain-language answer qualified (append-only)

- §(d) "Plain language for the policymaker" in paper.tex and paper.md now scopes the answer to the product (HS6 × destination) level and adds one sentence noting that firm-level evidence points to contraction among exposed firms (Triantafyllou 2026: EU export-line discontinuation with only ~one fifth offset by diversion; Vriz et al. 2026: high-emission steel firms cutting EU shipments). No estimates changed.
- Rebuilt paper.pdf (pdflatex ×2) and docx; verification greps re-run (clean: no TODO/professor/old email//home//.py/internal IDs; figures render).
