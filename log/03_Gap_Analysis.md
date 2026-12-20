# Gap Analysis (as of 2026-11-18)

Sources: OpenAlex sweep (12 queries, 169 unique works, `data/raw/search/openalex/`) + IDEAS/RePEc pages + DDG search.

## What exists for India (the competitive landscape)

| Study | Data | Period | Method | Finding | What it misses |
|---|---|---|---|---|---|
| Goldar et al. 2026, ICRIER WP 433 | GTAP-E model (Samriddhi) | simulation | CGE ex-ante | Steel exports to EU fall ~24% | Simulation, not observed behaviour; no anticipation effects |
| Karuppiah 2026, Research Square (preprint) | India Dept of Commerce monthly engineering-goods exports, 5 covered vs 7 uncovered product groups | Jan 2022–Jul 2026 | DiD, EU destination only | Covered exports −11.5% (reporting phase), −18.2% (payment phase); fasteners −22–27% | Single destination (no EU vs non-EU counterfactual); engineering goods only; no gravity controls; no cross-destination diversion test; preprint (not peer-reviewed) |
| Vriz, Cojoianu, Fischer & Taschini 2026, Nature Climate Change | Firm-level India steel exporters + facility emissions | reporting phase | Firm-level event analysis | High-emission firms cut EU export volumes & revenue; low-emission firms stable | Steel only; firm-level; no product-level covered/uncovered counterfactual; no other sectors |
| Kumari & Ganguly 2025, Indian Economic Review | India's exports, PPML gravity with destination "CBAM scores" | n/a (to fetch) | PPML gravity, continuous CBAM exposure score | (to fetch) | No product-level covered/uncovered × EU/non-EU triple diff; CBAM score is destination-level, not Annex-I product-level |
| Kumar & Sen 2025, Climate Policy | India PI-goods exports to 24 high-income countries | 1994–2020 | PMG-ARDL | Long-run specialization shifts | Ends 2020 — pre-CBAM; no CBAM treatment |
| Lamba & Rani 2026 (minor journal) | RCA/RSCA trends 1991–2024 | Comtrade descriptive | RCA decline in dirty industries | Descriptive only, no causal identification |
| CSEP 2025, TERI/CEEW reports | policy analysis | — | exposure estimates | No econometric identification |

## What exists globally (selected anchors)
- Borghesi et al./"EU in search of a CBAM" 2023 Energy Economics; Böhringer et al. 2022 "Beggar thy neighbor?" Energy Policy (simulation); Bellora & Fontagné 2023; NBER WP 33723 (2025) "Global Effects of CBAMs" (simulation); mobile reviews: Böhringer, Fischer et al. 2023 Annual Review of Economics; laissez-passer literature mostly CGE.
- Emerging ex-post (2025–26): Chinese listed-firm greenfield DiD (MDPI 2025); "spatial DID" low-tier journals; Swedish student thesis. Africa distributional paper (Int. Economics 2026). Morocco cost analysis (2024).
- Method templates: Fajgelbaum et al. 2020 QJE (product-level DiD on trade policy); PPML gravity (Santos Silva & Tenreyro 2006).

## Classified gaps (professor's four types)

**Empirical gap (the core one):** The only product-level ex-post estimates for India (Karuppiah 2026) use a single destination (EU), narrow product scope (engineering goods), and cannot separate *market diversion* from *net export decline*. Nobody has estimated CBAM's effect on India's exports in a **product × destination panel with an EU vs non-EU counterfactual** across all Annex-I sectors using PPML gravity. Global ex-post work is nascent and concentrated on China.

**Data gap:** No study uses the reconciled BACI HS6 panel (200+ destinations) for India's CBAM sectors post-2021; existing work uses monthly DGFT aggregates (engineering only) or firm datasets (steel only). Continuous treatment using EU default embedded emissions × product × post is unexploited for India.

**Method gap:** No event-study pre-trend test around the July 2021 announcement for India; no triple-difference (covered × EU × post); no placebo timing checks. Karuppiah's DiD lacks destination variation; Kumari & Ganguly's PPML uses destination scores without product-level treatment.

**Policy gap:** Evidence on *anticipation* effects (reporting-phase compliance burden without carbon payment) vs *price* effects (2026 definitive phase) is thin everywhere and absent for India beyond steel. MSME/diversion channel evidence missing.

**Theoretical gap (secondary):** Anticipation effects in BCA settings are theoretically underdeveloped (pricing-the-future of regulation); most frameworks treat CBAM as a static cost.

## Novelty statement (draft)
1. **Data:** full HS6 BACI panel for India, all Annex-I sectors, 200+ destinations, 2012–2024 (longest post-announcement window in the literature).
2. **Method:** first triple-difference (covered × EU × post) + event-study + continuous treatment (default embedded emissions) for India; pre-trend and placebo tests.
3. **Context:** India = the exposed large developing exporter most discussed in policy, least studied ex-post; covers the announcement/reporting anticipation phase that CGE work ignores.

## Threats to novelty (be honest)
- Karuppiah 2026 overlaps in spirit (covered vs uncovered DiD). Differentiators: destination counterfactual, all sectors, gravity framework, longer horizon, peer-venue standards. Must cite and position against it.
- Kumari & Ganguly 2025 uses PPML for India — fetch paper, read, differentiate explicitly (their treatment is destination-level scores; ours is product-level coverage).
- Vriz et al. 2026 (Nature CC) is firm-level steel — cite as complementary firm-channel evidence.

## To fetch next
- [ ] Kumari & Ganguly 2025 full text (Indian Economic Review, SpringerOpen) — read method.
- [ ] Karuppiah preprint PDF (Research Square) — read design.
- [ ] Vriz et al. Nature CC brief — read.
- CSEP WP, CEEW facet report PDFs for exposure numbers.
