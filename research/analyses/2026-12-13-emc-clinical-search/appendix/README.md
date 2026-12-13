---
id: DOC-EMC-APATINIB-ARCHIVES
title: The appendix is authentic. Which lung tumors responded remains unresolved.
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check the apatinib transcription against two archived copies and test the link between disease sites and ongoing responses.
scope: All 33 rows in Appendix Table 1 of Xie and colleagues and the corresponding aggregate results.
audience: [external reviewers, maintainers]
---

# What can two ongoing responses tell us?

**The appendix really does list two partial responses among three myxoid cases.** Copies from [June 2020](https://web.archive.org/web/20200627202040id_/https://www.dovepress.com/get_supplementary_file.php?f=253201.docx) and [June 2022](https://web.archive.org/web/20220616050509id_/https://www.dovepress.com/get_supplementary_file.php?f=253201.docx) match the [September receipt](../../../literature/emc-census-2026-09-12/apatinib-appendix-retrieval.json) byte for byte. All 442 cells agree with the [transcription](../../../literature/emc-census-2026-09-12/apatinib-2020-extraction.json) after removing spaces. This resolves the source retrieval gap in the [earlier analysis](../../2026-12-13-emc-lung-outcomes/broader/README.md). All copies represent one table.

| Published row | Sites at treatment | Best response in appendix | Progression pattern in appendix |
|---|---|---|---|
| 6 | Lung alone | Partial response | Deterioration in general condition |
| 14 | Lung and musculoskeletal | Partial response | No progression |
| 33 | Lung and musculoskeletal | Stable disease | Deterioration in general condition |

The [paper, Treatment Activity and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7237692/) reports two ongoing responses among six. The narrative gives three conventional responders and one each with mesenchymal, dedifferentiated and myxoid disease. The appendix has an extra conventional and an extra myxoid response. Figure 1 provides no key linking patients to bars. Table 2 also lists four conventional responses. The molecular diagnosis of each myxoid case is unavailable.

## Test the assumptions

Assume first that the six confirmed responses were drawn from the eight appendix response labels and use the narrative counts. There are eight compatible sets of six people. Either row 6 or row 14 can be the myxoid responder.

If both ongoing responders had to carry code 0 for no progression, they could only be rows 14 and 18. Three sets remain, all including row 14. But one other appendix responder, row 21, has deterioration recorded on the cutoff date. As a sensitivity test, allow that row to be eligible for ongoing status too. Seven sets remain, and either myxoid row is possible again.

These counts illustrate how easily the conclusion changes. They are not probabilities. Neither the subset assumption nor a mapping from deterioration to response status is established. We cannot attribute a confirmed response to either patient or quantify lung shrinkage.

## Other checks

On p. 3518 the paper pairs 12-month overall survival of 75.8% with a 95% interval of 87–100% and 24-month survival of 61.9% with 77–100%. Each point estimate falls below its stated lower limit. These are pooled figures across diagnoses. Do not infer replacement intervals.

The [registration](https://clinicaltrials.gov/study/NCT04260113) has no posted results. Crossref and Europe PMC showed no linked correction in the checked records. A [related conference abstract](https://doi.org/10.1016/j.annonc.2020.08.1872) remains unresolved. The title and overlapping authors suggest possible duplication. The metadata do not show which patients were included.

[Source receipts](sources.json) · [Verification script](check.py). Run `python check.py` here for an offline calculation. To verify the original sources, run `python check.py --xml ARTICLE.xml FIRST.docx SECOND.docx` with the archived files and the article XML identified by the receipts. These checks cannot adjudicate the clinical outcomes.
