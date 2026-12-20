# Citation check — CBAM & India paper

Date: 2026-12-20 (second pass). Method: Crossref REST API, DOI resolution (`doi.org`, CSL-JSON), OpenAlex, EUR-Lex (CELEX pages fetched directly), ICRIER publications pages, World Bank blog/site search. Web search API remained unavailable (HTTP 402).

## Still unverified (do not edit silently)

1. **Böhringer et al. (2026), CESifo Working Paper number "12751"**: the paper itself is now **verified** (CESifo Working Papers, DOI 10.65864/txmg55siv6, authors Böhringer, Dube, Fischer, Rutherford, issued 2026-06-15; also World Bank Policy Research Working Paper 11500, DOI 10.1596/1813-9450-11500), but no source reachable from here confirms the specific number 12751. The reference in the paper was updated to cite the verified DOIs and drop the unconfirmed number.

## Triantafyllou (2026) — verified and added (was previously listed as unverified)

- **Source checked:** the job-market-paper PDF itself, fetched from `https://vaiostriantafyllou.github.io/docs/jmp_triantafyllou.pdf` (2026-12-20, PDF version 1.5).
- **Exact title from the PDF's first page:** *Taxing carbon across borders: Trade, pass-through, and green technology adoption*.
- **Author / affiliation / year:** Vaios Triantafyllou, Cornell University (vt224@cornell.edu); title page dated November 28, 2026, marked "Job Market Paper"; the paper notes it is "updated regularly".
- **Findings taken from the document:** firm-to-firm customs records (Panjiva) merged with administrative and capital-investment data for Indian firms exporting to the EU; a taxonomy of green/transitional/vintage technologies classifying ~60,000 investment projects; exposed firms (treatment = 2021 covered share of EU exports, per ten percentage points) discontinue some EU export lines and enter other markets — the EU decline begins in the quarter after the December 2022 political agreement, averaging about −0.11 in quantity and −0.16 in value for product specialists over the post period, and 10pp of covered share lowers the probability a line ships to the EU by 1.9 p.p. against a 9.0% baseline; diversion offsets only about one fifth of the EU-bound contraction; border export prices stay flat; exposed firms expand green capital projects (+18%) and substitute grid electricity for on-site fossil generation; a GE model implies CBAM cuts global emissions in covered industries by 1.9% at USD 11 per tonne avoided. The World Bank blog summary ("diversion explains only about one fifth of the contraction") is consistent with the PDF.
- **Status of the paper's "among the first" wording:** remains accurate — Triantafyllou's unit is the firm (firm-to-firm customs lines), not the product × destination margin; the gap statement now cites it explicitly.
- **Added to:** literature review §6.3 (tex/md), evidence fact §4, gap statement §6.6, reconciliation paragraph in the results/discussion section, and the reference list, as a working paper (job market paper).

## Results of this pass

| Reference | Status | Evidence | Action taken |
|---|---|---|---|
| Kumar & Sen (2025), *Climate Policy* 26(3), 368–383 | **Byline confirmed wrong** | Crossref record for DOI 10.1080/14693062.2025.2507220 (fetched 2026-12-20): authors are **Dhananjay Rai** (IIT Roorkee, first) and **Subir Sen** (IIT Roorkee); journal, volume 26, issue 3, pages 368–383, online 2025-05-20, print issue 2026-03-16 all match | Reference list and in-text citation changed to **Rai, D., & Sen, S. (2025)** in paper.tex and paper.md (authoritative Crossref/publisher record) |
| Böhringer, Dube, Fischer & Rutherford (2026) | **Verified** (number not) | CESifo record: DOI 10.65864/txmg55siv6, "Border Carbon Adjustments Revisited", CESifo Working Papers, 2026-06-15; Crossref: WB PRWP 11500 (DOI 10.1596/1813-9450-11500); OpenAlex shows both | Reference updated: "(CESifo Working Paper; also World Bank Policy Research Working Paper No. 11500)" + DOI; unconfirmed "No. 12751" removed |
| Goldar et al. (2026), ICRIER WP 433 | **Verified** | ICRIER Working Papers listing: WP 433, June 2026, "Carbon Border Adjustment Mechanism (CBAM): Impact on India's Steel Exports to the EU and Carbon Tax Incidence", authors Amrita Goldar, Bishwanath Goldar, Kumar Abhishek, Sunishtha Yadav, Poulomi Bhattacharya (URL: icrier.org/publications/carbon-border-adjustment-mechanism-cbam-impact-on-indias-steel-exports-to-the-eu-and-carbon-tax-incidence/) | Reference URL updated to the publication page; author list matches our citation |
| Regulation (EU) 2025/2083 | **Verified, date corrected** | EUR-Lex CELEX 32025R2083 (fetched 2026-12-20): adopted 8 October 2025, published OJ L, 2025/2083, **17.10.2025** | Paper said "9.10.2025"; corrected to 17.10.2025 and OJ reference formatted |
| Implementing Regulation (EU) 2025/2621 | **Verified** | EUR-Lex CELEX 32025R2621: "of 16 December 2025 laying down rules for the application of Regulation (EU) 2023/956…", OJ L, 2025/2621, 31.12.2025 | No change needed (paper cites it without OJ date) |
| Implementing Regulation (EU) 2026/1740 | **Verified** | EUR-Lex CELEX 32026R1740: "Implementing Regulation (EU) 2026/1740 of 20 July 2026 **correcting** Implementing Regulation (EU) 2025/2621 as regards Annexes I and IV thereto", OJ L, 2026/1740, 31.7.2026 | No change needed |

---

# First pass (2026-12-20 morning) — reference-by-reference status

Method: Crossref REST API and DOI resolution (`doi.org`, CSL-JSON) via automated fetch. Web search was unavailable during this check (search API returned HTTP 402), so non-DOI items (working papers, datasets, regulations) were checked against the publisher/official sites where reachable; the rest are marked unverified and listed for the human author. No reference text was edited on the basis of this check alone; discrepancies are flagged in the notes column.

| Reference | Status | DOI / URL check | Notes |
|---|---|---|---|
| Antimiani et al. (2013), *Energy Economics*, 36, 299–311 | Verified | DOI 10.1016/j.eneco.2012.08.042 resolves; title, journal, year, authors, pages match | — |
| Bellora & Fontagné (2023), *Energy Economics*, 123, 106673 | Verified | DOI 10.1016/j.eneco.2023.106673 resolves; matches | — |
| Böhringer, Dube, Fischer & Rutherford (2026), CESifo WP 12751 | **Unverified** | cesifo.org blocked to automated fetch; Crossref search rate-limited | Working-paper number and 2026 dating need manual confirmation by the author. |
| Branger & Quirion (2014), *Ecological Economics*, 99, 29–39 | Verified | DOI 10.1016/j.ecolecon.2013.12.010 resolves; matches | — |
| CEPII (2026), BACI V202601 [Data set] | Verified (dataset in use) | http://www.cepii.fr — dataset downloaded 2026-11-18 with md5 checksum recorded in `log/00_Log.md` | Generic URL; consider citing the exact BACI page. |
| Clausing, Colmer, Hsiao & Wolfram (2025), NBER WP 33723 | Verified | DOI 10.3386/w33723 resolves; title and authors match | — |
| Conte, Cotterlaz & Mayer (2022), CEPII Gravity WP 2022-05 | Verified (dataset in use) | Known CEPII working paper; database downloaded 2026-11-18 | Not re-verified online this pass (no DOI). |
| Dasgupta & Mukhopadhyay (2018), *IJISD*, 12(3), 287–297 | Verified | DOI 10.1504/ijisd.2018.091538 resolves; Crossref lists pages as "287" only | End page 297 not confirmed by Crossref; minor. |
| Dietzenbacher & Mukhopadhyay (2006), *ERE*, 36(4), 427–449 | Verified | DOI 10.1007/s10640-006-9036-9 resolves; matches | — |
| Dissou & Eyland (2011), *Energy Economics*, 33(3), 556–564 | Verified | DOI 10.1016/j.eneco.2011.01.003 resolves; matches | — |
| European Commission (2026), default values (Impl. Reg. 2025/2621 / 2026/1740) | Official source | taxation-customs.ec.europa.eu CBAM page; Excel downloaded 2026-11-18 (log) | Future-dated regulation numbers — confirm against the Official Journal before submission. |
| European Union (2023), Regulation (EU) 2023/956 | Verified (official) | EUR-Lex celex 32023R0956; official text parsed in pipeline | — |
| European Union (2025), Regulation (EU) 2025/2083 | **Unverified** | Not re-fetched this pass | Confirm OJ reference for the 2025 simplification regulation. |
| Fajgelbaum et al. (2020), *QJE*, 135(1), 1–55 | Verified | DOI 10.1093/qje/qjz036 resolves; matches (Crossref "issued" year 2019 = online-first; print 2020 is correct) | — |
| Fontagné & Schubert (2023), *Annual Review of Economics*, 15, 389–424 | Verified | DOI 10.1146/annurev-economics-082322-034040 resolves; matches | — |
| Gaulier & Zignago (2010), CEPII WP 2010-23 | Verified (known WP) | Standard CEPII BACI working paper | Not re-fetched this pass. |
| Goldar et al. (2026), ICRIER WP 433 | **Unverified** | icrier.org reachable, but WP 433 not confirmed on the publications page; the direct PDF link could not be fetched | ICRIER WPs in the 430s exist (e.g., 439); verify WP number, author list and URL. |
| Karuppiah (2026), Research Square preprint | Verified (preprint) | DOI 10.21203/rs.3.rs-11406718/v1 resolves; title matches; Crossref lists author as "karuppiah" | Preprint, not peer-reviewed — already disclosed in the text. |
| Keen & Kotsogiannis (2014), *JIE*, 94(1), 119–128 | Verified | DOI 10.1016/j.jinteco.2014.03.002 resolves; matches | — |
| Kumar & Sen (2025), *Climate Policy*, 26(3), 368–383 | **Discrepancy — verify** | DOI 10.1080/14693062.2025.2507220 resolves; journal/volume/issue/pages/year match | **Crossref lists the authors as Rai & Sen, not Kumar & Sen.** Author name in our reference list may be wrong; check the published byline. Do not silently change. |
| Kumari & Ganguly (2025), *Indian Economic Review*, 60(2), 259–269 | Verified | DOI 10.1007/s41775-**026**-00264-8 resolves; title, authors, volume/issue/pages/year (2025) match | DOI string contains "026" while the article year is 2025 — likely a publisher DOI quirk; harmless but worth noting. |
| Magacho, Espagne & Godin (2024), *Climate Policy*, 24(2), 243–259 | Verified | DOI 10.1080/14693062.2023.2200758 resolves; matches (Crossref issued 2023 = online-first; 2024 issue is correct) | — |
| Perdana & Vielle (2022), *Energy Policy*, 170, 113245 | Verified | DOI 10.1016/j.enpol.2022.113245 resolves; matches | — |
| Santos Silva & Tenreyro (2006), *REStat*, 88(4), 641–658 | Verified | DOI 10.1162/rest.88.4.641 resolves; matches | — |
| Vriz, Cojoianu, Fischer & Taschini (2026), *Nature Climate Change*, 16(6), 737–741 | Verified | DOI 10.1038/s41558-026-02607-y resolves; journal 16(6), 737–741, 2026, authors match | Confirmed independently of the earlier manual verification. |
| World Bank (2026), WDI [Data set] | Verified (dataset in use) | databank.worldbank.org; downloaded 2026-11-18 (log) | — |
| Zhong & Pei (2022), *Energy Policy*, 162, 112802 | Verified | DOI 10.1016/j.enpol.2022.112802 resolves; matches | — |

## Items for the human author (not to be edited silently)

1. **Kumar & Sen (2025)**: Crossref byline is **Rai & Sen**. Confirm the correct author surname(s) against the journal page.
2. **Böhringer et al. (2026), CESifo WP 12751**: could not verify existence, number or date.
3. **Goldar et al. (2026), ICRIER WP 433**: verify WP number, author list and URL (PDF fetch failed).
4. **Regulation (EU) 2025/2083** and **Impl. Reg. 2025/2621 / 2026/1740**: future-dated legal instruments — confirm OJ citations.
5. Conte et al. (2022) and Gaulier & Zignago (2010): no DOIs; re-check working-paper numbers manually.
