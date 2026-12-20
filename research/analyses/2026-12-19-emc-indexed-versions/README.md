---
id: DOC-EMC-INDEXED-VERSIONS-20261219
title: What does the original EMC survival abstract establish?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Test the original survival figure and denominator choices and distinguish linked publications.
scope: Packet 76 checks 15 assigned reports using amendments 4 through 8.
audience: [maintainers, external reviewers]
---

# What does the original survival abstract establish?

The [2025 meeting abstract 88](https://web.archive.org/web/20250428012000/https://www.laboratoryinvestigation.org/article/S0023-6837(24)01989-5/fulltext) reports shorter disease-free and overall survival with additional genetic alterations in 18 patients. The original [disease-free survival plot](https://web.archive.org/web/20250428012000im_/https://www.laboratoryinvestigation.org/cms/10.1016/j.labinv.2024.102311/asset/47280b78-2cee-4688-bed9-54898c5242a0/main.assets/fx1.jpg) supports the direction and is compatible with the reported P value. The [later paper](https://pubmed.ncbi.nlm.nih.gov/40828003/) shares all five meeting authors, 20 specimens from 18 patients, the partner counts, the two survival P values and other details. Treat these as one likely cohort until a patient crosswalk shows otherwise.

| Question | Source comparison | Interpretation |
|---|---|---|
| Does the plot fit P = 0.022? | Results and Figure 1. The curve for those with a secondary mutation falls earlier. Starting with 12 and six patients, one visible censor per group and plausible orders for two steep drops, unweighted log-rank tests give about 0.02243 to 0.02255. | Some reconstructions round to the printed value. The abstract supplies no time unit, risk table, individual times, precise ties or adjusted effects. No original data were reconstructed. |
| What about overall survival and metastasis? | The reported overall survival P value is 0.014. No overall survival curve is shown. Fifteen of 18 would round to 83% with metastasis. | The reported lack of a detectable link with ever developing metastasis can coexist with different times to events. These data cannot establish an independent predictor or guide therapy selection. |
| Do the reported 3.4 and 1.2 subgroup means work? | Four patients with other partners cannot average 3.4 integer events rounded to one decimal. Among 20 specimens, a possible allocation is 17 alterations across five specimens and 18 across 15. If 14 specimens were positive, 35/14 also gives the stated 2.5. | This example demonstrates ambiguity. It does not identify the actual unit. Withhold the exact subgroup estimates as patient averages. The later means fit 11/4 and 19/14, with 30/18 overall. Simply dropping duplicate specimens from the example cannot increase 18 to 19. |

**Not major.** The counting ambiguity does not establish an incorrect clinical conclusion. The direction of the exploratory subgroup contrast agrees across versions. Neither version establishes a significant partner difference in alteration burden here. The survival comparison concerns presence versus absence of secondary changes. Neither the precise subgroup estimates nor a pooled effect is needed for that observation. The report qualifies for **Complete with limitations** as the standalone meeting publication. Reassess if a linked case table, analysis rules, event data or a correction emerges. The later article remains separate.

## Additional checks

* The [Japanese project](https://kaken.nii.ac.jp/grant/KAKENHI-PROJECT-15590323/) describes 22 cases. The listed 10, four and one detections total 15. Of five cases tested further, the [Japanese summary](https://cir.nii.ac.jp/crid/1040282256791329280) specifies one additional finding and another in a different case. Even assuming 15 distinct initial cases, two of 22 lack an explicit disposition. Do not call all 17 confirmed fusion pairs or add a linked nine-case report.
* A [2005 journal report](https://cir.nii.ac.jp/crid/1571135652287701888) and [2006 dissertation](https://ndlsearch.ndl.go.jp/books/R100000002-I000008525684) have matching titles and different publication records. Keep the versions linked and their results separate. The Noguchi dissertation, society entry and later article also lack a case-level crosswalk.
* The [PRAME supplement](https://pubmed.ncbi.nlm.nih.gov/37477762/) calls cytoplasmic staining nonspecific. Its image does not contradict the negative diagnostic scores. The indexed Chinese differential diagnosis report describes two EMC tumors alongside three skeletal comparators. The original Chinese issue and case-level statements remain open.

## Verification and next step

The [decisions](decisions.csv) and [coverage](coverage.csv) identify every version, boundary and reopening trigger. [Checks](evidence.csv), [blinded review](challenge.csv), [report challenges](reports.csv), [additional readings](rechecks.csv) and [judgments](judgments.csv) retain the uncertainty. One active priority text recovered by applying the successful journal hostname from [packet 75](../2026-12-19-emc-meeting-sources/README.md) to the prior Tier 1 gap. The enlarged image returned 404. The embedded image was legible. Stopped NDL on 429 and reused prior receipts. A blocked host alone closed no report.

[Requests](sources.json), [earlier routes](prior_routes.csv), [versions](versions.csv), [text receipt](texts.csv), [reused screens](screen_links.csv) and [run log](run.csv) support replay. No new screening, additions, exclusions, tier moves, reopenings or Major findings. One limited full audit and 13 access closures leave 25 unfinished. Usage unavailable. Run `python -B replay.py` here and add `/workspace/scratch` to verify cached public evidence. Next use a new native issue locator for ZDBL200404021 or a newly released source for one of the higher-priority reports. Preserve unresolved leads without retrying unchanged requests.
