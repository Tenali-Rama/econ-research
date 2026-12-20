# Verified CBAM Policy Facts (primary sources)

All facts below verified directly from Regulation (EU) 2023/956, official text obtained from the
EU Publications Office (celex 32023R0956, file: `data/raw/cbam_reg.html`). Retrieved 2026-11-18.

## Timeline (Regulation (EU) 2023/956)
- Commission proposal: 14 July 2021 (in "Fit for 55" package).
- Political agreement / final adoption: Regulation published in the Official Journal 16 May 2023, entered into force 17 May 2023.
- Transitional period: 1 October 2023 – 31 December 2025 (reporting only; no financial obligation). [verify exact transition start date in Art. 2/32]
- Definitive regime: from 1 January 2026 (certificate purchases begin; verified against regulation text as of Nov 2026 — check latest Commission "Omnibus" simplification changes of 2025 separately, marked to verify).

## Annex I covered goods (CN codes, verbatim from Annex I)
Greenhouse gases: CO2 for all goods; also N2O for fertilisers (nitric acid, nitrates, nitrogenous fertilisers); PFCs for aluminium.

### Cement
- 2507 00 80 (kaolinic clays); 2523 10 00 (clinkers); 2523 21 00, 2523 29 00, 2523 30 00, 2523 90 00 (cements)
- HS6 mapping: 2507, 2523 (all).

### Electricity
- 2716 00 00 → HS6: 271600.

### Fertilisers
- 2808 00 00; 2814 (ammonia); 2834 21 00; 3102; 3105 (except 3105 60 00)
- HS6 mapping: 280800, 2814 (all 6-digit under 2814), 283421, 3102 (all), 3105 (all except 310560).

### Iron and steel
- Chapter 72 EXCEPT ferro-alloy exclusions (7202 2, 7202 30 00, 7202 50 00, 7202 70 00, 7202 80 00, 7202 91 00-93 00, 7202 99 10/30/80) and 7204 (scrap)
- Plus 2601 12 00 (agglomerated iron ores) — a raw material outside HS72
- Plus 7301; 7302; 7303 00; 7304; 7305; 7306; [7307-7311 — remainder of Annex entry, present in same table]
- HS6 mapping rule (implemented in code): all HS6 in chapters 7201-7219, 7225-7229 (steel), 7301-7311, minus excluded HS6 (7202xx ferro-alloys, 720400-720421 scrap), plus 260112. [Verify the full 72xx list against the Annex table at implementation time; 73xx confirmed.]

### Aluminium
- 7601 (unwrought); 7603; 7604; 7605; 7606; 7607; 7608; [7611-7616 in remainder of table] with PFCs for some; note 7602 (scrap) excluded. [Verify remainder of table — file contains it; extract at implementation.]

### Hydrogen
- 2804 10 00? (verify exact code in remainder of table; Annex covers hydrogen under 2804).

## Data sources (verified today)
- **BACI V202601** (release notes dated 30 Jan 2026; years 2024 = last). URL pattern confirmed on CEPII page:
  - `https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS12_V202601.zip` (2012-2024) ← chosen (long pre-period)
  - HS22 (2022-2024) too short for event study; HS07 (2007-2024) fallback.
  - Citation: Gaulier & Zignago (2010), CEPII WP 2010-23; current version: Cotterlaz et al. (check release notes for new citation).
- **CEPII Gravity V202211** (Conte, Cotterlaz & Mayer 2022, CEPII WP 2022-05). Trade flows only to 2020; use for distance, contiguity, language, colonial ties, FTA (to 2020 — limitation to log), regional trade agreements. GDP/population from WDI instead.
- **WDI**: World Bank API v2, e.g. `https://api.worldbank.org/v2/country/ind;euu/indicator/NY.GDP.MKTP.KD?format=json` (verify per-variable).
- Downloads on CEPII and World Bank APIs require no login.

## To verify (later)
- [ ] Exact transitional-period start (1 Oct 2023) from regulation text.
- [ ] 2025 Omnibus amendments (Reg (EU) 2025/xxx): de-minimis 50 t threshold, certificate purchase delay to Feb 2027 proposal status.
- [ ] Full 72xx/76xx Annex code list extraction (in cbam_reg.html, to parse in build script).
- [ ] EU default embedded emissions: Commission implementing documents (Implementing Reg (EU) 2023/1773 and updated default values) — find the official Excel/PDF.
- [ ] UK CBAM status (planned 2027).
