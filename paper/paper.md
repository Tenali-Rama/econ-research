# Covered, Not Yet Cut: India's CBAM-Covered Exports to the EU Through the Announcement and Reporting Phases

<!-- Original title, kept for reference and easy switch-back:
"Carbon Borders Without Carbon Bills: The Anticipation Effects of the EU's CBAM on India's Carbon-Intensive Exports"
See docs/title_options.md for alternatives. -->

## 1. Title Page

**Author:** Satvik Gupta
**Affiliation:** IIM Sambalpur
**Email:** bsdsai25satvikg@iimsambalpur.ac.in
**Date:** November 2026

**Keywords:** Carbon Border Adjustment Mechanism; export competitiveness; carbon leakage; gravity model; difference-in-differences; null result; India; EU trade policy

**JEL codes:** F13; F14; F18; Q56; Q58

---

## 2. Abstract

The EU's Carbon Border Adjustment Mechanism (CBAM) charges for embedded carbon only from January 2026, but exporters have faced its expectations since the July 2021 proposal. We provide, to our knowledge, among the first product-level, destination-counterfactual estimates of CBAM's effects on India's exports across all covered sectors, using 2013–2024 BACI data and a Poisson pseudo-maximum-likelihood (PPML) triple-difference design (covered × EU × post; product-year and destination-year fixed effects). Our headline finding is a *null*: we find no evidence that India's covered exports to the EU fell after the announcement or during the transitional reporting phase. The PPML point estimate for the announcement window is positive (+0.515 log points), but we show it is *not* robust: re-drawing the random uncovered control sample (five alternative seeds) shrinks the estimate to between −0.101 and +0.142, all statistically zero, so any inference about the sign of the effect rests on which controls are drawn. A wild-cluster bootstrap on the OLS-log counterpart of the baseline, by contrast, is consistent with the clustered standard errors (p=0.012, with both Webb and Rademacher weights), and a 40-draw randomization test is inconclusive (p=0.25, with 1/40 the smallest attainable p-value). Within covered goods, the negative gradient with default embedded carbon intensity (−0.214) is suggestive of reallocation toward cleaner products, but it does not survive sector fixed effects and its event-study pre-period is not flat, so we treat it as suggestive rather than established. The defensible reading is that, so far, CBAM's anticipation phase has not measurably reduced India's covered exports to the EU; whether composition shifts toward cleaner goods, and what happens once certificates are priced from January 2026, remain open questions — making measurement-and-verification capacity, default-value negotiation, and recognition of Indian carbon pricing prudent policy levers regardless of how the anticipation-phase estimates resolve.

---

## Research Highlights

- No evidence that India's covered exports to the EU declined after CBAM's announcement or in the reporting phase.
- The positive announcement-window point estimate (+0.515) is not robust to control-sample re-draws; design-based checks either agree with the clustered standard errors (wild-cluster bootstrap on the OLS counterpart, p=0.012) or are inconclusive (randomization inference, 40 draws).
- The negative carbon-intensity gradient (−0.214) is suggestive of reallocation toward cleaner goods but does not survive sector fixed effects.
- Early CBAM has not yet acted as a volume tax on Indian exports; the untested margin is the certificate payment from January 2026.
- Policy should target measurement capacity, default values and carbon-price recognition as insurance, not as a response to an established trade shock.

---

## 3. Introduction and Background

The European Union's Carbon Border Adjustment Mechanism (CBAM) is the first attempt by a major import market to price the carbon embedded in traded goods. Adopted as Regulation (EU) 2023/956 after its July 2021 proposal, the mechanism covered the imports of iron and steel, aluminium, cement, fertilisers, hydrogen and electricity. It entered a transitional, reporting-only phase on 1 October 2023 and — following the 2025 simplification regulation — began charging for embedded emissions under its definitive regime on 1 January 2026. Unlike tariffs, CBAM places the compliance burden on information: importers must document embedded emissions at the installation level, and default values penalise exporters who cannot or do not report verified data.

For India, CBAM is consequential in two ways. First, the covered sectors matter for Indian industry: iron and steel and aluminium are the main covered exports to the EU, and much of the downstream engineering-goods trade (fasteners, tubes, structures) falls inside the Annex I net. Second, the mechanism changed exporter incentives from the moment it was proposed, not from the moment it was charged. By July 2021, exporters and their buyers could anticipate a carbon-related cost wedge whose size scaled with carbon intensity; from October 2023 they faced administrative demands for emissions data that many small producers could not yet meet. Both forces operate before any certificate is purchased.

This paper asks the sharpest empirical version of the resulting question: **did India's exports of CBAM-covered products to the European Union decline, relative to the same products sold elsewhere and to uncovered products sold to the EU, after the CBAM was proposed and during its reporting phase?** We answer it with a product × destination × year panel of India's exports constructed from the reconciled CEPII BACI database (HS12 revision, 2013–2024), covering roughly 4,600 products and up to 200 destinations per year. Identification comes from a triple-difference design — covered versus uncovered products, EU versus non-EU destinations, before versus after the July 2021 proposal — estimated by PPML gravity with product-year and destination-year fixed effects, in the spirit of product-level trade-policy evaluation (Fajgelbaum et al., 2020). Event studies test pre-trends; a continuous treatment interacts the EU CBAM default embedded-emission values with the post periods; placebos, alternative clustering and sample restrictions probe robustness.

This paper makes three contributions. First, it is, to our knowledge, among the first studies to estimate CBAM's effects on India's exports at the product × destination level across all Annex-I sectors, with an explicit destination counterfactual — thereby separating market-specific effects from global demand trends that single-destination designs (Karuppiah, 2026) cannot. Second, it separates the anticipation margin (2022–2023) from the reporting margin (2024), testing the theoretically central but empirically neglected prediction that announced trade costs move behaviour before they are paid. Third, it exploits the Commission's official default embedded-emission values as a continuous treatment, examining a within-covered-goods carbon-intensity gradient that connects the trade estimates to the firm-level evidence of Vriz et al. (2026). The paper proceeds as follows: research problems (§4), motivation (§5), literature (§6), theory (§7), data and methods (§8), results (§9), conclusion and policy (§10), references (§11).

## 4. Identification of Research Problems

The research problem is built from four verifiable facts:

1. **Policy fact.** CBAM covers Indian steel, aluminium, fertiliser and cement exports to the EU (Annex I of Regulation 2023/956, verified against the official text), with a compliance-heavy transitional phase from October 2023 and financial obligations from January 2026.
2. **Exposure fact.** The EU is a major destination for India's covered products; the cost wedge introduced by CBAM scales with embedded emissions, for which Indian producers rely on coal-heavy electricity (documented in the policy literature and the Commission's default values).
3. **Timing fact.** The announcement (2021), legislative adoption (2023) and reporting phase (2023–2025) all precede the first payments. Behavioural responses, if any, should appear in this window; existing evidence (Vriz et al., 2026; Karuppiah, 2026) suggests they do.
4. **Evidence fact.** To our knowledge, no existing study estimates the effect of CBAM on India's exports at the product × destination level across all covered sectors with a destination counterfactual (see §6 and the gap statement in §6.6). Existing work is either ex-ante simulation (Goldar et al., 2026), restricted to the firm margin (Triantafyllou, 2026 — Indian exporters, firm level; Vriz et al., 2026 — steel, firm level), or restricted to single destinations (Karuppiah, 2026 — engineering goods, EU only).

The resulting research problems: (P1) estimate the causal effect of CBAM coverage on India's covered exports to the EU after the announcement; (P2) test whether effects precede carbon payments (anticipation/compliance channel vs price channel); (P3) establish whether exports were diverted to non-EU destinations or lost outright; (P4) translate the estimates into policy-relevant magnitudes for Indian steel, aluminium and downstream products.

## 5. Research Motivation and Significance

Carbon-related trade measures are spreading — the EU's CBAM is in force, the UK's variant is legislated for 2027, and "CBAM-like" proposals are under discussion elsewhere. India is simultaneously the large developing exporter most exposed to these measures and, until very recently, the least studied ex-post. The significance of this paper is therefore threefold. **Scientifically**, it moves the CBAM evidence base from simulation to observed trade behaviour at the finest feasible aggregation, and it tests the theoretically central but empirically neglected anticipation margin: costs that are expected but not yet paid. **For policy**, anticipation effects are exactly the margin on which Indian policy can still act — measurement and reporting capacity, carbon-pricing alignment, and negotiation over default values are all levers available before (and during) the definitive phase. **Methodologically**, the paper demonstrates a template — product-level triple difference inside a PPML gravity frame — that can be re-used for the UK CBAM and for the announced downstream extensions of the EU mechanism.

## 6. Review of Relevant Literature

*(theme structure per the plan; all citations verified against RePEc/OpenAlex records)*

### 6.1 Carbon leakage and the theory of border adjustment

The intellectual case for border carbon adjustment (BCA) rests on leakage: unilateral carbon pricing shifts emissions rather than reducing them. Theory papers formalise the conditions under which BCAs improve welfare (Keen & Kotsogiannis, 2014), the design space of "emissions avoided" versus "emissions embodied" bases (Branger & Quirion, 2014, meta-analysis), and the competitiveness logic of levelling carbon costs at the border (Dissou & Eyland, 2011). Fontagné and Schubert's review (2023, Annual Review of Economics) synthesises the rationale and the design cautions. This literature predicts that a BCA should compress exports precisely where carbon intensity is high and substitution to other suppliers is easy — the mechanism this paper measures.

### 6.2 Ex-ante CBAM impact studies

Most CBAM quantifications are simulations: CGE and partial-equilibrium models of EU trade partners. For India specifically, Goldar et al. (2026, ICRIER WP 433) use a GTAP-E-based model (ICRIER Samriddhi) and estimate a ~24% decline in India's steel exports to the EU under CBAM, with ~1% global steel emission reduction. Zhong and Pei (2022) document competitiveness and welfare spillovers of the proposed mechanism (*Energy Policy*); Bellora and Fontagné (2023) analyse the EU's CBAM design (*Energy Economics*); Magacho, Espagne and Godin (2024, Climate Policy) show developing-country exposure; Clausing, Colmer, Hsiao and Wolfram (2025, NBER WP 33723) compute global effects of CBAMs. Perdana and Vielle (2022) examine LDC-friendly designs. These studies share one feature relevant here: they compute the effects of the *definitive* carbon price, and none captures behaviour between announcement and payment.

### 6.3 Ex-post evidence — global

Ex-post work is young. A Nature Climate Change analysis (Vriz, Cojoianu, Fischer & Taschini, 2026) is the closest firm-level study: integrating firm-level export data with facility emissions for India's iron and steel exporters, it finds high-emission firms reduced export quantities and revenues to the EU during the reporting phase while low-emission firms held steady. In contemporaneous firm-level work, Triantafyllou (2026, job market paper, Cornell University) merges firm-to-firm customs records with administrative and capital-investment data for Indian firms exporting to the EU and finds that firms more exposed to CBAM discontinue some EU export lines and enter markets elsewhere after the policy's announcement — with the decline beginning in the quarter after the December 2022 political agreement — while diversion offsets only about one fifth of the contraction in EU-bound exports; the same firms expand investment in cleaner technologies and substitute grid electricity for on-site fossil generation, with border export prices remaining flat. This is complementary firm-level evidence on the technology-adoption and pass-through margins; it leaves the product × destination margin unmeasured.

### 6.4 Ex-post evidence — India

For India, four studies matter. Rai and Sen (2025, Climate Policy) estimate long-run PMG-ARDL relations between importing-country regulation and India's pollution-intensive exports over 1994–2020 — ending before CBAM. Kumari and Ganguly (2025, Indian Economic Review) apply PPML gravity with destination-level CBAM exposure scores to India's exports — the closest methodological relative; its treatment varies by destination, not by product coverage. Karuppiah (2026, Research Square preprint) runs a monthly DiD on India's engineering-goods exports, EU destination only, and finds covered products fell ~11.5% during the reporting phase and ~18.2% once payment began — powerful suggestive evidence, but without a destination counterfactual, restricted to engineering goods, and not peer-reviewed at the time of writing. Vriz et al. (2026) cover the firm margin in steel, as above. Policy-market analyses by Indian think tanks document exposure magnitudes and compliance readiness but do not identify causal trade effects.

### 6.5 Gravity and trade-policy evaluation methods

The paper's method inherits from the gravity literature: PPML's handling of zeros and heteroskedasticity (Santos Silva & Tenreyro, 2006), three-way fixed effects for multilateral resistance, and product-level policy evaluation à la Fajgelbaum et al. (2020). Pollution-haven and trade-specialisation work for India (Dietzenbacher & Mukhopadhyay, 2006; Dasgupta & Mukhopadhyay, 2018) motivates the theoretical priors on carbon intensity and specialisation.

### 6.6 The gap

Across 6.1–6.5, we are not aware of a study providing a **product-level, destination-counterfactual, all-sector ex-post estimate of CBAM's effects on India's exports**, and none separates the anticipation margin (2022–2023) from the reporting margin (2024) while testing pre-trends. Contemporaneous firm-level evidence exists (Triantafyllou, 2026; Vriz et al., 2026), but it does not measure the product × destination margin or its sensitivity to a destination counterfactual. This paper aims to fill that gap.

## 7. Theoretical Underpinning and Conceptual Framework

Framework: **CBAM as an announced trade-cost shock.** Combine (i) the gravity trade-cost mechanism, (ii) the competitive-margin logic of carbon costs scaling with embedded emissions, and (iii) forward-looking anticipation under credible policy announcements.

**Setup (verbal-mathematical, no heavy algebra).** Let Indian product p have unit production cost c_p and embedded emissions e_p (tCO2e per tonne). Selling to the EU at price P carries an expected CBAM wedge τ_pjt = φ_j · E[ψ] · e_p, where ψ is the (expected future) carbon price and φ_j a destination's propensity to implement carbon borders (1 for the EU after July 2021, 0 elsewhere). Exports respond with elasticity ε:

X_pjt ∝ exp( −ε · τ_pjt ) — so log exports fall by ε·φ_j·E[ψ]·e_p once the policy is anticipated.

Four testable predictions follow:

- **H1 (coverage effect).** Covered products exported to the EU decline relative to uncovered products in the EU market after the announcement (post-July 2021): DID_ann > 0 in absolute value, i.e. β1 < 0 in X_pjt = exp(β1·covered×EU×post + …). *Mechanism: expected cost wedge + buyer caution.*
- **H2 (intensity gradient).** Within covered products, the decline increases with default embedded emissions e_p (the continuous treatment): β on EU×post×carbon < 0. *Mechanism: wedge scales with e_p; also the default-value penalty.*
- **H3 (diversion vs contraction).** If the EU-specific decline reflects diversion, exports of the same covered products to non-EU destinations are stable or rise; if it reflects micro, small and medium enterprise (MSME) exit or capacity repurposing, non-EU sales also soften. Tested by comparing the covered×post coefficient on EU destinations (H1) with a covered×post test among non-EU destinations.
- **H4 (timing).** Effects, if any, begin in the announcement/adoption window rather than only once reporting or payments start. A placebo with a fake 2018 treatment date must show nothing. (The design tests whether effects begin at announcement; it does not presuppose that they strengthen during the reporting phase.)

Diagram (text): CBAM proposal → expected cost e_p·E[ψ] → (channel a) EU buyer switching to low-carbon suppliers; (channel b) exporter MRV/compliance cost (small firms drop out); (channel c) export price compression; (channel d) diversion to non-EU markets or decarbonisation investment. Moderators: carbon intensity e_p, firm size (proxied at product level by within-product concentration — limitation), destination substitutability.

**Theory choice justification:** the gravity trade-cost frame is used because CBAM is literally a policy-induced trade cost whose size the theory pins to embedded emissions — variable links follow from the mechanism, not from convenience.

## 8. Data Sources and Research Methodology

**Data.** (i) Trade: CEPII BACI HS12 V202601 (Gaulier & Zignago, 2010; CEPII, 2026), India as exporter, 2013–2024, values in thousand USD and quantities in tonnes, all destinations. (ii) Treatment: Annex I of Regulation (EU) 2023/956 (CN8 — the EU's eight-digit Combined Nomenclature — parsed from the official text) mapped to HS6; continuous treatment from the Commission's definitive-period default values (Implementing Regulation 2025/2621 as corrected by 2026/1740; India sheet, 283 CN8 lines, aggregated to HS6 means). (iii) Gravity controls: CEPII Gravity V202211 (Conte, Cotterlaz & Mayer, 2022; distance, contiguity, common language, colonizer, colony ties); GDP and population from World Bank WDI. Coverage facts: ~4,600 HS6 products, ~200 destinations, 13.7M product-destination-year cells.

**Methodology (equations first).** PPML:

X_pjt = exp( β1·(covered_p × EU_j × post_t^a) + β2·(covered_p × EU_j × post_t^r) + γ·(covered_p × EU_j) + μ_pt + δ_jt ) · η_pjt

with product-year μ_pt and destination-year δ_jt fixed effects; β1 = anticipation margin (2022–2023), β2 = incremental reporting margin (2024). Identification: within-product-year and within-destination-year variation; the time-invariant coverage×EU control γ handles pre-existing EU specialisation in covered goods. Pre-trends: examined with an event study. Continuous specification replaces coverage with default embedded emissions. Clustered standard errors by product (robustness: destination). PPML chosen because trade data are heteroskedastic and zero-filled (Santos Silva & Tenreyro, 2006).

Placebo: fake treatment in 2018, estimated on the pre-2022 sample so the fake window does not overlap the true post period. Robustness: alternative clustering, dropping top-value products, quantity margin, EU–non-EU destination splits, control-sample re-draws (five alternative random seeds and three larger control samples), wild-cluster bootstrap and randomization inference, an extensive-margin linear probability model, and controls for the 2022 war-related energy shock. Because the computational estimation sample uses a fixed-seed random subset of uncovered non-EU products (limitation xi below), we treat sensitivity to that seed as a first-order robustness concern and report it explicitly (§9.3, sensitivity table).

**Limitations declared in advance:** annual data cannot separate October 2023 adoption from January 2024 reporting start precisely; 2012 BACI-HS12 coverage is thin (estimation starts 2013); no 2026 data yet — payment-phase effects outside the sample; carbon intensity at HS6 level from EU defaults is a proxy for Indian installation-level values; RTA variable ends in 2020 and is excluded from the baseline.

---

## 9. Results, Discussion and Interpretation

### 9.1 Descriptive evidence

Between 2019 and 2024, India's exports of CBAM-covered products to the EU peaked at USD 4.2 billion in 2022 and fell to USD 3.0 billion by 2024 (Figure 1 and the accompanying descriptive table); covered products were 5.6% of India's exports to the EU in 2022 and 3.9% in 2024 (Figure 2). Read alone, this looks like a CBAM shock. But covered exports to *non-EU* destinations fell over the same period (USD 13.0bn in 2022 to USD 10.5bn in 2024), and the fixed-effects design below nets out EU-wide import demand and India-wide product trends. The regressions tell a different story than the raw trend.

### 9.2 Baseline results

**Table 1. Triple-difference PPML, product-year and destination-year fixed effects, clustered by product.**

| | (1) value | (2) value | (3) quantity | (4) continuous |
|---|---|---|---|---|
| covered × EU × post-announcement | **+0.515** (0.185, p=0.005) | +0.486 (0.174, p=0.005) | **+0.940** (0.288, p=0.001) | |
| covered × EU × post-reporting | | +0.096 (0.110, p=0.383) | | |
| EU × post × carbon intensity | | | | **−0.214** (0.070, p=0.002) |
| covered × EU (control) | −0.068 | −0.068 | −0.799 | — |
| covered × EU × carbon intensity (control) | | | | +0.439 |

The announcement-window coefficient is positive (+0.515; exp(0.515)−1 ≈ +67% if taken at face value) and significant at conventional clustered-SE levels, and the quantity margin is larger still. The reporting phase (2024) shows no incremental change (+0.096, p=0.38). However — and this is central to how the findings should be read — the estimate is **not robust** to the construction of the control sample (§9.3). We therefore treat the positive point estimate as an indication that no decline occurred, not as evidence of a causal increase. Existing robustness that *does* hold: +0.515 (p<0.001) clustering by destination, +0.433 (p=0.012) after dropping the five highest-value products, +0.590 (p=0.004) with a direct war/energy-shock control (§9.3), and a placebo with a fake 2018 treatment date, estimated on the pre-2022 sample so that the fake window does not overlap the true post period, yields +0.040 (p=0.82).

**Reference-year and 2021 contamination.** The event study uses 2021 as its reference year, but 2021 is itself partially treated — the CBAM proposal landed in July 2021 — and was a boom year for covered exports (USD 2.87bn to the EU in 2021, from USD 1.73bn in 2020). Re-referencing the event study to 2020 leaves the 2021 coefficient small and insignificant (−0.161, p=0.58), and dropping 2021 from the sample leaves every pre- and post-coefficient essentially unchanged (2022 +0.447, p=0.0497; 2023 +0.384, p=0.20; 2024 +0.513, p=0.073). Treating 2021 as part of the announcement window — partly treated or fully treated — gives announcement-window estimates of +0.478 (p=0.014) and +0.349 (p=0.041), respectively: smaller than the baseline, but still positive and conventionally significant. The no-decline reading therefore does not depend on how 2021 is treated, though the point estimate is somewhat attenuated once 2021's boom is absorbed into the post window rather than used as a reference.

**Event study (Figure 3, Table T5).** The eight pre-announcement coefficients (2013–2020) are individually small and statistically zero, but not perfectly flat — 2020 is −0.224 (SE 0.309) — and the post-period is imprecisely estimated: +0.447 (p=0.050) in 2022, +0.384 (p=0.20) in 2023, +0.513 (p=0.073) in 2024. We read the event study as consistent with no pre-existing differential trend at conventional significance levels, while acknowledging limited power: neither a clean pass nor a clean failure of the pre-trend test, and no precisely dated post-announcement effect beyond 2022.

**EU-only check.** A 2×2 DiD restricted to EU destinations (covered × post with product, destination and year fixed effects) yields +0.133 (p=0.26): covered products did not simply boom worldwide. The precise estimate requires the destination contrast — which is what the triple difference provides — and the weaker EU-only point estimate suggests part of any aggregate growth reflects EU-specific demand for covered goods in this window; given the fragility documented in §9.3, this contrast should not be over-interpreted.

### 9.3 Sensitivity of the baseline estimate

Because the estimation sample retains a fixed-seed (42) random subset of uncovered non-EU products as controls, we re-estimated the baseline with five alternative seeds (1, 7, 101, 202, 303) and three larger control samples (10× rather than 3× the number of covered non-EU products, seeds 1–3). The results, stated plainly:

- **Seed re-draws.** The announcement-window coefficient ranges from −0.101 to +0.142 across the five alternative seeds; none is statistically distinguishable from zero (p = 0.47–0.99). The baseline +0.515 is sensitive to which random controls are drawn.
- **Larger control samples.** With 10× controls the estimates are +0.031, +0.166 and +0.163 (all p ≥ 0.31).
- **Wild-cluster bootstrap.** Imposing the null and bootstrapping the restricted residuals by product cluster (B=999; Webb six-point weights, and Rademacher weights as a cross-check) gives p=0.012 for the OLS-log counterpart of the baseline (t=2.54), in line with the asymptotic clustered p-value — as expected with ~5,100 clusters. This check is on the OLS-log counterpart, not the PPML specification.
- **Randomization inference.** Assigning pseudo-coverage across products (40 draws) gives p=0.25: ten of the 40 placebo coefficients are at least as large in absolute value as the observed one. With only 40 draws the smallest attainable p-value is 1/40 = 0.025, so this test is a coarse approximation and, as implemented, cannot reject the null at conventional significance levels.
- **Extensive margin.** A linear probability model of any-positive-export status shows no differential exit of covered products from the EU market (−0.0077, p=0.24) *within the active margin* — products India exports somewhere in that year. Global exit of covered products (disappearance from all destinations) is outside the design (limitation xii).
- **War/energy-shock control.** Adding a covered-EU-specific war-exposure control leaves the announcement coefficient at +0.590 (p=0.004); the war control does not drive the positive estimate — though, given the seed sensitivity, neither result should be read as a robust positive effect.
- **Timing splits.** Post = 2023+ gives +0.434 (p=0.032); post = 2024 only gives +0.456 (p=0.016); splitting the window, the 2023 increment is ≈ 0 (−0.001, p=1.00) conditional on 2022 (+0.516, p=0.003). Year-by-year, only 2022 reaches conventional significance.

**Table 2. Sensitivity of the announcement-window estimate (covered × EU × post-announcement).**

| Specification | Estimate | Std. Error | p |
|---|---|---|---|
| **Baseline (seed 42), triple-difference PPML** | **+0.515** | 0.185 | 0.005 |
| *Control-sample re-draws (alternative seeds)* | | | |
| Seed 1 | +0.002 | 0.175 | 0.99 |
| Seed 7 | +0.020 | 0.166 | 0.91 |
| Seed 101 | +0.142 | 0.198 | 0.47 |
| Seed 202 | −0.101 | 0.178 | 0.57 |
| Seed 303 | +0.053 | 0.199 | 0.79 |
| *Larger control samples (10× uncovered non-EU)* | | | |
| Ctrl-10×, seed 1 | +0.031 | 0.160 | 0.85 |
| Ctrl-10×, seed 2 | +0.166 | 0.165 | 0.31 |
| Ctrl-10×, seed 3 | +0.163 | 0.162 | 0.32 |
| *Design-based inference and margins* | | | |
| Wild-cluster bootstrap (OLS-log counterpart, Webb and Rademacher) | t_obs = 2.54 | — | 0.012 |
| Randomization inference (40 draws; smallest attainable 0.025) | — | — | 0.25 |
| Extensive margin (LPM, any exports) | −0.008 | 0.007 | 0.24 |
| *War/energy-shock control* | | | |
| Triple-diff with war×EU control | +0.590 | 0.207 | 0.004 |
| *Timing splits* | | | |
| Post = 2023+ | +0.434 | 0.203 | 0.032 |
| Post = 2024 only | +0.456 | 0.189 | 0.016 |
| 2022 vs. 2023 split: 2022 | +0.516 | 0.175 | 0.003 |
| 2022 vs. 2023 split: 2023 increment | −0.001 | 0.177 | 1.00 |

Overall reading: across every specification there is **no evidence of a decline** in covered exports to the EU — coefficients are zero or positive — but the positive point estimates are fragile to the composition of the control sample. Design-based inference on the OLS-log counterpart agrees with the clustered standard errors; the 40-draw randomization test is too coarse to discriminate. We report them as suggestive of no negative effect, not as evidence of a positive one.

### 9.4 The carbon-intensity gradient: suggestive evidence

**Continuous treatment (column 4 of Table 1).** In the baseline continuous specification, each additional tonne of default CO2 per tonne of product is associated with ~19% lower covered exports to the EU after the announcement (−0.214, SE 0.070), conditional on a positive covered×EU×carbon control (+0.439). Three reasons to treat this as *suggestive rather than established*:

- **What the +0.439 control captures.** It nets out the pre-existing relationship between carbon intensity and the covered-EU export differential. The gradient event study shows this pre-period differential is large, significant and *not flat*: covered×EU×carbon×year coefficients run from +0.29 (2015) to +0.52 (2019) across 2013–2021, all p<0.001. The triple difference therefore differences out a strong differential pre-trend rather than a stable level, which weakens identification.
- **The gradient event-study pre-period is not flat.** The covered×EU×year coefficients are large negative and significant throughout 2013–2021 (−1.29 to −2.35, p<0.001), then jump toward zero in 2022 (−0.333, p=0.51) — a level shift rather than a smooth trend continuation.
- **Sector fixed effects.** With sector fixed effects the carbon interaction is +0.069 (p=0.43) and the post gradient −0.261 (p=0.47), both statistically zero. Dropping any one sector (aluminium, cement, electricity, fertilisers, hydrogen, steel) leaves the interaction between +0.006 and +0.183, all insignificant (p ≥ 0.26). These sector-level results are not shown in the tables; full output is available from the author on request.

The pattern is consistent with a shift of EU demand within the covered list toward lower-carbon goods — aligning with the firm-level evidence of Vriz et al. (2026) — but given the non-flat pre-period and the sector-FE results, we label the "reallocation toward cleaner goods" interpretation **suggestive**.

### 9.5 Interpretation: mechanisms and channels

**(a) The empirical statement.** Post-announcement, we find no evidence of a decline in covered exports to the EU: the point estimate is positive (+0.515 log points) but fragile to the composition of the control sample (§9.3); the reporting-phase increment is ≈ 0 (+0.096, p=0.38); and the negative carbon-intensity gradient (−0.214) is suggestive, not robust (§9.4).

**(b) Candidate mechanisms.** No carbon payment was due in this window, so a compliance-cost-price channel cannot explain a *rise* — but given that the positive estimate itself is not robust, we do not build a mechanism on it. What the data do support is a null on volumes through 2024. If the composition shift toward cleaner covered goods is real (§9.4, suggestive), a plausible reading is a **buyer reallocation channel**: EU importers, anticipating carbon costs and documentation requirements, consolidate purchases from suppliers expected to pass CBAM scrutiny — which is what Vriz et al. (2026) observe at the firm level for Indian steel (high-emission firms cut EU shipments; low-emission firms did not). The reporting phase shows no incremental aggregate effect, consistent with Karuppiah's (2026) finding that responses began *before* payments were due, though our evidence cannot distinguish absorbed compliance costs from absence of any effect.

**(c) Channels we can and cannot rule out.** Demand-side EU-wide shocks are absorbed by destination-year fixed effects; India-wide product trends by product-year fixed effects; pre-existing EU specialisation by the covered×EU control. One shock is *not* fully absorbed by these fixed effects and deserves separate mention: the 2022 Russia–Ukraine war and the associated European energy-price shock, which hit EU steel and other covered-goods markets directly (sanctions, re-routing, and substitution away from Russia/Belarus/Ukraine supply) and could in principle have moved covered versus uncovered products differently inside the EU — an alternative explanation for any EU-specific movement of covered goods in the announcement window. Two checks bound this confound (§9.3, Table 2): a covered×EU-specific control built from pre-war (2019–2021) EU import shares from Russia, Belarus and Ukraine leaves the announcement coefficient at +0.590 (p=0.004), and a war×EU event study shows the exposure differential is absorbed largely *before* 2022, with no significant war×EU coefficient in 2022–2024 (p ≥ 0.24); the quantity and unit-value specifications behave similarly. But given the seed fragility of the baseline itself, these checks bound — they cannot eliminate — the war confound, and the war exposure is measured from trade-based import shares rather than firm-level sourcing data (Limitation viii). What we cannot yet observe is the definitive phase: certificate prices from January 2026 are outside the sample, and if they bite, the current null may give way to genuine decline. The main identification caveat remains the control sample itself (§9.3).

**(c') Firm-level contraction evidence and the product-level null.** Triantafyllou (2026) documents firm-level contraction: EU-exposed Indian firms discontinue some EU export lines after the announcement, and diversion offsets only about one fifth of it. Several features of our design could reconcile a firm-level contraction with our product-level null or positive point estimate, and we flag them rather than resolve them. First, aggregation: our unit is the HS6 product; if a contracting firm's EU sales are replaced by other exporters of the same product (composition within product), the product-level triple difference nets this out, while destination-year and product-year fixed effects absorb EU-wide import demand and India-wide product trends — margins at which firm-level reallocation across exporters of the same product is invisible. Second, treatment: Triantafyllou's treatment is the firm's covered share of EU exports (a continuous intensity), ours is binary product coverage interacted with destination; extensive-margin line exit at the firm level can occur while the product stays present in the aggregate. Third, sample and data: his evidence is quarterly firm-to-firm customs records through 2026Q1 with the decline dating to the quarter after the December 2022 political agreement, while our annual BACI data end in 2024 and cannot separate the political-agreement, adoption and reporting margins. Fourth, and most importantly, our own estimate is fragile to the control sample (§9.3): small firm-level contractions diluted by within-product composition would be hard to detect here, and the positive point estimate should not be read as evidence against contraction at the firm level. Establishing whether firm-level contraction and product-level persistence coexist requires linking the two margins, which we leave to future work.

**(d) Plain language for the policymaker.** *Question: Has the EU's carbon border tax already hurt India's exports? Answer: At the product (HS6 × destination) level, and on the evidence available so far, no — covered exports to the EU have not fallen since the policy was announced, through the first full year of reporting. But our positive point estimates are fragile, and we cannot yet distinguish "no effect" from "effects too small or too noisy to measure". Moreover, firm-level evidence points to contraction among exposed firms: Triantafyllou (2026) documents EU-bound export-line discontinuation among exposed Indian exporters with only about one fifth offset by diversion, and Vriz et al. (2026) find high-emission steel firms cutting EU shipments. The real test begins in January 2026, when certificates are priced.*

### 9.6 Hypothesis scorecard

- **H1 (negative coverage effect): NOT SUPPORTED in the anticipation window** — no evidence of a decline; the point estimate is positive, though not robustly so (§9.3).
- **H2 (intensity gradient): PARTIALLY / SUGGESTIVELY SUPPORTED** — negative in the baseline continuous specification (−0.214), but not significant with sector fixed effects and with a non-flat pre-period (§9.4).
- **H3 (diversion vs contraction): diversion is not the operative margin** — covered non-EU exports did not gain from an EU-specific decline (there is no evidence of one); there is no extensive-margin exit within the active margin either (§9.3).
- **H4 (timing): SUPPORTED on the onset margin only.** Effects date to the announcement window (2022 is the only conventionally significant year, p=0.050), and the fake-2018 placebo shows nothing (+0.040, p=0.82). But there is no incremental reporting-phase effect (+0.096, p=0.38): the timing pattern is onset at announcement, not progressive strengthening through the reporting phase.

### 9.7 Practical relevance

For exporters: through the reporting phase, CBAM has not measurably reduced EU demand for covered Indian products, and there is no evidence of extensive-margin exit within the active margin; preparation effort is about readiness for 2026, not damage control. For government: given that we cannot yet measure an aggregate trade effect reliably, the case for investing in installation-level emissions measurement, negotiating default values, and seeking recognition of India's Carbon Credit Trading Scheme (CCTS) rests on the design of the mechanism (which will price carbon from 2026) rather than on any observed anticipation-phase shock. For financial institutions: if the suggestive intensity gradient firms up with later data, cleaner production lines within covered sectors would be the natural lending focus; at present that signal is not statistically established.

---

## 10. Conclusion, Policy Implications and Future Research Gaps

### 10.1 Conclusion

Using a product × destination × year PPML triple-difference design on 2013–2024 BACI data, this paper examines the EU CBAM's anticipation and reporting phases for India's covered exports. The defensible finding is a null: through 2024, we find *no evidence* that covered exports to the EU declined after the announcement or during the transitional reporting phase, and no extensive-margin exit within the active margin (products India exports somewhere in that year). The announcement-window point estimate is positive (+0.515 log points), but it is not robust to control-sample re-draws (five alternative seeds give −0.101 to +0.142, all insignificant); design-based inference cuts both ways — the wild-cluster bootstrap on the OLS-log counterpart agrees with the clustered standard errors (p=0.012), while a 40-draw randomization test is inconclusive (p=0.25, smallest attainable 0.025) — so we do not interpret the positive estimate as a causal increase. The within-covered-goods carbon-intensity gradient (−0.214) is suggestive of a shift toward cleaner goods but does not survive sector fixed effects. CBAM's early phases have, on this evidence, not yet functioned as an export tax for India; whether composition shifts and what the definitive phase brings remain open questions.

### 10.2 Policy implications (tied to findings only)

None of the following relies on the fragile positive estimate as a robust finding; they follow from the null result, the mechanism design, and the suggestive composition evidence.

1. **MRV capacity is urgent regardless of the anticipation-phase result** (from the mechanism's design and the suggestive H2 gradient, Table 1 column 4): from January 2026, importers pay for embedded carbon, and default values penalise exporters without installation-level data. Public investment in emissions measurement — especially for MSMEs — is warranted by the regime itself, and would also position Indian exporters to benefit if the tentative shift toward cleaner goods continues.
2. **Negotiate defaults and recognition** (from the default-value regime + the suggestive gradient): with no Indian installation data in EU defaults, Indian exporters wear EU-average-plus penalties; recognition of CCTS carbon prices in the CBAM formula directly reduces the penalty Indian products face. This does not depend on any estimate in this paper.
3. **Do not panic on simulation-based decline estimates — and do not celebrate the null prematurely** (from H1 vs Goldar et al. 2026, and §9.3): observed anticipation-phase behaviour shows no decline so far, but our estimates lack the precision to rule out moderate effects; prepare for the definitive phase on monitoring, not on either forecast panic or complacency.
4. **Prepare exporters for 2026** (from the untested payment margin, Table 1 column 2): the reporting phase produced no incremental shock, but certificate payments begin in January 2026 — entirely outside our sample. Contingency support (green finance, product upgrading) should be timed to the definitive phase.

### 10.3 Limitations

(i) Post-definitive-phase data are not yet available; the payment margin is untested. (ii) Default embedded emissions are EU-side proxies for Indian installation-level values. (iii) Annual data cannot separate the October 2023 adoption from the January 2024 reporting start. (iv) The gravity covariates exclude RTAs after 2020; destination-year FEs absorb most of what RTAs would capture, but treaty changes in-window are imperfectly handled. (v) Results refer to products; firm exit and welfare effects are outside this design. (vi) HS6 aggregation hides within-product carbon-quality differences; the intensity gradient is a between-product statement. (vii) Part of any announcement-window movement may reflect EU importers front-running the 2026 payment date (anticipatory stock-building); the 2024 point estimate remains positive (+0.51, p=0.073) but the timing splits (§9.3) cannot separate persistence from front-loading, and the positive estimates are themselves not robust (§9.3); firm-level shipment timing data would be needed to settle this. (viii) The announcement window overlaps the Russia–Ukraine war and the 2022 European energy-price and import-composition shock, which hit EU steel and other covered-goods markets directly and is a candidate alternative explanation for any EU-specific movement of covered goods in 2022. A covered×EU-specific war-exposure control (pre-war 2019–2021 EU import shares from Russia, Belarus and Ukraine, interacted with EU×post-2022) leaves the announcement coefficient at +0.590 (p=0.004); a war×EU event study shows the exposure differential absorbed largely pre-2022, with no significant war×EU coefficient in 2022–2024 (p ≥ 0.24), and quantity and unit-value specifications behave similarly (Table 2). These checks bound, but cannot eliminate, the war confound: the exposure measure is trade-based rather than firm-level sourcing data, and given the baseline's seed fragility neither the war-controlled nor the baseline estimate should be read as robust. (ix) The EU maintained safeguard measures on steel imports throughout the window; while destination-year and product-year fixed effects absorb their aggregate incidence, their interaction with covered-product composition cannot be fully excluded with product-level data. (x) The UK's CBAM legislation (2023–2025, application from 2027) means "non-EU destinations" are not perfectly untreated after 2023; this contaminates the counterfactual in a direction that would *bias against* finding positive announcement effects, so the qualitative conclusion is unlikely to flip. (xi) The computational estimation sample retains all treated cells and all EU cells, plus a fixed-seed (42) random subset of uncovered non-EU HS6 products equal to three times the number of covered non-EU products (the EU-only check in the appendix provides the all-EU comparison, and — critically — the baseline estimate is sensitive to this seed, §9.3, which is why we do not interpret the positive point estimate as a robust causal effect). (xii) The panel is zero-filled within the active margin (products India exports somewhere in year t × destinations India exports to in year t): a covered product that exits *all* destinations in a year never enters the sample, so global extensive-margin exit is outside the design, which biases the design against finding declines.

### 10.4 Future research gaps

1. Re-estimate with 2026+ trade data to test the definitive-phase price channel (the same design applies).
2. Firm-level adaptation (Vriz et al. 2026 style) merged with product-level treatment to separate extensive-margin exit from intensive-margin reallocation.
3. The UK CBAM (2027) as a replication and spillover setting.
4. Welfare and employment pass-through in covered Indian clusters (steel districts, aluminium smelters).
5. Theory: formalise anticipation effects under compliance-cost uncertainty in BCA settings — the channel this paper documents empirically but models only verbally.

---


## 11. References

Antimiani, A., Costantini, V., Martini, C., Salvatici, L., & Tommasino, M. C. (2013). Assessing alternative solutions to carbon leakage. *Energy Economics, 36*, 299–311. https://doi.org/10.1016/j.eneco.2012.08.042

Bellora, C., & Fontagné, L. (2023). EU in search of a Carbon Border Adjustment Mechanism. *Energy Economics, 123*, 106673. https://doi.org/10.1016/j.eneco.2023.106673

Böhringer, C., Dube, I., Fischer, C., & Rutherford, T. F. (2026). Border carbon adjustments revisited (CESifo Working Paper; also World Bank Policy Research Working Paper No. 11500). https://doi.org/10.65864/txmg55siv6

Branger, F., & Quirion, P. (2014). Would border carbon adjustments prevent carbon leakage and heavy industry competitiveness losses? Insights from a meta-analysis of recent economic studies. *Ecological Economics, 99*, 29–39. https://doi.org/10.1016/j.ecolecon.2013.12.010

CEPII. (2026). *BACI: International trade database at the product level* (Version V202601) [Data set]. http://www.cepii.fr

Clausing, K. A., Colmer, J., Hsiao, A., & Wolfram, C. (2025). *The global effects of Carbon Border Adjustment Mechanisms* (NBER Working Paper No. 33723). https://doi.org/10.3386/w33723

Conte, M., Cotterlaz, P., & Mayer, T. (2022). The CEPII Gravity database (CEPII Working Paper No. 2022-05).

Dasgupta, P., & Mukhopadhyay, K. (2018). Pollution haven hypothesis and India's intra-industry trade: An analysis. *International Journal of Innovation and Sustainable Development, 12*(3), 287–297. https://doi.org/10.1504/ijisd.2018.091538

Dietzenbacher, E., & Mukhopadhyay, K. (2006). An empirical examination of the pollution haven hypothesis for India: Towards a Green Leontief Paradox? *Environmental and Resource Economics, 36*(4), 427–449. https://doi.org/10.1007/s10640-006-9036-9

Dissou, Y., & Eyland, T. (2011). Carbon control policies, competitiveness, and border tax adjustments. *Energy Economics, 33*(3), 556–564. https://doi.org/10.1016/j.eneco.2011.01.003

European Commission. (2026). *Default values for the definitive period* (Implementing Regulation (EU) 2025/2621 as corrected by Implementing Regulation (EU) 2026/1740) [Excel]. https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism/cbam-legislation-and-guidance_en

European Union. (2023). Regulation (EU) 2023/956 establishing a carbon border adjustment mechanism. *Official Journal of the European Union*, L 130, 16.5.2023.

European Union. (2025). Regulation (EU) 2025/2083 of 8 October 2025 as regards simplifying and strengthening CBAM. *Official Journal of the European Union*, L, 2025/2083, 17.10.2025. https://eur-lex.europa.eu/eli/reg/2025/2083/oj

Fajgelbaum, P. D., Goldberg, P. K., Kennedy, P. J., & Khandelwal, A. K. (2020). The return to protectionism. *Quarterly Journal of Economics, 135*(1), 1–55. https://doi.org/10.1093/qje/qjz036

Fontagné, L., & Schubert, K. (2023). The economics of border carbon adjustment: Rationale and impacts of compensating for carbon at the border. *Annual Review of Economics, 15*, 389–424. https://doi.org/10.1146/annurev-economics-082322-034040

Gaulier, G., & Zignago, S. (2010). BACI: International trade database at the product-level. The 1994–2007 version (CEPII Working Paper No. 2010-23).

Goldar, A., Goldar, B., Abhishek, K., Yadav, S., & Bhattacharya, P. (2026). Carbon Border Adjustment Mechanism (CBAM): Impact on India's steel exports to the EU and carbon tax incidence (ICRIER Working Paper No. 433). https://icrier.org/publications/carbon-border-adjustment-mechanism-cbam-impact-on-indias-steel-exports-to-the-eu-and-carbon-tax-incidence/

Karuppiah, P. (2026). Does the EU Carbon Border Adjustment Mechanism reduce India's engineering exports? Evidence from monthly product-level data [Preprint]. Research Square. https://doi.org/10.21203/rs.3.rs-11406718/v1

Keen, M., & Kotsogiannis, C. (2014). Coordinating climate and trade policies: Pareto efficiency and the role of border tax adjustments. *Journal of International Economics, 94*(1), 119–128. https://doi.org/10.1016/j.jinteco.2014.03.002

Kumari, N., & Ganguly, S. (2025). Destination-country CBAM scores, environmental performance, and India's exports: A PPML gravity approach. *Indian Economic Review, 60*(2), 259–269. https://doi.org/10.1007/s41775-026-00264-8

Rai, D., & Sen, S. (2025). Environmental regulations and pollution-intensive goods exports: Direction of India's trade specialization with CBAM on the horizon. *Climate Policy, 26*(3), 368–383. https://doi.org/10.1080/14693062.2025.2507220

Magacho, G., Espagne, E., & Godin, A. (2024). Impacts of the CBAM on EU trade partners: Consequences for developing countries. *Climate Policy, 24*(2), 243–259. https://doi.org/10.1080/14693062.2023.2200758

Perdana, S., & Vielle, M. (2022). Making the EU Carbon Border Adjustment Mechanism acceptable and climate friendly for least developed countries. *Energy Policy, 170*, 113245. https://doi.org/10.1016/j.enpol.2022.113245

Santos Silva, J. M. C., & Tenreyro, S. (2006). The log of gravity. *Review of Economics and Statistics, 88*(4), 641–658. https://doi.org/10.1162/rest.88.4.641

Triantafyllou, V. (2026). Taxing carbon across borders: Trade, pass-through, and green technology adoption (Job market paper, Cornell University). https://vaiostriantafyllou.github.io/docs/jmp_triantafyllou.pdf

Vriz, G. L., Cojoianu, T., Fischer, C., & Taschini, L. (2026). Early signs that the EU carbon border adjustment mechanism is reshaping EU–India steel trade. *Nature Climate Change, 16*(6), 737–741. https://doi.org/10.1038/s41558-026-02607-y

World Bank. (2026). *World Development Indicators* [Data set]. https://databank.worldbank.org/source/world-development-indicators


Zhong, J., & Pei, J. (2022). Beggar thy neighbor? On the competitiveness and welfare impacts of the EU's proposed carbon border adjustment mechanism. *Energy Policy, 162*, 112802. https://doi.org/10.1016/j.enpol.2022.112802

## Appendix: Tables and Figures

Figures 1–3 and the appendix tables report the full estimation output.

*Reproducibility: the analysis uses the reconciled CEPII BACI international trade database (HS12 revision, release V202601, 2012–2024; estimation restricted to 2013–2024, India as exporter), the CEPII Gravity database (V202211) for pair-level gravity covariates, World Bank World Development Indicators (November 2026 download) for GDP and population, Annex I of Regulation (EU) 2023/956 parsed from the official text for product coverage, and the Commission's definitive-period default embedded-emission values (Implementing Regulation (EU) 2025/2621 as corrected by Implementing Regulation (EU) 2026/1740; India sheet, 283 CN8 lines aggregated to HS6 means). The estimation sample is constructed at the HS6 product × destination × year level: all EU destinations and all covered products are retained, plus a random subset of uncovered non-EU products equal to three times the number of covered non-EU products (baseline seed 42; alternative seeds and 10× control samples reported in the sensitivity table); zero trade is filled within the active margin. Estimates use PPML with product-year and destination-year fixed effects (Python, with the `pyfixest` package); wild-cluster bootstrap and randomization inference follow the procedures described in §9.3 with the seeds reported alongside each result. All code and data are available from the author on request.*
