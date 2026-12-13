---
id: DOC-EMC-ALTER-NRG-RECHECK
title: Checking the missing ALTER-S007 and NRG-DT001 evidence
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Determine whether either study supplies an additional EMC response category.
scope: Two supplemental leads outside the fixed comparison. Article, source workbook, trial registry and meeting checks.
audience: [external reviewers, maintainers]
---

# Two pending trial reports

**Neither study adds a specific best response for extraskeletal myxoid chondrosarcoma (EMC).** The full ALTER-S007 report and its underlying data resolve the efficacy question. The preliminary NRG-DT001 meeting results still need verification.

## ALTER-S007 excluded EMC from its efficacy analysis

[Li et al., December 11, 2026](https://www.nature.com/articles/s41467-026-80159-7) studied penpulimab with anlotinib and epirubicin. The [article, page 9](https://www.nature.com/articles/s41467-026-80159-7_reference.pdf#page=9) explicitly lists EMC among excluded diagnoses. This resolves the [earlier access gap](../../2026-12-13-emc-trials/unclear/README.md).

- **Evaluated.** Table 1 and the [source workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-80159-7/MediaObjects/41467_2026_80159_MOESM4_ESM.xlsx) agree. The first sheet lists 50 distinct analysis records across nine histologies. The abbreviation MS means myofibroblastic sarcoma. MFS means myxofibrosarcoma. Neither identifies EMC. The second sheet has 47 distinct participants with serial measurements, all matching the first sheet on diagnosis and response. The three missing participants are marked unevaluable. The 13 confirmed responses among 50 cannot be assigned to EMC.
- **Important limit.** Figure 1 shows 51 treated. One person in phase I was removed from the efficacy analysis because of ineligible histology. We could not verify that diagnosis from the [supplement](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-80159-7/MediaObjects/41467_2026_80159_MOESM1_ESM.docx), reporting summary, peer review, or posted workbook. No claim of zero EMC among everyone treated is warranted.
- **Earlier evidence.** The [registration](https://trialsearch.who.int/Trial2.aspx?TrialID=ChiCTR2100048014) and [2023 abstract](https://doi.org/10.1200/jco.2023.41.16_suppl.11569) refer to the same trial. The interim abstract groups three participants as other histologies. It cannot identify the excluded participant. The 2022 phase I meeting text remained unavailable. Do not add interim patients to the final cohort.

A separate arithmetic check concerns the whole trial. The Results on page 2 give 79.1% for 35 of 46 discontinuations. Figure 1 also shows 35 and 46, which yield 76.1%. This discrepancy has no bearing on the EMC exclusion.

## NRG-DT001 still supplies only a mixed-group constraint

**Verified evaluation reused and extended.** We rechecked the [posted results](https://clinicaltrials.gov/study/NCT03217266?tab=results) against the [earlier interpretation](../../2026-12-13-emc-trials/registry/README.md). Central review lists one EMC among three eligible treated participants in Group I, cohort A, level 1. All three surgical specimens in the corresponding group had less than 50% necrosis. Two were below 25% and one was in the 25–49% range. No complete pathologic responses occurred. These constraints apply to the EMC case only if group membership stayed the same across tables.

The same three-person outcome group records one local failure, one disease-or-death event and zero deaths through the observed follow-up. Neither event can be assigned to EMC. Local failure also includes amputation for treatment complications. Counts alone cannot establish that the two events belonged to the same person. Follow-up ended at last observation or the study limit. Zero recorded deaths cannot establish a fixed-time survival probability. The tumor-volume outcome remained unposted.

**Unavailable evidence.** The [2025 conference abstract](https://doi.org/10.1016/j.esmorc.2025.100102) resolves to an [OpenAlex record](https://openalex.org/W4417530841) with background and objectives only. Article-specific full-text index searches matched navtemadlin, necrosis and response, but failed to match myxoid, chondrosarcoma, extraskeletal or NR4A3. Index matches cannot establish what the original report or images contain. Journal access failed and OpenAlex file downloads required authorization. The [cooperative group](https://www.nrgoncology.org/Clinical-Trials/Protocol/nrg-dt001), public meeting guides and bibliographic searches did not yield a verified replacement. Recent statistical reports required member access. An original results page, poster or disaggregated supplement could change this assessment.

## Verification

[Source receipts and search terms](sources.json) include publisher, registry, meeting, PubMed, Crossref and OpenAlex checks. PubMed omitted unrecognized phrases from the combined searches. Trial identifiers were also checked outside PubMed. The three PubMed results in the broader follow-up did not report these trial outcomes. The search was limited to these two leads. There is no increase to the fixed search yield.

Run `python3 check.py` for arithmetic or `python3 check.py DIRECTORY` with original downloads named after receipt keys, PyMuPDF and openpyxl. This verifies source hashes for the checked inputs, the exclusion text, workbook linkage, registry groups and selected full-text index results. Repeated live searches can change. Publication text and participant-level workbooks are not included.
