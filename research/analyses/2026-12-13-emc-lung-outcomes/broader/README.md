---
id: DOC-EMC-LUNG-BROADER
title: Do other EMC treatment reports identify changes in lung metastases?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Distinguish lung involvement from measured change in pulmonary lesions.
scope: The other 27 entries in the 34-entry treatment index, including observational reports.
audience: [external reviewers, maintainers]
---

# What do the other 27 entries tell us about lung metastases?

**A small retrospective study supports a limited inference about a patient with lung-only disease. A separate case shows why the distinction matters.** In that case, the lung nodules stayed stable over one interval while the pelvic tumor grew. Neither finding tells us whether people with lung metastases benefit more from treatment.

## What can be inferred without knowing whose bar is whose?

[Xie and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC7237692/) plotted the best change in measured tumors for all 33 people treated with apatinib. The three myxoid bars in Figure 1 show decreases of about 2%, 28% and 54%. The [archived appendix transcription](../../../literature/emc-census-2026-09-12/apatinib-2020-extraction.json) codes one myxoid case as lung-only and two as having both lung and musculoskeletal lesions. Across all diagnoses the site counts match Table 1 exactly, with 9 lung-only, 4 musculoskeletal-only and 20 mixed cases.

If the site codes are accurate and the three myxoid bars represent those same three EMC patients, **the lung-only patient had some decrease in measured tumor size under every possible assignment**. That decrease could be as small as 2%, which could reflect measurement variation. Only two of the six assignments give the lung-only case a decrease of at least 30%. The assignments are possibilities, not probabilities.

The paper reports one partial response among the three. Under the same assumptions, that responder had lung involvement. The responding lesions could still have been outside the lungs. The [conflicting response labels](../../2026-12-13-emc-validation/letters/README.md) prevent assigning the response to the lung-only case. Matching totals cannot validate individual site codes, and the original Word file could not be recovered for this check. A useful clarification would be the best target change and confirmed overall response for the single lung-only case.

## A lung observation after trial treatment

[Carroll and colleagues, case history and Image 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12660641/) reported no CT evidence of metastases when local disease progressed on atezolizumab in November 2017. During subsequent trabectedin treatment, small bilateral lung nodules suspicious for metastases appeared in May 2018. In August, the lungs were stable while pelvic disease progressed. The patient declined radiotherapy. By August 2019 the nodules had enlarged. Following pelvic surgery in October 2019 they decreased by January 2020 and disappeared on imaging by May. The account does not document biopsy confirmation of the nodules. This sequence cannot attribute the changes to any one intervention.

## What remains unknown

- The [pazopanib abstract](https://pubmed.ncbi.nlm.nih.gov/31331701/) and [supplement](../../2026-12-12-emc-lung/trial/geis-review.md) do not link the four responses to lung measurements or identify which tissue supplied each RNA profile.
- [IMMUNOSARC II](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) reports 22 metastatic cases among 24 participants. The two responses could both have occurred in the other two. The abstract gives no organ breakdown. Neither [pazopanib](https://clinicaltrials.gov/study/NCT02066285) nor [IMMUNOSARC II](https://clinicaltrials.gov/study/NCT03277924) had posted registry results at this check.
- The [eribulin reports](../../2026-12-13-emc-validation/eribulin/README.md) count thoracic targets across diagnoses. The chest includes organs besides the lungs. Neither the 696 days of stability with [idasanutlin](https://pmc.ncbi.nlm.nih.gov/articles/PMC8541972/) nor the reported 15 months with [trabectedin plus docetaxel](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/) identifies the site.
- [Cemiplimab](https://pmc.ncbi.nlm.nih.gov/articles/PMC5759826/) merits a figure check. The article reports an 18% decrease classified as stable disease before fatal encephalitis. The main text gives no location. The [earlier review](../../../literature/emc-census-2026-09-12/REPORT.md) recorded reading supplementary Figure 1 without retaining a site assignment. The [supplement](https://oup.silverchair-cdn.com/oup/backfile/Content_public/Journal/oncolo/23/1/10.1634_theoncologist.2017-0344/4/oncolo_23_1_118_s1.pdf) could not be retrieved again.

## Audit scope

[Evidence and locators](evidence.csv) · [Source receipts](sources.json) · [Offline checks](check.py)

This targeted screen covers 27 of the [34 indexed entries](../../2026-12-13-emc-validation/outcomes.csv) after setting aside JP, CAB, IM1, SOR, LI, GOU and POL. Entries can include more than one paper, and some record eligibility or exclusion only. We checked available article text and captions for lung, pulmonary, chest, thoracic, pleural or respiratory terms and inspected relevant contexts alongside the prior response assessments. For PAZ, IM2 and DT we used the sources specified in the table. We did not re-read every image and supplement. An unresolved entry means the checked sources did not support the link.

Run `python3 check.py` here to check coverage, site totals and all six assignments against the saved transcription and [measurements](../../2026-12-13-emc-validation/letters/measurements.csv). This verifies the arithmetic. It cannot verify the original site coding.
