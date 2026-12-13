---
id: DOC-EMC-TRIAL-CANDIDATE-REREAD
title: What counts as a best overall response in EMC?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Recheck diagnosis and outcome linkage at two reading stages and test a stricter endpoint definition.
scope: The 44 flagged papers in the earlier 659-paper sarcoma search.
audience: [external reviewers, maintainers]
---

# What counts as a best overall response in EMC?

**Use one trial group from titles and abstracts and five after checking the reports.** One additional figure names an EMC case with stable target lesions. The wording leaves the person’s best overall response uncertain. Even a strict reading limited to literal assignments in prose or tables retains four groups from the reports.

[All 44 paired readings](assessments.csv) · [Earlier search](../../2026-12-13-emc-trials/survey/README.md) · [Source receipts](sources.json)

| Reading rule | Title and abstract | After deeper reading | Reason for change |
| --- | ---: | ---: | --- |
| Explicit diagnosis and response in prose or table, with no deduction or chart reading | 0 | 4 | Japanese trabectedin, cabozantinib, sunitinib plus nivolumab and sorafenib |
| Also accept a forced deduction from the abstract and a linked best response on a chart | 1 | 5 | The Japanese result becomes inferable in the abstract. First-line anlotinib qualifies through a figure. |
| Also accept a target-lesion category as informative | 1 | 6 | The phase Ib vismodegib combination contributes the sixth group under this wider definition. |

These are counts of groups with at least one assignable category. No treatment effect is estimated. The stricter five were all in the first search. Widening the search to another 629 papers still yielded no additional qualifying group under this rule. The five do not depend on results from the separate cross-cancer searches.

## The change that matters

[Gounder et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9187109/) link [Figure 5A](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5e3/9187109/f5be1f166ecf/nihms-1813171-f0005.jpg) to phase Ib. The EMC lane is marked SD and 51 weeks. The figure legend identifies the outcome as best response of the target lesion and the interval as time on study. A patient can develop new lesions despite stable measurements of the original tumors.

The trial assessed participants every six weeks and normally stopped treatment upon progression. Staying for 51 weeks makes disease stability plausible. That observation cannot establish which visits had complete evaluations, when stability began, or whether the figure encodes an overall response. [Posted outcome 3](https://clinicaltrials.gov/study/NCT01154452?tab=results) also refers to target lesions, covers up to four months and has just three people in each phase Ib dose group against nine treated in the report. It lacks a diagnosis key. Retain the target-lesion result as partial information. A linked overall response assessment would change that judgment.

The two phase II arms are separate. The EMC combination entries disagree across [Figure 3B](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5e3/9187109/8797cb831f20/nihms-1813171-f0003.jpg) and Figure 5D. Neither a corrected duration nor a specific overall response can be read from them. See the [earlier side-by-side comparison](../../2026-12-13-emc-trials/unclear/README.md).

## Why the other five survive

- [First-line anlotinib](https://pmc.ncbi.nlm.nih.gov/articles/PMC11443219/). [Figure 3A](https://pmc-oa-opendata.s3.amazonaws.com/PMC11443219.1/ccr-23-3983_f3.jpg) colors the fifth bar from the top for EMC and labels it stable. Counting all 40 labels gives one partial response, 26 stable, eight progressive and five unevaluable. These exactly reproduce Table 3 for best overall response. The corresponding color in panel B also carries a stable label. This is stronger than inferring response from target-size change alone, though the chart still needs independent interpretation. The length of the bar measures treatment duration.
- [Japanese trabectedin abstract](https://pubmed.ncbi.nlm.nih.gov/27418251/). The five treated participants are described as having the two named histologies. The only partial response was in mesenchymal chondrosarcoma and everyone else was stable. Assuming both types were represented, at least one EMC was stable. [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) confirms two stable cases. The number two cannot be obtained from the abstract.
- [Cabozantinib](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/). The indexed abstract reports activity without a named category for EMC. Results explicitly link one confirmed partial response to EMC. The chest images and treatment duration are unnecessary for the assignment.
- [Sunitinib and nivolumab](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/). The phase II central assessment explicitly names one EMC partial response. The number of EMC cases assessed is uncertain.
- [Sorafenib](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716936/). Appendix Table A3 names one EMC with a best result of stable disease in a selected long-control subset. This establishes an observation without yielding a rate.

## What was checked

An AI reader used the order of the blank review workbook and the saved PubMed records. An initial broad scan for chondrosarcoma or disease-related terms flagged eight of the 44 indexed titles and abstracts for closer reading. The title and abstract decisions were saved before screening article text and inspecting selected tables and graphics. The [original decision file](https://github.com/trimcrae/Rare-cancers/blob/5a6dbc74709196efb868154f9bb8190e5b7c5919/research/analyses/2026-12-13-emc-trials/survey/decisions.csv) was consulted only after that second file was written. Earlier findings were visible in the inherited conversation. This repeat check shares context, documents and search limits with the earlier analysis. It supplies no independent human validation.

All 44 abstract decisions agreed with the earlier reading. The deeper readings differed for one paper. In the CSV, E denotes an exact category, C partial information, Q a disputed count, and a dash no credited additional category or constraint. No credit can also mean a duplicate report, an inaccessible detail or an unverified assessment. Only the 44 flagged papers were reread here. We did not validate the other 615 or estimate search sensitivity.

Run `python3 check.py` to check frozen judgments, chart label totals and sensitivity counts. With the [original frame](../../2026-12-13-emc-trials/survey/frame.csv) alongside, the script also checks identifiers and overlap with the first search. With lxml, pass the original archive root containing `core/raw`, `matched` and `unclear/scratch` to verify records, article hashes, key passages and selected image and registry digests. Image interpretation and clinical interpretation remain judgment calls.
