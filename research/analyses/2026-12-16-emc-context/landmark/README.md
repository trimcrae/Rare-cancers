---
id: DOC-EMC-LANDMARK-20261216
title: Could the six-month count have required staying on treatment?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test the effect of allowing continued follow-up after treatment stops.
scope: The GEIS-52 EMC expansion, with a separate sarcoma report as a reporting example.
audience: [external reviewers, maintainers]
---

# What if the count required staying on treatment?

**If all 16 counted people were still under observation without progression at six months, a standard Kaplan–Meier estimate rounding to 77% allows just 16 or 17 people under observation then.** The count could therefore omit at most one person still followed without progression after stopping treatment, under the assumptions below. The abstract does not say it required ongoing treatment.

The [2025 EMC abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) reports 24 enrolled, 23 evaluable, 16/23 free of progression and 77% at six months. The [protocol, p. 66](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download#page=66) calls for continued scans after discontinuation unrelated to progression unless new anticancer therapy begins. Without further assessment, it censors at the last tumor assessment. The [earlier calculation](../../2026-12-13-emc-response/endpoint/boundary.md) assumed exactly 16 still observed. Here we allow more or fewer.

## The calculation

Assume that 23 started together on the analysis clock, no delayed entry, one unweighted Kaplan–Meier curve, nearest whole percent rounding, the same landmark and event definition, and no exits exactly at that landmark. Events mean progression or death. Censoring ends the information available about a patient without counting an event. Use events before censoring for ties. Count those still observed immediately after the landmark. These are possible sequences, **not reconstructed patient histories**.

| People still observed without an event | Events | Censored | Orders giving 77% | Example |
|---|---:|---:|---:|---|
| 16 | 5 | 2 | 13 | One censor, five events and one censor give 17/22 or 77.3%. |
| 17 | 5 | 1 | 2 | One censor then five events gives 17/22. One event then one censor and four events gives 77.4%. |
| 18–23 | — | — | 0 | No compatible order. |

Thus a larger group continuing off treatment cannot, on its own, account for the difference if those assumptions hold. With 23 starters even the 17-person case requires one censored observation. Neither scenario explains why any particular person left.

**Sensitivity to timing.** Even if only 14 of the 16 are still observed then, there must be five events under these assumptions. This also holds using 22 or 24 starters as separate sensitivity checks. Numbers of classified responses, people evaluated and people enrolled need not be the survival denominator.

- With *n* starters, *r* remaining and *d* events, the estimate lies between *r* / (*r* + *d*) and (*n* − *d*) / *n*. Censoring everyone who leaves without an event first or last gives the extremes. With at least 14 remaining and at most four events the minimum is 14/18 = 77.78%. With at least six events the maximum is 18/24 = 75%. Neither rounds to 77%. Five events and at least 18 remaining give at least 18/23 = 78.26%.
- The lower bound matters. With 23 starters, two censors, an event, four censors and three events leave 13 and give 65/84 = 77.38% with **four** events. A [week 24 assessment](../../2026-12-15-emc-criteria/registry/README.md) can precede six calendar months. A patient counted at that visit need not be in the later risk set. An earlier last scan, a different analysis set, time origin, estimator or rounding convention could also defeat the inference. No exact event count is established by the report alone.

## A separate trial explains why this question is worth asking

This example emerged after the [cabozantinib citation screen](../safetycite/README.md). It is **leiomyosarcoma**, a different cancer, treated with cabozantinib plus temozolomide. It is not the 54-person trial or an additional EMC observation.

- [Monga et al., 2026, Findings](https://pubmed.ncbi.nlm.nih.gov/41554272/) report 31/42 (74%) progression-free at 12 weeks while still receiving treatment. They explicitly describe a second estimate of 79.4% as higher due to censoring and allowing people off treatment. This demonstrates the value of specifying both definitions. We have the abstract, not the full analysis or a reconciliation of those figures.
- [Protocol v6, printed pp. 63 and 78](https://cdn.clinicaltrials.gov/large-docs/43/NCT04200443/Prot_SAP_000.pdf#page=85) includes a two-stage binary decision and Kaplan–Meier estimation. The rule about approval for excluding early discontinuations on p. 63 concerns objective response. It does not settle the survival analysis.
- [ASCO 2023 abstract 11505](https://api.crossref.org/works/10.1200/JCO.2023.41.16_suppl.11505) reports 45.9% of 37 evaluable patients for cohort 1. As a raw fraction this would be 17/37. Simply adding five successes to those 17 cannot reach 31. Earlier follow-up, reclassification or another estimator could matter. These reports identify the same study. Do not pool them or claim an error.
- The [trial record](https://clinicaltrials.gov/study/NCT04200443?tab=results) labels the primary numbers as **events** and gives 33/42 and 29/30 in a window described as after the first 12 weeks. They cannot safely be read as counts still progression-free at week 12. The second cohort allowed other soft tissue sarcomas with exclusions. Its registry results do not establish EMC enrollment or an EMC outcome.

**Question for any new GEIS-52 report.** Was ongoing treatment required for the 16 successes? What exact date, denominator, number of events, last-assessment censorings and number still followed off treatment underlie 77%? Even a count of events with a common clock could rule out this conditional interpretation. Keep this separate from the [draft about the 2013 chemotherapy benchmark](../../2026-12-13-emc-response/note/letter.md).

## Coverage and checks

This is an exploratory extension prompted by an example found during citation tracing on 16 December 2026. The calculation uses exact fractions for every event and censor order meeting the stated bounds. Run `python -B check.py` or add the folder containing the [original files listed here](sources.json). An additional AI challenge checked the extrema. No human review.

A trial ID search returned one PubMed record. A title search returned four OpenAlex records and a Crossref search gave 40 ranked leads. The protocol, registry and abstracts above were evaluated. No linked update surfaced in the Crossref query for Monga. Coverage is incomplete. The 2023 and 2026 reports need an analysis history to be compared further. The EMC source search and [blocked presentation routes](../oral/README.md) still leave the actual rule unknown.

A separate check on the [safety review](https://pubmed.ncbi.nlm.nih.gov/38551185/) found a placebo-controlled randomized trial design. Its [public supplement](https://ndownloader.figshare.com/files/45396019) gives the search strategy. It supplies no grade counts from the single-arm trial. Its main article and other inaccessible citing texts remain unverified. These checks do not add full texts to the citation screen.

## The historical US record is available after all

**The EMC rule was public while the expansion was recruiting.** The [archived US record posted 17 July 2023](https://datasets-server.huggingface.co/rows?dataset=chemNLP/clinical-trials-v2&config=default&split=train&offset=193909&length=1) and [US record updated 13 August 2024](https://clinicaltrials.gov/study/NCT03277924?tab=table) contain the same primary outcome description and time frame for the expansion. Compare the first primary outcome in the old file with the Stage 2 cohorts 1–6 outcome in the later one. Both use RECIST 1.1, six months from enrollment for EMC and progression or death. Neither explicitly requires remaining on treatment in that description. The later record also lists Stage 1.

- Both detailed descriptions require at least 13 of the first 20 and then at least 15 among 22 for EMC. This supports the [earlier check of the written protocol](../../2026-12-13-emc-response/endpoint/boundary.md). It cannot establish the rule actually applied. The [measurement comparison](../../2026-12-15-emc-criteria/registry/README.md) still stands. The archived secondary outcomes have no Choi entry. The current one is labeled Stage 1 phase 2. Both overall response definitions use response-evaluable participants.
- Both eligibility sections include recent metastatic diagnoses under an exception and allow previously untreated EMC as well as prior antiangiogenic treatment. Eligibility cannot identify anyone's actual treatment or pretreatment growth.
- Two partial archive searches returned no rows for the exact filename. Using [the parquet file list](https://datasets-server.huggingface.co/parquet?dataset=chemNLP/clinical-trials-v2), we checked file metadata and the filename column for candidate row groups. Shard 0011, row group 0, offset 890 followed 193,019 earlier rows, giving zero-based offset 193909. The linked row provides the XML directly. [The check](snapshot.py) verifies the filename, both trial IDs, source hash and field comparisons. If the dataset changes, verify the IDs before reusing any offset. This is a secondary archive of one version. It does not establish when the text first appeared.

## Recruitment and completion dates differ

| Source for GEIS-52 | Recruitment or accrual | Trial completion |
|---|---|---|
| US record, July 2023 | Recruiting, 270 anticipated overall | 30 June 2025 anticipated |
| US record, August 2024 | 197 actual overall | 30 June 2024 marked actual for both primary and study completion |
| [European CTIS event log](https://euclinicaltrials.eu/ctis-public-api/retrieve/2024-514776-40-00), Spain | Recruitment ended 30 June 2024 | Trial ended 30 June 2026 |
| Same log, Italy | Recruitment ended 7 February 2024 | Trial ended 30 September 2025 |
| [ASCO 2025, EMC expansion only](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) | 24 accrued from May 2020 to July 2024 | No trial completion date in the abstract |

The US completion field predates the last month stated for EMC accrual. It coincides with the end of recruitment in Spain, two years before that country's trial end. That coincidence does not prove a field mix-up. The UK is listed separately in CTIS without a matching country event series in the retrieved file. Scope, updates, national reporting and the meaning of accrual could differ. No registry results were present in these snapshots. Do not use any of those dates as an individual follow-up limit, the EMC analysis cutoff or a reason to discard the clinical observations. Seek a cohort-specific cutoff and treatment status at six months.
