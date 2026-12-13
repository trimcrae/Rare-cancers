---
id: DOC-EMC-RECOVERING-TRIAL-RESULTS
title: Recovering EMC treatment outcomes hidden in clinical reports
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Evaluate retrieval of treatment outcomes and determine which clinical claims warrant private clarification.
scope: One fixed sarcoma retrieval, separate cross-cancer searches and three follow-up questions.
audience: [external reviewers, maintainers]
---

# Recovering EMC treatment outcomes hidden in clinical reports

**Read the trial reports across cancer types, including tables and figures.** The most useful new leads for extraskeletal myxoid chondrosarcoma (EMC) came from trials whose abstracts gave no EMC result. The most consequential correction concerns a survival figure that could easily be mistaken for a prognosis.

[Updated 34-entry index](../2026-12-13-emc-validation/outcomes.csv) · [Paired comparison](survey/README.md) · [Previous audit](../2026-12-13-emc-audit/README.md) · [Evidence index](../../EMC_EVIDENCE_INDEX.md)

## What a reader would miss

In a [fixed search](survey/plan.md) of 659 sarcoma papers, titles and abstracts alone established a best response category for at least one person with EMC in **one trial group**. Searching the articles and checking relevant tables, figures and supplements raised this to **five groups** on [repeat review](../2026-12-13-emc-validation/README.md). The original count of six included a target-lesion label. [A different possible sixth case](../2026-12-13-emc-validation/adjudication/README.md) lacks an individual key. A further report contained a disputed figure. A qualifying outcome could be shrinkage, stable disease or progression. This comparison measures how much can be learned from different parts of the same papers.

All five clear results came from the 30 papers also found in the first 59-paper screen. The 629 papers outside it yielded no further clear interventional category. They did contain [one observational eribulin case](../2026-12-13-emc-validation/eribulin/README.md). Additional trial results can still be missed by electronic text searches, especially in unlabelled graphs and inaccessible supplements. An earlier [ten-group exercise](matched/README.md) yielded two clear groups from abstracts and seven after further reading. Those examples were selected with prior knowledge. The sets overlap and cannot be added.

Two separate searches across cancers added [286 records for screening](survey/extra.csv). Two observations outside both the 59 and 659 stand out.

| What the authors reported | What remains unknown |
| --- | --- |
| [Idasanutlin](survey/README.md#a-second-long-observation-in-a-trial-across-cancers) · One person with stable disease for 696 days, about 23 months. | The study did not require recent documented growth over a fixed interval. Slow natural growth could account for stability. |
| [Trabectedin with docetaxel](mixed/README.md) · One person with 15 months of stable disease. The authors described growth at baseline. | The text lists 13 durations against a table total of 11. We lack individual scan dates and a comparison group. |

Stable disease means that scans did not meet thresholds for a response or for progression during the reported interval. A small amount of shrinkage or growth may still occur. Neither case proves that treatment slowed the cancer. Neither supplies an expected duration for another person.

**For lung metastases**, the [cabozantinib trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/) remains particularly relevant. It describes a confirmed partial response in an EMC case with multiple lung nodules and shows serial chest scans in Figure 2C. Three people with EMC enrolled. The number assessable is unclear. Time receiving treatment is different from the duration of a confirmed response. There is no basis here for comparing drugs, predicting an individual's response, or selecting treatment by lung involvement.

## What to clarify first

| Order | Why it matters | Material ready for review |
| --- | --- | --- |
| 1 · Japanese registry | Survival from EMC was still above 50% at five years in both groups. A median survival of 38 or 41 months is mathematically incompatible with those estimates. The numbers also appear as median follow-up. Do not infer a replacement median from the last steps of a sparse graph. | [Evidence](japan/README.md) · [Unsent question](japan/clarification.md) |
| 2 · Two surgical reviews | The original table and graph describe freedom from local recurrence, 58% with free margins and 7% with affected margins. Both reviews switch the outcome and the labels. The direction survives, the absolute risks do not. | [Evidence](margins/README.md) · [One unsent question for both](margins/clarification.md) |
| 3 · Italian and French series | The second-line regimen rows do not reproduce 46.1% disease control under a common counting rule. The lung counts and survival curves also need definitions. Multiple lung lesions can still be confined to the lungs. | [Evidence](italy/README.md) · [Unsent question](italy/draft.md) |

No messages were sent. These are requests to check definitions and denominators. None establishes the origin of a discrepancy. A paper on the prevalence of publication errors is unwarranted given how these examples were selected.

## Changes to our own conclusions

- [Apatinib](apatinib/README.md). The paper and appendix disagree on whether one or two of three cases responded. The three reported times can be reconstructed from treatment start with one cutoff assumption. The first-response dates required to verify response duration are missing. Withhold the 21.2 months and the response fraction. This changes a secondary arithmetic check, leaving the original 47 observations untouched.
- [INBRX-109](survey/README.md#a-correction-to-the-first-screen). A clinical entry in Table 1 was overlooked in the first screen. Its diagnostic qualification and lack of a patient key limit what can be said.
- [Retrospective combination therapy](retrospective/README.md). A graph's color assignments do not transfer to the next graph. Do not use this study as evidence of a confirmed EMC response in the repurposing review.
- [Candidate generator](../../hypotheses/build-candidates.mjs). Cabozantinib was described as untried despite a confirmed EMC response in its cited source. The updated group also credits the sorafenib appendix. The group's novelty score fell from two to one and its composite score from 14 to 13. The strength of evidence stayed unchanged. These are internal research priorities, with no prescribing implication.

## Decision on a paper

**Keep a short methods and evidence paper in development. Hold submission.** The useful claim is that a reader can recover otherwise hidden trial outcomes and distinguish them from unassignable observations. The [review comparison](prior/README.md) checked eight selected observations in 12 accessible review bodies, with two more bodies unavailable. Prior reports and earlier repository work already recognized several. There is no first-discovery claim. A search yield based on known examples cannot establish sensitivity.

The [survey ledger](survey/frame.csv) contains 945 unique records and the [fixed-frame decisions](survey/decisions.csv) cover every flagged paper. The plan was written locally before broader retrieval, after earlier leads were known. It was neither registered nor blinded. AI-assisted screening and chart interpretation still need independent verification. The index is a selected reading aid. Entries can overlap and include unresolved enrollment, pathology and case reports. Never count them as patients or calculate a pooled response rate.

| Remaining decision | Evidence needed |
| --- | --- |
| Which figures justify assignment? | Recheck the [12 unclear papers](unclear/README.md), [three further trials](extension/README.md), [two mixed trials](baskets/README.md) and [diagnostic exclusions](diagnosis/README.md) with independent clinical review. Resolve conflicting labels or retain exclusions. |
| Are further public outcomes accessible? | Check Kelly and hyperthermia supplements and preliminary navtemadlin efficacy. [Three supplements](../2026-12-13-emc-validation/supplements/README.md) and [ALTER-S007](../2026-12-13-emc-validation/updates/README.md) have now been evaluated. Refresh the deposited search frames and review new or changed records separately. |
| Can the registry resolve the missing cases? | The [posted-results screen](registry/README.md) searched selected fields for 81,416 studies. R1507 was the only separate EMC efficacy group found. A mixed group containing a centrally classified EMC yielded a pathology constraint. No standalone scan outcome follows from it. A diagnosis key or disaggregated results would be needed. |
| Is this worth submitting? | Reproduce the paired comparison with independent review and update the prior-work search. If the additional cases cannot be defended, retain the corrected evidence index even if the paper is dropped. |

## Reproduce the checks

Run `python3 replay.py` here with Python 3.11 or newer. It checks the frozen tables, study links and calculations offline. The optional argument is a local archive folder organized as shown in [the driver](replay.py). With the archived inputs, lxml, Pillow, PyMuPDF and Poppler tools, additional checks cover hashes, passages, registry queries and figure measurements. Subdirectories describe retrieval and limitations. Full articles, restricted supplements and author correspondence are not distributed here. Checks cannot certify clinical interpretation.
