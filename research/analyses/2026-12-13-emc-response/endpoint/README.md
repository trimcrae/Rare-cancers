---
id: DOC-EMC-GEIS52-SOURCES
title: "Which six-month outcome did GEIS-52 count in EMC?"
kind: memo
status: live
scope: GEIS-52 public documents and the chemotherapy series cited for EMC.
audience: [external reviewers, maintainers]
date: 2026-12-13
last_verified: 2026-12-13
purpose: "Document the EMC-specific design, the historical comparator and the public limits of the trial report."
---

# Which six-month outcome did GEIS-52 count in EMC?

**The historical paper and the trial each give two different numbers about disease control at six months.** A simple count needs a rule for people whose follow-up ends early. A Kaplan–Meier estimate uses the follow-up available until that point. These approaches can yield different percentages even in the same cohort.

## What the records establish

| Evidence | Observation | Interpretation |
|---|---|---|
| [Drilon et al., 2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/), methods, Table 4 and Figure 3 | 21 patients contributed 32 evaluable chemotherapy courses. In 8 of 32 courses (25%), the best observed response was stable disease lasting ≥6 months. Progression times were available for 29 courses. The paper reports 40% six-month progression-free survival (PFS) by Kaplan–Meier, with censoring for toxicity. | The two statistics answer different questions. Courses in one person are also correlated. |
| GEIS-52 full protocol, version 8 p.64 and version 12 PDF p.106 | The EMC design paragraph describes Drilon as reporting 5.2 months median PFS and a 25% six-month PFS rate. It also cites the 2014 sunitinib series and 2017 pazopanib abstract. It selects 50% as unpromising and 80% as promising. | The 25% matches Drilon’s observed stable-disease fraction. Drilon explicitly labels 40% the Kaplan–Meier PFS rate. The protocol gives clinical context but no numerical derivation of 50%. No attribution of that threshold to the 2013 anthracycline series was found here. |
| [Hindi et al., ASCO 2025 abstract 11513](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) | 24 accrued, 23 evaluable. The abstract reports 77% six-month PFS and 16/23 free of progression at six months. Median PFS was 13.2 months (95% CI 5.7–20.7). Best response counts sum to 22 (2 partial, 18 stable, 2 progressive). | 16/23 equals 69.6%. The protocol provides for both percentages and Kaplan–Meier estimation. The abstract does not label the estimator behind 77% or explain how these analysis sets relate. A difference alone establishes no reporting error. |

## The EMC decision rule

See the [exact calculation and internal controls](boundary.md) for the consequences of reading the interim threshold literally.

The full protocol places EMC in Stage 2, Cohort 2. That cohort has its own two-stage Simon minimax design. Both English full protocols say “at least 13 cases over the 20 first patients” at the interim review and “at least 15 patients” after two more, for 22 total. The Spanish synopsis independently uses “al menos 13” and “al menos 15”. The stated type I error is 5% and power 90%. The abstract gives the final cutoff and omits the interim rule.

Treat these as **written thresholds**. The language leaves open whether statistical software used a different convention for the boundary. The generic Stage 2 paragraph mentions a Lawless survival design. The version 8 generic paragraph also mentions 80% power. Other sections use a Brookmeyer–Crowley-like design. Use the explicit EMC paragraph for the EMC question.

Generic Stage 2 instructions allow 5–7% extra recruitment for potentially unevaluable participants. The protocol distinguishes the efficacy population (eligible patients receiving induction and at least one nivolumab dose) from the radiologically evaluable population (eligible patients with at least one imaging assessment). For discontinuation without progression and no further assessment, it prescribes censoring at the last tumor assessment. It also provides for follow-up after discontinuation unless new anticancer treatment begins.

The public documents reviewed do not establish the actual first-20 count, the selection of the planned 22, how extra evaluable participants or early censoring entered the binary decision, or whether a later analysis plan resolved these issues. **A one-sided binomial test of 16/23 against 50% is a hypothetical fixed-sample sensitivity calculation.** Avoid interpreting it as the trial’s statistical test. These limitations do not establish a protocol deviation or reverse the reported activity signal.

## Primary document locators

[EU CTIS 2024-514776-40-00](https://euclinicaltrials.eu/ctis-public/view/2024-514776-40-00) is the transitioned record for [EudraCT 2016-004040-10](https://www.clinicaltrialsregister.eu/ctr-search/trial/2016-004040-10/IT). The [public record API](https://euclinicaltrials.eu/ctis-public-api/retrieve/2024-514776-40-00) lists five relevant documents. File keys below match the retrieval manifest. Page numbers count PDF pages from one.

| Key | Where to check |
|---|---|
| `contract_8.pdf` | English full protocol filed for Italy, 3 July 2020. pp.63–66 for design, analysis sets and censoring, p.88 refs 37–39. |
| `summary_8.pdf` | Italian synopsis, 3 July 2020, p.12. Generic Stage 2 design and both analysis methods only. |
| `contract_11.pdf` | English synopsis, 1 July 2021. PDF p.19 (printed p.36) repeats the EMC rule. |
| `contract_12.pdf` | English scanned protocol, cover 9 December 2025. PDF pp.105–108, sections 11.3.2.1–11.5.3, and p.138 refs 71–73. The relevant pages retain version 11 footers, printed pp.103–106 and 136. The EMC page was checked visually. This file postdates the abstract. |
| `summary_12.pdf` | Spanish synopsis, 9 December 2025, p.14, Cohort 2 (CME). |

## Coverage and reproduction

As of 13 December 2026, [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT03277924) defines six-month PFS from enrollment by progression or death, with no posted results in the API snapshot. CTIS returns an empty results object. No statistical analysis plan was identifiable among the public CTIS document titles. The publisher landing pages denied automated access. The [Crossref record](https://api.crossref.org/works/10.1200/JCO.2025.43.16_suppl.11513) supplied the abstract text.

Targeted searches of PubMed, Europe PMC, OpenAlex and Crossref found no later EMC-specific outcome report. The [2026 master-trial paper](https://doi.org/10.34133/cancomm.0015) reports clear cell sarcoma. Its supplement mentions EMC eligibility. Conference posters or unindexed updates could remain unavailable.

[Source manifest](sources.tsv) records search queries, CTIS POST body, request URLs, access status and SHA-256 digests. Run `python3 fetch_sources.py /tmp/geis52-sources` from this directory. Add `--all` for searches and secondary sources, or `--offline` to check local files. For CTIS documents the script follows a fresh temporary download link and hashes the PDF. Live search, registry and HTML responses can change. A different digest calls for review. Use `pdftotext -layout` for the text PDFs and inspect the version 12 scan directly.
