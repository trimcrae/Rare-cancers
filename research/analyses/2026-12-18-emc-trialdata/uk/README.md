---
id: DOC-EMC-TRIALDATA-UK-20261218
title: Which pediatric maintenance rule appears in the ImmunoSarc records?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Separate a safety-relevant protocol comparison from actual adult EMC observations.
scope: Full AI audit of the public UK summary and partial audit of the separate CTIS record. Human verification pending.
audience: [external reviewers, maintainers]
---

# Which pediatric maintenance rule appears in the ImmunoSarc records?

**The figure and the text disagree at exactly 40 kg.** This concerns the study plan for six sarcoma cohorts including EMC. The [adult EMC abstract](https://doi.org/10.1200/jco.2025.43.16_suppl.11513) describes 24 participants aged 42–83. No child, dosing error or resulting injury is identified. These document comparisons must not be used for dosing.

## Check the symbols on the original pages

Open [CTIS 2024-514776-40-00](https://euclinicaltrials.eu/search-for-clinical-trials/?lang=en&EUCT=2024-514776-40-00) or its [public record](https://euclinicaltrials.eu/ctis-public-api/retrieve/2024-514776-40-00). Match D1 document titles, versions and UUIDs in [receipts](sources.json). The download endpoints return a temporary link to each public file. Use the printed pages.

| Source | What the reader sees | Interpretation and limits |
|---|---|---|
| GEIS-52 v12, 9 Dec 2025, p55 Fig 2, maintenance arrow | Pediatric nivolumab 3 mg/kg, switching to 240 mg if weight **>40 kg** | At 40 kg the figure implies 3 × 40 = 120 mg. This hypothetical calculation only tests the figure. |
| Same version, p54 §5.1.2.1 and p27 | Fixed 240 mg at **≥40 kg**, 3 mg/kg below 40 kg | At equality the text implies twice the figure amount. Page 40, the v11 synopsis p27 and [US brief summary](https://clinicaltrials.gov/study/NCT03277924) support the text. Both readings agree on either side of the boundary. |
| Same version, p40 §2.2, pp26,54 and Fig 2, induction arrow | Sunitinib branch includes body surface area **≤1.7** | The alternate branch starts above 1.7. Visual inspection reversed an apparent equality gap from text recognition. Different drug and treatment phase. |
| Spanish L1 SIS and ICF Study C1–6 Minor, v4, 1 Jul 2021, pp1–2, Tratamiento | Ages 12–17, fixed 240 mg every two weeks from day 15, continuing sunitinib | No below-40 exception and no explicit reset of higher induction sunitinib. The D1 v11 synopsis of the same date gives both rules on pp26–27 (PDF 9–10). Date alone cannot establish use together at a particular site. |
| [UK summary](https://www.hra.nhs.uk/planning-and-improving-research/application-summaries/research-summaries/immunosarc-2-protocol-version-7/), final paragraph | Fixed pediatric maintenance without the weight distinction | Matches v8 of 3 Jul 2020, pp19,35. The page mentions v11, its URL names v7 and the ethics opinion predates v11. Treat as version dependent. Shared wording does not establish copying or an error in delivery. |

The figure comparison is one mixed-population conflict. The two fixed-dose summaries present a related version question. Neither is counted as an independent EMC outcome error. Have a human check the original symbols, applicable national amendments and age-specific materials before considering any communication. No dated public correction was identified in the reviewed record. Check again with the remaining CTIS documents at the next audit.

## Which version added chemotherapy cohorts?

The UK page attributes the two additional cohorts to v11. The v12 amendment history on pp5–6 places their objectives, eligibility criteria, treatment, assessments, endpoints and sample sizes in **v10, 15 January 2021**. Version 11 adds phase I designs and an adjuvant schedule. The public page correctly identifies eight cohorts and says the last two would not recruit in the UK. Its wording could describe a local update. No UK-specific amendment sequence was available.

The same history records updated pediatric dosing information, maintenance and Figure 2 in **v9, 2 October 2020**, before the UK ethics opinion. The table does not reproduce the rule. Obtain v9 before assigning a change date to the 40 kg threshold.

## What the UK summary establishes

The [Spanish registration](https://www.clinicaltrialsregister.eu/ctr-search/trial/2016-004040-10/ES) helps separate registration in 2016 from accrual beginning in 2017. The UK ethics opinion cannot date a subsequent update. The [pilot](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) describes dose-limiting toxicity at the starting level and a subsequent reduction. Its six-month progression-free estimates of 48% centrally and 51% locally plausibly explain the approximate 50% in the summary. Neither estimate isolates the four EMC participants. The [earlier pazopanib findings](https://pubmed.ncbi.nlm.nih.gov/31331701/) limit the broad statement on available therapies. A response cannot establish cure.

The full audit covers the HRA page itself. The European registry is a separate reporting source for the same trial, previously used for comparison in [pin26-18](../../2026-12-18-emc-precision/geis/checks.csv). Retain the [earlier cautions](../../2026-12-18-emc-durations/schedule/checks.csv) on age, cutoff, analysis sets and time-to-event estimates. Check the remaining documents and translations, dates by site, registry outcomes and public amendment history before closing CTIS. [Checks](checks.csv) and [coverage](coverage.csv) document the boundary. Run `python -B check.py` offline. Add a folder of receipt-keyed originals for byte, text and registry checks. A successful replay cannot verify the operators visually.
