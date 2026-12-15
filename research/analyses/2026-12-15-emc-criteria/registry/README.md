---
id: DOC-EMC-GEIS-52-SCAN-CRITERIA
title: How a scan could count as a Choi response and what the six-month visit means
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Resolve the measurement rules and test the effect of the scheduled scan date.
scope: Initial GEIS-52 soft tissue cohort and the subsequent EMC expansion.
audience: [external reviewers, maintainers]
---

# Two ways to read a scan and two ways to count six months

**A partial response under the Choi rules could reflect a change in how dense the tumors look on a CT scan, even without much shrinkage.** The trial also scheduled a scan at 24 weeks, nearly two weeks before six calendar months. These distinctions matter for interpreting the reported numbers. All four original EMC cases in the progression-free survival chart pass either time point.

## What a partial response required

[GEIS-52 version 8, Table 4, p. 50](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download) and [version 12 file, Table 15, PDF p. 90](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/5d6465dd-b2e6-4a5e-a375-19a0763a4f68/download) agree on the comparison.

| Question | Protocol reading |
|---|---|
| How much change? | Choi allows a decrease of at least 10% in the sum of longest diameters **or** at least 15% in CT density. The RECIST column uses a 30% decrease in the sum of target diameters. |
| What else matters? | Choi requires no new lesions and no progression in nonmeasurable disease. It also lists new or enlarging internal nodules and an increasing tissue component within a low-density lesion as signs of progression. |
| How is density measured? | Version 8 describes averaging the CT attenuation in Hounsfield units across the outlined tumor on all included slices. The amendment history on p. 4 says imaging specifications were removed in favor of local practice, yet p. 50 still describes this procedure. Actual implementation is unresolved. |
| Which tumors? | The protocol calls for chest and abdominal imaging by CT or MRI, with baseline target and nontarget lesions identified. It does not specify that a person had a lung target, which lesions were used or which changed. |

A 30% decrease meets the 10% size threshold **if** the same lesions, baseline and time point are used. To infer a Choi partial response, the case must also have been assessed by that method with no competing evidence of progression. The [original study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) had 46 people evaluable by RECIST and 40 by Choi in phase II, with 25 Choi partial responses across diagnoses. The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561supp001.pdf) yielded no Choi text match. The records checked here do not establish that the EMC RECIST responder was among the two Choi responders in the [earlier review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/). Do not add response counts across methods.

## Which group was meant to have a Choi assessment?

The initial phase II report explicitly names both methods as secondary outcomes. The expansion has a less consistent paper trail.

- In version 8 (3 July 2020), p. 14 lists a Choi objective under Stage 2. A second Stage 2 description follows on pp. 14–15. The [Italian synopsis, pp. 4–5](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/79839693-1ce1-4dc4-a1d6-794ab2fc36a8/download) lists Choi under secondary endpoints for both stages. However, the full protocol sections 3 and 11.2, pp. 28–29 and 61–62, list it for Stage 1 phase II only. Version 8 postdates the initial phase II cutoff of 27 February 2020.
- The [US record](https://clinicaltrials.gov/study/NCT03277924?tab=table), [Italian register, E.5.2](https://www.clinicaltrialsregister.eu/ctr-search/trial/2016-004040-10/IT) and version 12 file, PDF pp. 102–103, also list Choi for Stage 1 phase II only in their endpoint lists. The version 12 file is dated December 2025, after the expansion abstract. PDF pp. 90 and 103 retain version 11 footers. A Choi reference in the [Spanish synopsis, p. 14](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/b6420143-b15d-4e30-9970-f3d38a0d3f91/download) concerns the solitary fibrous tumor design.
- Record the expansion's primary six-month outcome under RECIST. The presence of a Choi table in a shared protocol does not establish that the expansion measured it in EMC or omitted a required result. These documents all refer to the same study.

## When is six months?

The [Spanish register, E.5.1](https://www.clinicaltrialsregister.eu/ctr-search/trial/2016-004040-10/ES) starts at the first dose. It does not give a separate expansion rule. The Italian and US entries use enrollment, as does the published initial study for Kaplan–Meier estimates. Both national records give three-month intervals for evaluating response under E.5.2.1, while the initial report describes scans every eight weeks. Scan timing and endpoint evaluation timing can differ.

The trial calendar explicitly requires imaging at **six months (24 weeks) from enrollment**. See version 8 pp. 24 and 45 note 10, [version 11 synopsis, PDF p. 22 note 11](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/af39e2b1-541d-43b6-89c1-055ea3532980/download) and version 12 PDF pp. 79–80 note 11 for Stage 1 and Stage 2 cohorts 1–6. Twenty-four weeks is 168 days. Six calendar months spans 181–184 days for the possible enrollment dates in these two [accrual periods](../../2026-12-14-emc-lung-growth/membership/README.md), clamping dates to month end. A participant could pass that scan and progress before the calendar anniversary.

| Illustrative cutoff on the initial 49-person chart | Shift bar ends 3 pixels earlier | Bar ends as read | Shift 3 pixels later |
|---|---:|---:|---:|
| 24 weeks (about 5.52 months) | 48.3% | 50.5% | 50.5% |
| 6 months | 46.1% | 48.3% | 48.3% |

These are illustrative **mixed-cohort** Kaplan–Meier reconstructions. We reused [Figure 3 extraction](../../2026-12-14-emc-lung-growth/mixed/README.md) with all [49 bars](plot.csv), a 365.25-day year, arrows as censoring and a uniform pixel shift. The two nearby bar ends are from clear cell and synovial sarcoma. All four EMC bars exceed 11 months. Either cutoff is compatible with the published 48% at this precision. There is no evidence the authors used the wrong date. The chart cannot explain the [later EMC cohort's 77% and 16/23](../../2026-12-13-emc-response/endpoint/README.md).

Allowing each end to move independently by up to three whole pixels gives 48.2–50.5% at 24 weeks and 46.0–48.4% at six months. For the lower extreme, include each possible event by the cutoff and place it as late as allowed, with censorings as early as possible. Early censoring leaves fewer people at risk for each event. For the upper extreme, omit events that could fall after the cutoff, place the others early and censor late. Events precede censorings at ties. These ranges only test plot reading with fixed axes. They give no statistical precision for the participants.

The initial paper’s supplement, p. 5, compares gene expression above and below 6.0 months of progression-free survival. It leaves ties unspecified. That separate comparison does not define the survival time unit or the expansion decision rule.

**Next evidence needed.** Look for the actual analysis convention for both the binary decision and Kaplan–Meier estimate, including how events between the scheduled scan and calendar anniversary were counted. An onset date, assessment dates and a linked response table by method would settle more than a shared registry identifier.

[Question](plan.txt) · [Source receipts](sources.json). Previously archived trial documents and article files were checked again. On 15 December 2026 the Spanish EU entry was accessible. The older EU results route led to a search form, CTIS had an empty results object and the US snapshot lacked posted results. Historical US and WHO requests encountered access blocks or shells. Spanish REEC returned a landing page or missing route. No version-by-site history was established. Run `python -B check.py` for timing and survival calculations, adding the raw directory to verify hashes, article and registry passages, version 8 text, synopsis excerpts and plot coordinates. Requires pdftotext, lxml, PyMuPDF and NumPy for source mode. The scanned version 12 pages were located by OCR and read visually by AI. Independent human verification remains pending.
