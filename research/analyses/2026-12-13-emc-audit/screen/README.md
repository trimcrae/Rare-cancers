---
id: DOC-EMC-MIXED-TRIAL-SCREEN
title: What mixed cancer trials reveal about EMC treatment response
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test coverage of the historical trial summary and identify recoverable public observations.
scope: Two bibliographic searches and two registry queries with targeted full-text and figure checks.
audience: [external reviewers, maintainers]
---

# Additional results hidden in mixed trials

**The three studies behind the historical 47 observations leave out directly reported EMC outcomes.** A trial with dozens of sarcoma patients can contribute just one interpretable scan result for this disease. Search tables, captions, figures and posted results as well as abstracts. The [screening log](studies.csv) preserves negative and ambiguous hits.

**[Seven additional prospective trial groups](additional.csv)** each provide at least one response observation or a logical constraint on it. Six appear in the Europe PMC search alone and one in both searches. The earlier eight-row file mentions IMMUNOSARC I, but its partial response falls outside the three cohorts used for the 47. The seven were identified in this focused search. They do not represent all other studies. A row is a trial group, and unique people cannot be counted across groups.

**Follow-up.** The seven are the original extraction. [Rechecking INBRX-109](../../2026-12-13-emc-trials/survey/README.md#a-correction-to-the-first-screen) identified a clinical entry alongside the laboratory model. Its diagnosis is qualified and a response can only be partially constrained. The historical selection remains frozen for comparisons.

## A sustained response with documented lung involvement

[O’Sullivan Coyne and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/) reported three EMC enrollments in the single-agent cabozantinib study. Results describe one confirmed partial response under RECIST 1.1. Multiple lung nodules were observed for two years before treatment. The investigators reported the response after ten 28-day cycles and continued participation after 99 cycles at the data cutoff. Figure 2C compares chest images at baseline and after 98 cycles. Total time receiving treatment, time after the response and the date of the illustrated scan are different quantities.

- **Denominator.** Table 1 counts 55 enrolled and 54 evaluable across all diagnoses. One person never started. If these definitions apply uniformly, either two or three EMC participants were in the authors’ evaluable set. Figure 1A also includes a “no scan” category. The response is real as a reported observation, while a scan-assessable EMC denominator remains unclear.
- **Duration.** Figure 1C labels only the responder as EMC among those completing at least six cycles. If the labeling and coverage are complete, the other two entrants did not also complete six cycles. Reasons for stopping cannot be inferred. The legend and direct observation matter more here than extrapolation from the exceptional case.
- **Interpretation.** Central confirmation was required for the first stage only. No individual fusion result was linked to this outcome. The pre-treatment observation interval is evidence of a potentially slow course. It does not explain away shrinkage or prove that the drug caused the long survival. The study cannot establish lung-specific sensitivity or rank treatments.
- **Provenance.** The [August discovery file](../../../literature/emc-clinical-sweep-c4.json) already points to the article. The contribution here is connecting the case and its limits to the endpoint claim. Both PMC versions, the published PDF, Figure 1, the three supplements and the [trial record](https://clinicaltrials.gov/study/NCT01755195) were retrieved. This targeted registry check is outside the search totals below.

## Useful observations of different kinds

| Source | What can safely be extracted |
| --- | --- |
| [IMMUNOSARC I](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/), phase II | One confirmed category of partial response in EMC by central reading. Four enrolled. No secure denominator for the subtype response rate. |
| [Maki, Appendix Table A3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716936/) | One EMC with stable disease on sorafenib in a selected group without progression at six months or beyond. This table alone cannot give the chance of that outcome. |
| [Xu, Tables 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10520347/) | One EMC among seven other diagnoses on anlotinib maintenance. One partial response and six stable, so the EMC case must be in one of those categories if the rows describe the same people. All had already achieved some control with chemotherapy. |
| [Spartalizumab and TNT](../figures/README.md) | One best stable response followed by progression. A separate case with about 4% reduction in measured lesions and no objective response. Stability versus progression is unclear for that second case. |
| [R1507](../r1507/README.md) | Eleven participants with zero confirmed responses under WHO criteria. The [September census](../../../literature/emc-census-2026-09-12/REPORT.md) had already identified the trial. |
| [2017 series, Tables 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5574947/) | Both rare subtypes in rows 6 and 7 received pazopanib and had stable disease. Assigning the duration to the correct subtype relies on distinguishing ESMC from EMC. Keep that distinction visible. |

These results include possible reuse, selected survivors and different response definitions. They cannot be added to produce a new pooled percentage. See [other verified studies](../treatment/README.md) and [related publications](../overlap/README.md).

## How much was searched

On 13 December 2026 Europe PMC returned 47 records for EMC names with phase II or phase 2 in titles or abstracts and a sarcoma term. PubMed returned 17 for the same names with a trial publication type or prospective, trial or phase in the title or abstract. Five papers appeared in both. The [query URLs, receipts and hashes](sources.json) include the exact spellings and syntax. The 59 unique PubMed IDs include 51 available full-text bodies and eight screened here through abstracts. Separate modules verify some of those from additional sources. Targeted term searches covered myxoid chondrosarcoma, EMC and NR4A3, followed by focused inspection. This was a test of coverage, with neither duplicate human screening nor an exhaustive supplement search. An unclear classification can reflect an incomplete search.

[Registry screen](registry.csv) records 25 trials in the narrow search and 30 in the broader search, which included all 25. Ten had posted results. Only one contained “myxoid chondrosarcoma” or the separate word “EMC” in the results section. The NR4A3 expression hit in a separate trial was unrelated. Disease terminology in eligibility alone is insufficient. Trials that allow many sarcomas may omit the subtype entirely from the registry.

Run `python check.py` to verify counts or `python check.py --cache PATH` to check the archived inputs, result fields and two key tables with files named by the keys in sources.json. Database results can change between retrievals. Copyrighted articles are not redistributed. Manual classifications, group linkage and chart interpretation require review against the originals.
