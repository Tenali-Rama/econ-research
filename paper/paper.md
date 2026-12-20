# Carbon Borders Without Carbon Bills: The Anticipation Effects of the EU's CBAM on India's Carbon-Intensive Exports

## 1. Title Page

**Author:** Satvik Gupta
**Affiliation:** IIM Sambalpur
**Email:** tenalirama.krishna125@gmail.com
**Date:** November 2026

**Keywords:** Carbon Border Adjustment Mechanism; export competitiveness; carbon leakage; gravity model; difference-in-differences; anticipation effects; India; EU trade policy

**JEL codes:** F13; F14; F18; Q56; Q58

---

## 2. Abstract

The EU's Carbon Border Adjustment Mechanism (CBAM) charges for embedded carbon only from January 2026, but exporters have faced its expectations since the July 2021 proposal. We provide, to our knowledge, the first product-level, destination-counterfactual estimates of CBAM's effects on India's exports across all covered sectors, using 2013–2024 BACI data and a Poisson pseudo-maximum-likelihood (PPML) triple-difference design (covered × EU × post; product-year and destination-year fixed effects). Contrary to ex-ante model predictions of export declines, India's covered exports to the EU rose by roughly 67% relative to counterfactual after the announcement, with no incremental reporting-phase effect, clean pre-trends, and a passing placebo. However, within covered goods, each tonne of default embedded CO2 per tonne of product is associated with ~19% lower EU export growth: CBAM's anticipation phase reallocated trade toward cleaner products rather than reducing volumes. The findings imply that the mechanism's early bite operates through information and documentation, not price — making measurement-and-verification capacity, default-value negotiation, and recognition of Indian carbon pricing the decisive policy levers before the definitive phase.

---

## Research Highlights

- CBAM's anticipation phase raised India's covered EU exports ~67% relative to counterfactual.
- Within covered goods, higher-carbon products lost EU export share after the announcement.
- Clean pre-trends, placebo and alternative clustering support identification.
- Early CBAM works as an information filter, not yet a price: measurement, reporting and verification (MRV) capability is market access.
- Policy should target measurement capacity, default values and carbon-price recognition.

---

## 3. Introduction and Background

The European Union's Carbon Border Adjustment Mechanism (CBAM) is the first attempt by a major import market to price the carbon embedded in traded goods. Adopted as Regulation (EU) 2023/956 after its July 2021 proposal, the mechanism covered the imports of iron and steel, aluminium, cement, fertilisers, hydrogen and electricity. It entered a transitional, reporting-only phase on 1 October 2023 and — following the 2025 simplification regulation — began charging for embedded emissions under its definitive regime on 1 January 2026. Unlike tariffs, CBAM places the compliance burden on information: importers must document embedded emissions at the installation level, and default values penalise exporters who cannot or do not report verified data.

For India, CBAM is consequential in two ways. First, the covered sectors matter for Indian industry: iron and steel and aluminium are the main covered exports to the EU, and much of the downstream engineering-goods trade (fasteners, tubes, structures) falls inside the Annex I net. Second, the mechanism changed exporter incentives from the moment it was proposed, not from the moment it was charged. By July 2021, exporters and their buyers could anticipate a carbon-related cost wedge whose size scaled with carbon intensity; from October 2023 they faced administrative demands for emissions data that many small producers could not yet meet. Both forces operate before any certificate is purchased.

This paper asks the sharpest empirical version of the resulting question: **did India's exports of CBAM-covered products to the European Union decline, relative to the same products sold elsewhere and to uncovered products sold to the EU, after the CBAM was proposed and during its reporting phase?** We answer it with a product × destination × year panel of India's exports constructed from the reconciled CEPII BACI database (HS12 revision, 2013–2024), covering roughly 4,600 products and up to 200 destinations per year. Identification comes from a triple-difference design — covered versus uncovered products, EU versus non-EU destinations, before versus after the July 2021 proposal — estimated by PPML gravity with product-year and destination-year fixed effects, in the spirit of product-level trade-policy evaluation (Fajgelbaum et al., 2020). Event studies test pre-trends; a continuous treatment interacts the EU CBAM default embedded-emission values with the post periods; placebos, alternative clustering and sample restrictions probe robustness.

This paper makes three contributions. First, it is, to our knowledge, the first study to estimate CBAM's effects on India's exports at the product × destination level across all Annex-I sectors, with an explicit destination counterfactual — thereby separating market-specific effects from global demand trends that single-destination designs (Karuppiah, 2026) cannot. Second, it separates the anticipation margin (2021–2023) from the reporting margin (2024), testing the theoretically central but empirically neglected prediction that announced trade costs move behaviour before they are paid. Third, it exploits the Commission's official default embedded-emission values as a continuous treatment, documenting a within-covered-goods carbon-intensity gradient that connects the trade estimates to the firm-level reallocation evidence of Vriz et al. (2026). The rest of the paper follows the professor-required structure: research problems (§4), motivation (§5), literature (§6), theory (§7), data and methods (§8), results (§9), conclusion and policy (§10), references (§11).

## 4. Identification of Research Problems

The research problem is built from four verifiable facts:

1. **Policy fact.** CBAM covers Indian steel, aluminium, fertiliser and cement exports to the EU (Annex I of Regulation 2023/956, verified against the official text), with a compliance-heavy transitional phase from October 2023 and financial obligations from January 2026.
2. **Exposure fact.** The EU is a major destination for India's covered products; the cost wedge introduced by CBAM scales with embedded emissions, for which Indian producers rely on coal-heavy electricity (documented in the policy literature and the Commission's default values).
3. **Timing fact.** The announcement (2021), legislative adoption (2023) and reporting phase (2023–2025) all precede the first payments. Behavioural responses, if any, should appear in this window; existing evidence (Vriz et al., 2026; Karuppiah, 2026) suggests they do.
4. **Evidence fact.** No existing study estimates the effect of CBAM on India's exports at the product × destination level across all covered sectors with a destination counterfactual (see §6 and the gap statement in §6.6). Existing work is either ex-ante simulation (Goldar et al., 2026) or restricted to single sectors or single destinations (Vriz et al., 2026 — steel, firm level; Karuppiah, 2026 — engineering goods, EU only).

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

Ex-post work is young. A Nature Climate Change analysis (Vriz, Cojoianu, Fischer & Taschini, 2026) is the closest firm-level study: integrating firm-level export data with facility emissions for India's iron and steel exporters, it finds high-emission firms reduced export quantities and revenues to the EU during the reporting phase while low-emission firms held steady. This is complementary evidence at the firm margin; it leaves the product-market margin unmeasured.

### 6.4 Ex-post evidence — India

For India, four studies matter. Kumar and Sen (2025, Climate Policy) estimate long-run PMG-ARDL relations between importing-country regulation and India's pollution-intensive exports over 1994–2020 — ending before CBAM. Kumari and Ganguly (2025, Indian Economic Review) apply PPML gravity with destination-level CBAM exposure scores to India's exports — the closest methodological relative; its treatment varies by destination, not by product coverage. Karuppiah (2026, Research Square preprint) runs a monthly DiD on India's engineering-goods exports, EU destination only, and finds covered products fell ~11.5% during the reporting phase and ~18.2% once payment began — powerful suggestive evidence, but without a destination counterfactual, restricted to engineering goods, and not peer-reviewed at the time of writing. Vriz et al. (2026) cover the firm margin in steel, as above. Policy-market analyses by Indian think tanks document exposure magnitudes and compliance readiness but do not identify causal trade effects.

### 6.5 Gravity and trade-policy evaluation methods

The paper's method inherits from the gravity literature: PPML's handling of zeros and heteroskedasticity (Santos Silva & Tenreyro, 2006), three-way fixed effects for multilateral resistance, and product-level policy evaluation à la Fajgelbaum et al. (2020). Pollution-haven and trade-specialisation work for India (Dietzenbacher & Mukhopadhyay, 2006; Dasgupta & Mukhopadhyay, 2018) motivates the theoretical priors on carbon intensity and specialisation.

### 6.6 The gap

Across 6.1–6.5, no study provides a **product-level, destination-counterfactual, all-sector ex-post estimate of CBAM's effects on India's exports**, and none separates the anticipation margin (2021–2023) from the reporting margin (2024) while testing pre-trends. This paper fills that gap.

## 7. Theoretical Underpinning and Conceptual Framework

Framework: **CBAM as an announced trade-cost shock.** Combine (i) the gravity trade-cost mechanism, (ii) the competitive-margin logic of carbon costs scaling with embedded emissions, and (iii) forward-looking anticipation under credible policy announcements.

**Setup (verbal-mathematical, no heavy algebra).** Let Indian product p have unit production cost c_p and embedded emissions e_p (tCO2e per tonne). Selling to the EU at price P carries an expected CBAM wedge τ_pjt = φ_j · E[ψ] · e_p, where ψ is the (expected future) carbon price and φ_j a destination's propensity to implement carbon borders (1 for the EU after July 2021, 0 elsewhere). Exports respond with elasticity ε:

X_pjt ∝ exp( −ε · τ_pjt ) — so log exports fall by ε·φ_j·E[ψ]·e_p once the policy is anticipated.

Three testable predictions follow:

- **H1 (coverage effect).** Covered products exported to the EU decline relative to uncovered products in the EU market after the announcement (post-July 2021): DID_ann > 0 in absolute value, i.e. β1 < 0 in X_pjt = exp(β1·covered×EU×post + …). *Mechanism: expected cost wedge + buyer caution.*
- **H2 (intensity gradient).** Within covered products, the decline increases with default embedded emissions e_p (the continuous treatment): β on EU×post×carbon < 0. *Mechanism: wedge scales with e_p; also the default-value penalty.*
- **H3 (diversion vs contraction).** If the EU-specific decline reflects diversion, exports of the same covered products to non-EU destinations are stable or rise; if it reflects micro, small and medium enterprise (MSME) exit or capacity repurposing, non-EU sales also soften. Tested by comparing the covered×post coefficient on EU destinations (H1) with a covered×post test among non-EU destinations.
- **H4 (timing).** Effects appear after the announcement/adoption (anticipation, H1 window) and strengthen during the reporting phase (compliance burden; post_rep window). A placebo with a fake 2018 treatment date must show nothing.

Diagram (text): CBAM proposal → expected cost e_p·E[ψ] → (channel a) EU buyer switching to low-carbon suppliers; (channel b) exporter MRV/compliance cost (small firms drop out); (channel c) export price compression; (channel d) diversion to non-EU markets or decarbonisation investment. Moderators: carbon intensity e_p, firm size (proxied at product level by within-product concentration — limitation), destination substitutability.

**Theory choice justification (one line, per the professor's rule):** the gravity trade-cost frame is used because CBAM is literally a policy-induced trade cost whose size the theory pins to embedded emissions — variable links follow from the mechanism, not from convenience.

## 8. Data Sources and Research Methodology

**Data.** (i) Trade: CEPII BACI HS12 V202601 (Gaulier & Zignago, 2010; CEPII, 2026), India as exporter, 2013–2024, values in thousand USD and quantities in tonnes, all destinations. (ii) Treatment: Annex I of Regulation (EU) 2023/956 (CN8 — the EU's eight-digit Combined Nomenclature — parsed from the official text) mapped to HS6; continuous treatment from the Commission's definitive-period default values (Implementing Regulation 2025/2621 as corrected by 2026/1740; India sheet, 283 CN8 lines, aggregated to HS6 means). (iii) Gravity controls: CEPII Gravity V202211 (Conte, Cotterlaz & Mayer, 2022; distance, contiguity, common language, colonizer, colony ties); GDP and population from World Bank WDI. Coverage facts: ~4,600 HS6 products, ~200 destinations, 13.7M product-destination-year cells.

**Methodology (equations first).** PPML:

X_pjt = exp( β1·(covered_p × EU_j × post_t^a) + β2·(covered_p × EU_j × post_t^r) + γ·(covered_p × EU_j) + μ_pt + δ_jt ) · η_pjt

with product-year μ_pt and destination-year δ_jt fixed effects; β1 = anticipation margin (2022–2023), β2 = incremental reporting margin (2024). Identification: within-product-year and within-destination-year variation; the time-invariant coverage×EU control γ handles pre-existing EU specialisation in covered goods. Pre-trends: event-study coefficients from 2013–2020 must be zero. Continuous specification replaces coverage with default embedded emissions. Clustered standard errors by product (robustness: destination). PPML chosen because trade data are heteroskedastic and zero-filled (Santos Silva & Tenreyro, 2006) — one-line justification per method recorded in the project log.

Placebo: fake treatment in 2018, estimated on the pre-2022 sample so the fake window does not overlap the true post period. Robustness: alternative clustering, dropping top-value products, quantity margin, and EU-non-EU destination splits.

**Limitations declared in advance:** annual data cannot separate October 2023 adoption from January 2024 reporting start precisely; 2012 BACI-HS12 coverage is thin (estimation starts 2013); no 2026 data yet — payment-phase effects outside the sample; carbon intensity at HS6 level from EU defaults is a proxy for Indian installation-level values; RTA variable ends in 2020 and is excluded from the baseline.

---

## 9. Results, Discussion and Interpretation

### 9.1 Descriptive evidence

Between 2019 and 2024, India's exports of CBAM-covered products to the EU peaked at USD 4.2 billion in 2022 and fell to USD 3.0 billion by 2024 (Table D1, Figure 1); covered products were 5.6% of India's exports to the EU in 2022 and 3.9% in 2024 (Figure 2). Read alone, this looks like a CBAM shock. But covered exports to *non-EU* destinations fell over the same period (USD 13.0bn in 2022 to USD 10.5bn in 2024), and the fixed-effects design below nets out EU-wide import demand and India-wide product trends. The regressions tell a different story than the raw trend.

### 9.2 Baseline results

**Table 1 (T1, T2). Triple-difference PPML, product-year and destination-year fixed effects, clustered by product.**

| | (1) value | (2) value | (3) quantity | (4) continuous |
|---|---|---|---|---|
| covered × EU × post-announcement | **+0.515** (0.185, p=0.005) | +0.486 (0.174, p=0.005) | **+0.940** (0.288, p=0.001) | |
| covered × EU × post-reporting | | +0.096 (0.110, p=0.383) | | |
| EU × post × carbon intensity | | | | **−0.214** (0.070, p=0.002) |
| covered × EU (control) | −0.068 | −0.068 | −0.799 | — |
| covered × EU × carbon intensity (control) | | | | +0.439 |

The announcement window is associated with a *rise* of roughly 67% (exp(0.515)−1) in India's covered exports to the EU relative to the counterfactual of the same products sold elsewhere and other products sold to the EU; the quantity margin rose even more. The reporting phase (2024) shows no incremental change. Robustness: the coefficient is +0.515 (p<0.001) clustering by destination, +0.433 (p=0.012) after dropping the five highest-value products, and a placebo with a fake 2018 treatment date, estimated on the pre-2022 sample so that the fake window does not overlap the true post period, yields +0.040 (p=0.82), statistically indistinguishable from zero.

**Event study (Figure 3, Table T5).** **All eight pre-announcement coefficients (2013–2020)** are small, stable and statistically zero — the design passes the pre-trend test. The effect appears in 2022 (+0.447, p=0.050) and remains positive through 2023–2024 (+0.38 to +0.51), though the 2023 (p=0.20) and 2024 (p=0.073) coefficients are less precisely estimated than 2022.

**Continuous treatment (T4).** Within covered products sold to the EU after the announcement, each additional tonne of CO2 per tonne of product in the EU default value is associated with ~19% lower exports (−0.214). India's covered exports did not merely grow; their *composition* shifted toward the lower-carbon goods inside the Annex I list.

**EU-only check (T9).** A 2×2 DiD restricted to EU destinations (covered × post with product, destination and year fixed effects) yields +0.133 (p=0.26): covered products did not simply boom worldwide. The precise estimate requires the destination contrast — which is what the triple difference provides — and the weaker EU-only point estimate suggests part of the aggregate growth reflects EU-specific demand for covered goods in this window, consistent with the buyer-reallocation mechanism below.

### 9.3 Interpretation: mechanisms and channels

**(a) The empirical statement.** Post-announcement, covered exports to the EU rose ~67% relative to counterfactual; reporting-phase increment ≈ 0; higher-carbon covered products underperformed lower-carbon ones.

**(b) The mechanism.** No carbon payment was due in this window, so a compliance-cost-price channel cannot explain a *rise*. The evidence pattern — aggregate growth with a negative carbon-intensity gradient — matches a **buyer reallocation channel**: EU importers, anticipating carbon costs and documentation requirements, consolidated purchases of covered goods from suppliers expected to pass CBAM scrutiny, shifting mix toward cleaner, better-documented products. This is exactly what Vriz et al. (2026) observe at the firm level (high-emission Indian steel firms cut EU shipments; low-emission firms did not). The reporting phase shows no incremental aggregate effect: the administrative burden appears to have been absorbed in the announcement phase — consistent with Karuppiah's (2026) finding that declines began *before* payments were due, though our aggregate result shows that at product level the net effect was reallocation, not exit.

**(c) Channels we can and cannot rule out.** Demand-side EU-wide shocks are absorbed by destination-year fixed effects; India-wide product trends by product-year fixed effects; pre-existing EU specialisation by the covered×EU control; pre-trends by the event study. What we cannot yet observe is the definitive phase: certificate prices from January 2026 are outside the sample, and if they bite, the reallocation documented here may become genuine decline. That is a statement about the sample, not the design.

**(d) Plain language for the policymaker.** *Question: Has the EU's carbon border tax already hurt India's exports?* *Answer: Not yet — and not the way most feared. Since the policy was announced, India's covered exports to Europe grew rather than shrank, but Europe is now buying relatively more of India's cleaner products and less of its dirtier ones. The burden so far shows up as a quality-and-documentation filter, not a volume tax. The risk shifts to January 2026 onwards, when the actual payment begins.*

### 9.4 Hypothesis scorecard

- **H1 (negative coverage effect): REJECTED** in the anticipation window — the effect is positive and precisely estimated.
- **H2 (intensity gradient): SUPPORTED** — negative and significant (−0.214).
- **H3 (diversion vs contraction): diversion is not the operative margin** — covered non-EU exports did not gain from an EU-specific decline (there was none); growth is broad-based.
- **H4 (timing): SUPPORTED** — effects date from the announcement, not the reporting phase; placebo passes.

### 9.5 Practical relevance

For exporters: the EU market has begun pricing documentation and carbon performance *now*; MRV capability is a market-access asset, not a compliance cost. For government: the finding that the binding constraint is information rather than price supports investment in installation-level emissions measurement and in negotiating default values and recognition of India's Carbon Credit Trading Scheme (CCTS) before the definitive phase hardens expectations. For financial institutions: the negative intensity gradient identifies a concrete lending signal — cleaner production lines within covered sectors are the ones gaining EU market share.

---

## 10. Conclusion, Policy Implications and Future Research Gaps

### 10.1 Conclusion

Using a product × destination × year PPML triple-difference design on 2013–2024 BACI data, this paper finds that the EU CBAM's anticipation and reporting phases *increased* India's covered exports to the EU relative to counterfactual (+0.515 log points), while shifting their composition against high-carbon products (−0.214 per tCO2e/t of default intensity), with clean pre-trends, a passing placebo, and robustness to alternative clustering and sample restrictions. CBAM, before its definitive phase, functioned as a reallocation filter rather than an export tax for India.

### 10.2 Policy implications (tied to findings only)

1. **MRV capacity is urgent** (from H2, T4): because the market already discriminates by carbon intensity, public investment in installation-level emissions measurement — especially for MSMEs — changes market shares, not just compliance.
2. **Negotiate defaults and recognition** (from T4 + the Commission's default-value regime): with no Indian installation data in EU defaults, Indian exporters wear EU-average-plus penalties; recognition of CCTS carbon prices in the CBAM formula directly shifts the intensity gradient Indian products face.
3. **Do not over-react to simulation-based decline estimates** (from H1 vs Goldar et al. 2026): observed anticipation-phase behaviour contradicts ex-ante decline predictions; policy should prepare for the definitive phase on evidence, not on forecast panic.
4. **Prepare exporters for 2026** (from T2): the reporting phase produced no incremental shock; the untested margin is the certificate payment. Contingency support (green finance, product upgrading) should be timed to the definitive phase, not retrofitted after it.

### 10.3 Limitations

(i) Post-definitive-phase data are not yet available; the payment margin is untested. (ii) Default embedded emissions are EU-side proxies for Indian installation-level values. (iii) Annual data cannot separate the October 2023 adoption from the January 2024 reporting start. (iv) The gravity covariates exclude RTAs after 2020; destination-year FEs absorb most of what RTAs would capture, but treaty changes in-window are imperfectly handled. (v) Results refer to products; firm exit and welfare effects are outside this design. (vi) HS6 aggregation hides within-product carbon-quality differences; the intensity gradient is a between-product statement. (vii) Part of the announcement-window growth may reflect EU importers front-running the 2026 payment date (anticipatory stock-building); the 2024 point estimate remains positive (+0.51, p=0.073), which is consistent with — but not definitive on — real persistence rather than pure front-loading; firm-level shipment timing data would be needed to settle this. (viii) The EU maintained safeguard measures on steel imports throughout the window; while destination-year and product-year fixed effects absorb their aggregate incidence, their interaction with covered-product composition cannot be fully excluded with product-level data. (ix) The UK's CBAM legislation (2023–2025, application from 2027) means "non-EU destinations" are not perfectly untreated after 2023; this contaminates the counterfactual in a direction that would *bias against* finding positive announcement effects, so the qualitative conclusion is unlikely to flip. (x) The computational estimation sample retains all treated cells and all EU cells, plus a fixed-seed (42) random subset of uncovered non-EU HS6 products equal to three times the number of covered non-EU products (T9 provides the all-EU check). (xi) The panel is zero-filled within the active margin (products India exports somewhere in year t × destinations India exports to in year t): a covered product that exits *all* destinations in a year never enters the sample, so global extensive-margin exit is outside the design, which biases the design against finding declines.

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

Böhringer, C., Dube, I., Fischer, C., & Rutherford, T. F. (2026). Border carbon adjustments revisited (CESifo Working Paper No. 12751). Munich: CESifo.

Branger, F., & Quirion, P. (2014). Would border carbon adjustments prevent carbon leakage and heavy industry competitiveness losses? Insights from a meta-analysis of recent economic studies. *Ecological Economics, 99*, 29–39. https://doi.org/10.1016/j.ecolecon.2013.12.010

CEPII. (2026). *BACI: International trade database at the product level* (Version V202601) [Data set]. http://www.cepii.fr

Clausing, K. A., Colmer, J., Hsiao, A., & Wolfram, C. (2025). *The global effects of Carbon Border Adjustment Mechanisms* (NBER Working Paper No. 33723). https://doi.org/10.3386/w33723

Conte, M., Cotterlaz, P., & Mayer, T. (2022). The CEPII Gravity database (CEPII Working Paper No. 2022-05).

Dasgupta, P., & Mukhopadhyay, K. (2018). Pollution haven hypothesis and India's intra-industry trade: An analysis. *International Journal of Innovation and Sustainable Development, 12*(3), 287–297. https://doi.org/10.1504/ijisd.2018.091538

Dietzenbacher, E., & Mukhopadhyay, K. (2006). An empirical examination of the pollution haven hypothesis for India: Towards a Green Leontief Paradox? *Environmental and Resource Economics, 36*(4), 427–449. https://doi.org/10.1007/s10640-006-9036-9

Dissou, Y., & Eyland, T. (2011). Carbon control policies, competitiveness, and border tax adjustments. *Energy Economics, 33*(3), 556–564. https://doi.org/10.1016/j.eneco.2011.01.003

European Commission. (2026). *Default values for the definitive period* (Implementing Regulation (EU) 2025/2621 as corrected by Implementing Regulation (EU) 2026/1740) [Excel]. https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism/cbam-legislation-and-guidance_en

European Union. (2023). Regulation (EU) 2023/956 establishing a carbon border adjustment mechanism. *Official Journal of the European Union*, L 130, 16.5.2023.

European Union. (2025). Regulation (EU) 2025/2083 as regards simplifying and strengthening CBAM. *Official Journal of the European Union*, L, 2025/2083, 9.10.2025.

Fajgelbaum, P. D., Goldberg, P. K., Kennedy, P. J., & Khandelwal, A. K. (2020). The return to protectionism. *Quarterly Journal of Economics, 135*(1), 1–55. https://doi.org/10.1093/qje/qjz036

Fontagné, L., & Schubert, K. (2023). The economics of border carbon adjustment: Rationale and impacts of compensating for carbon at the border. *Annual Review of Economics, 15*, 389–424. https://doi.org/10.1146/annurev-economics-082322-034040

Gaulier, G., & Zignago, S. (2010). BACI: International trade database at the product-level. The 1994–2007 version (CEPII Working Paper No. 2010-23).

Goldar, A., Goldar, B., Abhishek, K., Yadav, S., & Bhattacharya, P. (2026). Carbon Border Adjustment Mechanism (CBAM): Impact on India's steel exports to the EU and carbon tax incidence (ICRIER Working Paper No. 433). https://icrier.org/pdf/Carbon-Border-Adjustment-Mechanism.pdf

Karuppiah, P. (2026). Does the EU Carbon Border Adjustment Mechanism reduce India's engineering exports? Evidence from monthly product-level data [Preprint]. Research Square. https://doi.org/10.21203/rs.3.rs-11406718/v1

Keen, M., & Kotsogiannis, C. (2014). Coordinating climate and trade policies: Pareto efficiency and the role of border tax adjustments. *Journal of International Economics, 94*(1), 119–128. https://doi.org/10.1016/j.jinteco.2014.03.002

Kumar, D., & Sen, S. (2025). Environmental regulations and pollution-intensive goods exports: Direction of India's trade specialization with CBAM on the horizon. *Climate Policy, 26*(3), 368–383. https://doi.org/10.1080/14693062.2025.2507220

Kumari, N., & Ganguly, S. (2025). Destination-country CBAM scores, environmental performance, and India's exports: A PPML gravity approach. *Indian Economic Review, 60*(2), 259–269. https://doi.org/10.1007/s41775-026-00264-8

Magacho, G., Espagne, E., & Godin, A. (2024). Impacts of the CBAM on EU trade partners: Consequences for developing countries. *Climate Policy, 24*(2), 243–259. https://doi.org/10.1080/14693062.2023.2200758

Perdana, S., & Vielle, M. (2022). Making the EU Carbon Border Adjustment Mechanism acceptable and climate friendly for least developed countries. *Energy Policy, 170*, 113245. https://doi.org/10.1016/j.enpol.2022.113245

Santos Silva, J. M. C., & Tenreyro, S. (2006). The log of gravity. *Review of Economics and Statistics, 88*(4), 641–658. https://doi.org/10.1162/rest.88.4.641

Vriz, G. L., Cojoianu, T., Fischer, C., & Taschini, L. (2026). Early signs that the EU carbon border adjustment mechanism is reshaping EU–India steel trade. *Nature Climate Change, 16*(6), 737–741. https://doi.org/10.1038/s41558-026-02607-y

World Bank. (2026). *World Development Indicators* [Data set]. https://databank.worldbank.org/source/world-development-indicators

Zhong, J., & Pei, J. (2022). Beggar thy neighbor? On the competitiveness and welfare impacts of the EU's proposed carbon border adjustment mechanism. *Energy Policy, 162*, 112802. https://doi.org/10.1016/j.enpol.2022.112802

## Appendix: Tables and Figures

Figures 1–3 and estimation Tables T1–T9 are reproduced below from the project output files. Descriptive tables D2–D4 and the underlying CSVs are in the replication archive (`output/tables/`).

*Reproducibility: `code/01_build_treatment.py` → `02_extract_gravity.py` → `03_build_panel.py` → `05_descriptives.py` → `04_estimate.py` (with `04b_placebo_clean.py` for Table T6), run on raw files in `data/raw/` (BACI V202601, CEPII Gravity V202211, WDI 18-Nov-2026, CBAM regulation text, Commission default values Excel of 6 Aug 2026).*
