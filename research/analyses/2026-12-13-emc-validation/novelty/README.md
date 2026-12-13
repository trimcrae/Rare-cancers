---
id: DOC-EMC-TRIAL-METHODS-PRECEDENTS
title: What would an EMC trial retrieval study add?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test the proposed contribution against prior methods and two reported observations.
scope: Selected published precedents and a post hoc search of 99 public article bodies.
audience: [external reviewers, maintainers]
---

# A narrower question for the paper

**How often does the underlying trial report let a reader assign an outcome to at least one person with a rare diagnosis, when the title and abstract leave that outcome unclear?** The useful part is showing exactly which extra information supports each assignment and where a seemingly good match fails. Full-text searching, registry linkage and chart extraction all have precedents.

## What earlier research already did

| Source and location | Implication for the EMC study |
| --- | --- |
| [Blanc et al., 2015, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC4405619/) compared journal website searches with PubMed title and abstract searches for shared decision making. | Increased retrieval from full text is established. Distinguish a paper mentioning a term from a group with an assignable outcome. |
| [Felix et al., 2021, Trial status and Statistics](https://pmc.ncbi.nlm.nih.gov/articles/PMC7940237/) found 75 of 146 Ewing sarcoma trials recruited across diagnoses without dedicated analysis. They calculated response and control rates for trials accruing at least ten Ewing patients. | A close sarcoma precedent. A linked observation in one person answers a different question from an estimated rate. |
| [Haslam et al., 2023, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC9840247/) listed 29 exclusions for missing tumor-specific responses in a review of biomarker-selected basket trials. | Explicitly preserve reports where a rate is unavailable but one case is identifiable. The published exclusion count gives no estimate of how often such recovery succeeds. |
| [Alshankati et al., 2025, Data extraction](https://pmc.ncbi.nlm.nih.gov/articles/PMC12281959/) converted waterfall plots into tabular data for a prediction study. | A measured change in target lesions still needs a diagnosis key and a response assessment. |
| [Michelon et al., 2026, Section 2.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12896480/) excluded studies lacking Ewing subgroup data and studies with fewer than five patients. | An index of small observations can complement a review requiring studies suitable for pooling. |
| [Holt and Smalheiser, 2026, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC13248297/) increased registry-to-paper linkage using full text and other sources, including background mentions. | A trial identifier can connect papers even when they report no treatment outcome. Deduplicate and confirm the actual enrollment group. |

The [search receipts](sources.json) include dated PubMed topic searches on full text, reporting, subgroup retrieval, sarcoma, basket studies and figure extraction. This is a selected methods comparison. Titles were used to find leads, with abstract and primary text checks for close comparisons. Searches overlap, some quoted phrases were ignored, and no exhaustive prior-art or priority claim follows.

## Testing two attractive leads

A separate, **post hoc** search looked for additional accounts of the reported 696 days of stability on idasanutlin or 15 months on trabectedin with docetaxel. The two original articles were already known. PMC searches using disease names plus drug names, aliases and related terms produced 74 combination-query records and eight idasanutlin-query records, with two shared. A PubMed disease search restricted to 2025–2026 by publication date returned 38 journal records and two book entries. Twenty journal records had PMC accessions and one overlapped the drug searches. We therefore scanned **99 distinct article bodies**. The other journal records and book entries did not enter the full-text comparison. Search engine dates and coverage vary.

The [screening table](screen.csv) records all 99 and the meaning of each numerical hit. We searched for 15 months, 696 days, 22.9 months or 23 months, including selected spelling and spacing variants. We checked all ten articles with a matching duration. The only matches to those specific observations were the original reports.

- [Idasanutlin](https://pmc.ncbi.nlm.nih.gov/articles/PMC8541972/) gives 696 days in both a range and a description of an EMC participant. These are two mentions in one study.
- [Trabectedin with docetaxel](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978949/) lists two separate 15-month observations. One was EMC and the other leiomyosarcoma. The count discrepancy in that study remains open.
- [The TNT study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10206273/) reports stability for 15 months in a person with endometrial carcinosarcoma. The nearby sarcoma table includes EMC. [A synovial sarcoma report](https://pmc.ncbi.nlm.nih.gov/articles/PMC13259740/) gives the interval from surgery to finding a lung nodule. [An EMC series](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) gives a median time to any failure of 15 months and lists trabectedin separately from gemcitabine with docetaxel.

With a maximum distance of 250, 500, 1,000 or 2,000 characters between a disease cue and a duration, three, four, four or six articles would have been flagged. Even the narrowest distance returns an unrelated result. These are illustrative thresholds in text flattened from XML or HTML. This search is neither independent validation nor a test of general search accuracy. It could miss paraphrases, changed time units, reports without these numbers, unpublished data or inaccessible figures. Europe PMC searches supplemented discovery. Some requests timed out. No new patient count is inferred.

## What would justify a submission

Keep the fixed search separate from discovery records. Have a second reader record evidence from indexed abstracts before seeing full reports or previous classifications. Report changes after body text, tables, figures and supplements with page or panel references. Recheck linked reports, ambiguous diagnoses and a sample of unflagged records. Distinguish direct statements from inference by elimination and report whether the conclusion survives excluding inferences and disputed graphs. Until then, use the study as a traceable evidence index and avoid claims about treatment efficacy or retrieval sensitivity.

Run `python3 check.py` here for stored counts. An optional directory argument with original response files named by the keys of sources.json permits hash checks and passage and proximity verification with lxml. The program checks measurements. The clinical classification requires reading the sources.
