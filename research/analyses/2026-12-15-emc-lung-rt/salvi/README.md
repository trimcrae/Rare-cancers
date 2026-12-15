---
id: DOC-EMC-BOLOGNA-FOLLOWUP
title: Reconstructing follow-up after lung radiation in Bologna
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test whether the earlier lung radiation series contributes distinct EMC cases and check the follow-up period used in a later review.
scope: Two meeting records, Frakulli 2015, Longhi 2024 and the 17 radiation studies in the Kretzschmar review.
audience: [external reviewers, maintainers]
---

# How long were patients followed after lung radiation?

**The original report says 17 months after treatment. A later review lists 49 months.** We could match the numbers of people, lung metastases, two-year local control and survival. The starting point of the review's 49 months remains unclear. The earlier report also cannot establish any additional patient with extraskeletal myxoid chondrosarcoma (EMC).

## Are these separate patient groups?

| Report | Direct evidence | Limit |
|---|---|---|
| [Salvi, April 2015, EP-1343, pp. S724–725](https://doi.org/10.1016/s0167-8140(15)41335-0) and [Salvi, September 2015, abstract 3417, p. S694](https://doi.org/10.1016/s0959-8049(16)31891-3) | All ten names in the first [meeting record](meetings.json) recur by surname and initials among the 20 in the second. The second title says “Final results”. Nine of the ten names also match Frakulli by surname and first initial. | Metadata only. No counts, enrollment dates or tumor types assigned from these records. |
| [Frakulli et al., October 2015, abstract](https://pubmed.ncbi.nlm.nih.gov/26408729/) | October 2010 to July 2014. Stereotactic body radiation therapy (SBRT) for 68 lung metastases in 24 people unsuitable for surgery. Bellaria Hospital and Rizzoli Orthopaedic Institute appear in the affiliations. | The abstract groups bone and soft tissue sarcomas. The later review lists chondrosarcoma without specifying EMC. |
| [Longhi et al., 2024, Methods and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11544818/#cancers-16-03593-t002) | Rizzoli and Bellaria. Methods report enrollment during 2010–21 with follow-up through 2023. Five of 102 treated people had EMC. Longhi, Salvi and Frezza match Frakulli by [full name](byline.csv). | The earlier dates fit within the later window. Reference 15 cites Frakulli in the introduction. This citation does not state which people were included again. The two Ferrari authors have different given names. |

Do not add these series as independent patients. Without individual links or an explicit cohort description, the overlap in treated people could be anywhere from zero to all 24 in the earlier series. The five known EMC diagnoses do not determine any treated nodule's response, pretreatment growth or local failure.

## Checking the follow-up discrepancy

[Kretzschmar et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12804006/) give median follow-up across 49 studies as 33 months, with 34 months for SBRT. Their [supplementary Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12804006.1/mmc5.docx) has 45 rows with a follow-up entry among 53 displayed. We followed the [study names](../../2026-12-15-emc-bone/rad/README.md). Frakulli is study row 36 and published reference 55.

- The abstract reports a median of **17 months after SBRT** with a range of 11–51 months. [Roeder, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7693687/#cancers-12-03242-t001) and [Lee, Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC10105948/#Tab5) also list 17 months. These are secondary summaries of the same study. The review gives **49** for that row. Its two-year lesion control of 85.9% and overall survival of 66.4% both agree with the primary abstract. Neither figure describes EMC specifically.
- All 15 displayed studies with an SBRT arm have follow-up entries, including four that also report surgery. Song gives 19 months for local control and 45 for overall survival. Two further SBRT reports are absent from this table. [Mehta, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC3807836/) give 20 months for local control and 25 for survival. [Gutkin, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC9976442/) give 25.6 months after SBRT or 62.8 months from diagnosis.
- We tried all eight combinations of one of each pair, giving each study equal weight. With Frakulli at 49, the possible medians across 17 are **25.6, 27 or 36 months**. Replacing only that value with 17 gives **20, 25, 25.6 or 27**. Restricting to the 13 SBRT-only papers gives 25.6 or 27 with 49, and 20 or 25 with 17. These are sensitivity checks across different endpoints.

**None of those rules yields 34 months.** Other conventions can. For example, average Song's two times to 32, omit Mehta, retain Frakulli at 49 and use Gutkin's diagnosis time. This gives 34 across 16 rows. This deliberately constructed example mixes starting points and provides no evidence that the review used that rule. The review may have additional inputs or used different subsets. These checks cannot establish that its statistical test or survival comparison was wrong.

## Evidence boundary and next step

The [search inventory](screen.csv) includes 24 PubMed citation links and seven records from a targeted author query, 29 distinct records. The [receipts](sources.json) include Crossref title searches, PubMed, open article checks, repository searches and failures. Journal routes to Frakulli returned 403. [Bologna's record](https://cris.unibo.it/handle/11585/543624) says attachments are not exposed. Crossref, OpenAlex, Semantic Scholar and OpenAIRE metadata did not supply the two conference texts. Publisher routes were blocked. These are targeted checks with incomplete coverage. No new primary evidence of an EMC response was established.

Obtain the Frakulli full report to see whether 49 months is measured from diagnosis or another event. Seek the review's per-study follow-up values, time origins and inclusion rules for the 49 studies. Check the September proceedings for explicit cohort details. Keep this discrepancy in the review correction file pending human verification. No basis here for a separate clinical efficacy paper.

[Follow-up inputs](followup.csv) use S for surgery and R for radiation. Run `python -B check.py` offline, optionally adding the path of the raw response folder for source checks. The verification uses public metadata and articles, plus earlier cached files. AI-assisted, without independent human review.
