# CBAM & Indian Exports: Step-by-Step Plan (Using Z.ai)

Goal: a publishable paper, built to the professor's logic: **problem, gap, literature, theory, data and model, results, mechanisms, policy.**
Companion file: *01_Project_Context.md* (topic, professor's brief and guidance).

## 0. Ground Rules

- Z.ai drafts, structures, codes and critiques. **You** verify every citation, number and result.
- Never accept a reference you haven't opened. AI tools can misremember or invent papers.
- Never let the AI invent data or results. All results come from code you ran on real data.
- Keep a **running log** (decisions, data sources, versions, why each method was chosen). The professor wants every method justified.
- Work one section per chat. Paste your log and latest draft at the start of each.

## 1. Setup (Day 1)

- Create a Z.ai project and add both files as sources: *01_Project_Context.md* and this plan.
- Set the instruction once: *"Act as a co-author in international trade and environmental economics. Be critical. Flag anything unverified."*
- Fix the scope now:
  - Policy: EU CBAM (transitional Oct 2023 to Dec 2025; definitive charges from 2026). Check the latest status and the UK CBAM plan.
  - Sectors: iron and steel, aluminium, cement, fertilisers, hydrogen, electricity.
  - Unit: HS 6-digit product x destination x year (best), or firm level.

## 2. Problem and Research Gap (professor's #1 priority)

- Ask Z.ai for 5 candidate research questions. Pick one that is narrow and testable. Example: *Did CBAM exposure reduce India's exports of covered products to the EU relative to uncovered products and other destinations?*
- Map gaps in four types: **theoretical, empirical, data, policy/method.**
- Gap-check protocol:
  - Search Google Scholar, SSRN, RePEc, NBER, ICRIER, CSEP, CEEW, TERI with 15+ keyword combinations.
  - Ask Z.ai to organise findings in a gap table: *study, country, data, method, finding, what it misses.*
  - Expect most existing work to be ex-ante simulation (CGE) rather than ex-post estimation. Verify this yourself.
- Define novelty in three places: **data** (new period or granularity), **method** (beyond baseline), **context** (India-specific).
- Write 2 to 3 hypotheses. Each must follow from theory.

## 3. Title, Keywords, JEL, Highlights

- Draft after the gap is fixed. Ask for 10 titles; pick one.
- Keywords: CBAM, carbon leakage, export competitiveness, carbon-intensive industries, India, trade policy.
- JEL candidates: **F13, F14, F18, Q56, Q58, O53.** Check the official JEL list.
- Highlights: 3 to 5 bullets, each under 85 characters.
- Rewrite at the end to match actual results.

## 4. Literature Review

- Build the library first: 40 to 60 papers. Use Zotero. Download PDFs.
- Upload PDFs to Z.ai. Ask for: question, data, method, result, limitation per paper.
- Organise by theme, not by author:
  - Carbon leakage and pollution haven literature
  - Environmental regulation and trade (Porter hypothesis, competitiveness)
  - CBAM impact studies (EU, India, developing countries)
  - Gravity and trade-policy evaluation methods
- Global vs India split: show what exists globally, then what is missing for India.
- End with the gap in one paragraph. Verify every citation.

## 5. Theory and Conceptual Framework

- Rule: no relationship without a theory. Conceptual or graphical is acceptable; maths is optional.
- Candidate foundations:
  - Pollution haven and pollution halo hypotheses
  - Heckscher-Ohlin with environmental endowments
  - Trade costs in a gravity framework (CBAM as an ad valorem-like cost)
  - Porter hypothesis (regulation can induce innovation)
  - Melitz heterogeneous firms (exit and selection under added costs)
- Ask Z.ai for a diagram: **CBAM, cost shock, carbon intensity of the exporter, export price/volume, diversion to other markets or decarbonisation.**
- Optional: a simple model where the cost shock scales with embedded emissions per unit. Testable prediction: *higher carbon intensity means a larger export decline.*
- Map each hypothesis to one prediction.

## 6. Data

- Trade flows: **CEPII BACI, UN Comtrade, WITS**; India's data via the Ministry of Commerce TradeStat.
- Gravity controls: **CEPII Gravity** (distance, FTAs, common language); GDP from World Bank WDI.
- Carbon intensity: EU CBAM default values, **EXIOBASE, OECD TiVA/ICIO, EDGAR**, or Indian studies (CEEW, CSTEP).
- Optional firm level: CMIE **Prowess**, ASI (Annual Survey of Industries).
- Always record: source, version, download date, HS revision, cleaning steps.
- Have Z.ai write the cleaning code. Check outputs by hand on 10 random rows.
- Reality check: definitive CBAM began in 2026, so post-treatment data is short. Plan for **anticipation effects** (announcement 2021, transitional reporting 2023). State this limit openly.

## 7. Methodology (justify every choice)

- **Baseline:** gravity model by **PPML** (handles zeros and heteroskedasticity) with exporter-year, importer-year and pair fixed effects.
- **Identification:**
  - Difference-in-differences: covered vs uncovered products x EU vs other destinations x pre/post (triple difference).
  - Event-study plot to test pre-trends.
  - Continuous treatment: interact post with carbon intensity.
- **Extensions (the novelty layer):** heterogeneity by sector, firm size or export intensity; synthetic DiD or synthetic control as a check.
- **Time-series checks (professor's emphasis):**
  - Test stationarity first (panel unit roots: IPS, CIPS).
  - If non-stationary, use cointegration (Pedroni, Westerlund) or ARDL.
  - If stationary, use fixed vs random effects with a Hausman test.
  - Write one line justifying each choice.
- **Robustness:** alternative HS aggregation, placebo (fake treatment date), drop top products, alternative carbon measures, leave-one-out destinations, product-level clustering.
- Write the estimating equation **before** you run anything.

## 8. Running the Analysis

- Use Python, Stata or R (suggested: Python with `pyfixest` / `statsmodels`, or Stata with `ppmlhdfe`). If Z.ai has a code-execution feature, use it; otherwise run locally.
- Workflow: Z.ai writes script, you run it, paste errors and output back, Z.ai diagnoses.
- Ask Z.ai to **audit your code** for merge errors, leakage and wrong clustering.
- Save scripts and logs. Aim for full reproducibility.
- Re-run everything from raw data once before writing results.

## 9. Results, Discussion and Interpretation

- Present: descriptives, baseline, identification, heterogeneity, robustness.
- Interpret in three layers:
  1. **Statistical:** *"+10% in carbon intensity leads to x% lower exports."*
  2. **Mechanism:** which channel? Cost pass-through, buyer switching, diversion to other markets, exit of small firms, investment in cleaner production. Use real evidence, not speculation.
  3. **Plain language:** a question a policymaker can answer. Example: *What happens to Indian steel jobs and revenue if CBAM costs are not offset?*
- Bring in the actors: government policy, financial institutions, industry associations, EU buyers.
- Report null or weak results honestly. Journals accept them if the design is sound.

## 10. Conclusion, Policy and Future Research

- Conclusion: answer each hypothesis in one line.
- Policy implications, tied to your findings only:
  - India's carbon pricing or an ETS (the Carbon Credit Trading Scheme)
  - Negotiation levers (India-EU trade talks, WTO, recognition of domestic carbon price)
  - Green finance for MSME exporters
  - Monitoring, reporting and verification capacity
- Limitations: short post period, product-level carbon proxies, EU-only focus.
- Future work: firm-level data, UK and other CBAM-like measures, general equilibrium effects.

## 11. Writing, References, Submission

- Order of writing: methods, data, results, literature, theory, introduction, abstract.
- Draft with Z.ai, then rewrite in your own voice. Many journals require AI-use disclosure; check each journal's policy.
- References: manage in Zotero, one style (APA or Harvard). Cross-check every entry for DOI and year.
- Pre-submission checklist:
  - Ask Z.ai to act as a **hostile referee** and list 10 objections. Fix them.
  - Professor reviews the draft.
  - Plagiarism and AI-detection check.
  - Post as a working paper (SSRN, RePEc) for visibility.
- Journal targets: *Energy Policy, Climate Policy, Environment and Development Economics, The World Economy, Journal of Policy Modeling, Energy Economics.* Read scope and recent issues before choosing.

## Suggested Timeline

- Weeks 1 to 2: gap, questions, hypotheses, library
- Weeks 3 to 4: literature review and theory
- Weeks 5 to 6: data collection and cleaning
- Weeks 7 to 9: estimation and robustness
- Weeks 10 to 11: results, discussion, policy
- Week 12: full draft, referee simulation, polish

## Starter Prompts

- *"Using the project context file, list the research gaps in the CBAM-India literature in four categories: theoretical, empirical, data, method."*
- *"Write the PPML gravity equation for covered vs uncovered HS6 products with fixed effects, and justify each term."*
- *"Act as a referee at Energy Policy. Attack identification, data and novelty. Be harsh."*
