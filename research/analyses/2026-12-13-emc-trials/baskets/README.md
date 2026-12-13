---
id: DOC-EMC-TRIAL-TWO-BASKETS
title: "What two single EMC participants tell us"
level: L3
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: "Determine whether response or time on treatment can be assigned to the EMC cases."
scope: "Two phase I trials, their ClinicalTrials.gov records and the available figures."
audience: [external reviewers, maintainers]
---

# What two single EMC participants tell us

**Follow-up.** [Recovered T-DXd files](../../2026-12-13-emc-validation/supplements/README.md) did not resolve the overall response.

Neither trial supplies evidence of an objective response in extraskeletal myxoid chondrosarcoma (EMC). **Only one supplies a labeled growth curve.** Each trial includes one author-labeled case. Neither establishes NR4A3 confirmation for that individual. Do not pool these observations across drugs or count registry and paper separately.

## Trastuzumab deruxtecan (T-DXd)

[Part 2d, NCT02564900](https://clinicaltrials.gov/study/NCT02564900?tab=results) · [paper, Tables 1 and 3](https://doi.org/10.1158/2159-8290.CD-19-1014) · [Figure 3C](https://pmc.ncbi.nlm.nih.gov/articles/PMC8292921/figure/F3/)

The first bar marked **Ex** shows about **10% growth even at the best measurement**. The corresponding light blue line ends roughly **29% above baseline around month 5**. Central testing shows HER2 IHC 1+ and negative ISH. This supports actual exposure and rules against a central complete or partial response on the plotted scans. The same figure was [previously read in this repo](../../../literature/emc-census-2026-09-12/her2-trial-retrieval.json). We independently recovered identical image bytes and measured the graph.

The endpoint of the drawn line establishes only plotted follow-up. Crossing the red 20% line alone does not adjudicate progression. [RECIST 1.1](https://doi.org/10.1016/j.ejca.2008.10.026) also requires an absolute increase of at least 5 mm for target-lesion progression. Individual measurements in mm, new lesions, other disease and formal best-response calls are unavailable here. Stable disease as best response remains possible even with later growth. No individual progression-free survival (PFS), treatment duration or investigator response is established. A single low-expression case does not settle benefit in another HER2 subgroup. [Matched local and central test linkage remains unresolved](../../../autonomy/fresh-discovery-2026-10-05-round9/endocrine/native_tdxd_public_clinical_linkage/REPORT.txt).

### Why denominators differ

- February 2019 publication analysis included 60 people, 59 dosed and 51 evaluable for the size plot. Eight lacked measurable disease at baseline and one lacked a subsequent assessment. Of 22 in “other cancers”, 21 received drug. There were 6/22 objective responses on central review and 9/22 per investigators. Both counted 18/22 with disease control. The narrative lists example responding diagnoses without claiming completeness.
- Registry flow FG014 also records one undosed among 22. The third outcome, best overall response (OG014), lists one “extraskeletal myxoide chondrosarcoma” and includes a 5.4 mg/kg HER2-low gastric/GEJ participant despite the 6.4 mg/kg group description. Its central counts yield 7/23 responses, differing from the paper's central counts by one complete response. This fits different pooling. It cannot identify who responded or guarantee unchanged assessments.

## KW-2450

[Trial NCT00921336](https://clinicaltrials.gov/study/NCT00921336) · [paper, Table 1 and clinical results](https://doi.org/10.1111/cas.12906)

All 13 received drug, including one EMC participant. Three had no on-study assessment. Of ten evaluable, zero had a complete or partial response, four had stable disease and six progressed. Thus **stable, progressive or unassessed** all fit the EMC case. The participant cannot be counted as a confirmed evaluable nonresponder. No individual dose, duration or PFS is linked. Median PFS of 66.5 days is pooled. The registry has no posted results and the supplement captions concern preclinical work.

## Recheck

Run `python3 audit.py > replay.csv && diff counts.csv replay.csv` here, or pass the directory containing the five files named by their keys in [sources.json](sources.json) as the first argument. The Python standard library script checks hashes, tables, text and registry groups. A changed version requires review. [Counts](counts.csv) describe overlapping groups. CR, PR, SD and PD mean complete response, partial response, stable disease and progressive disease.

Figure coordinates are manual, in original pixels with origin at top left. For the left plot zero and +20% are at y 1339 and 1293, bar top 1315. On the right they are 1384 and 1346, months 0 and 24 at x 990 and 1467, Ex endpoint near (1096,1328). Moving the readout ±3 pixels gives about ±1.6 percentage points or ±0.15 months at fixed axes. These are graphical approximations. T-DXd appendix and three supplement table links returned HTML in place of the files. Recheck if obtained for case-level response and timing.
