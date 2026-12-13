---
id: DOC-EMC-SIX-MONTH-LETTER
title: Checking the six-month progression-free survival benchmark in extraskeletal myxoid chondrosarcoma
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Provide a draft technical letter for scientific review before any external submission.
scope: Compatibility of published survival summaries under stated assumptions.
audience: [external reviewers, maintainers]
---

# Checking the six-month progression-free survival benchmark in extraskeletal myxoid chondrosarcoma

To the Editor,

Wąż and colleagues [1] cite a 2013 Italian chemotherapy series in which 50% of patients with advanced extraskeletal myxoid chondrosarcoma (EMC) were reported to be alive without progression at six months. The original investigators suggested that series like theirs could provide a comparison group for future trials [2]. Before using this percentage as a benchmark, we would like to clarify a discrepancy in the original report.

Stacchiotti and colleagues [2] studied 11 patients with molecularly confirmed EMC. Ten were evaluable for tumor response. The authors reported progression-free survival (PFS) for the entire group. Progression or death counted as an event. When a patient underwent complete surgery without progression, the authors censored follow-up at surgery. A censored patient leaves the group at risk without causing a downward step in a Kaplan–Meier curve.

Table 2 of the 2013 report marks three such operations at months 5, 5 and 7. The only two entries ending at month five are the two surgical censors. Yet Figure 2 falls from approximately 73% to 52% there and stays level through month six. These are approximate readings of the plotted line. We interpret the time axis in months based on the reported PFS range and median. The text’s 50% may be a rounded description of the curve. The question is why the curve falls when both patients appear to have left observation without an event.

We assumed a common time origin, all 11 patients at risk initially, no later entry and events counted before censoring at tied times. Four entries end before month five, at months 2, 3, 4 and 4. After the two operations at month five, the next listed time is month seven. Even if all four early exits were events, seven of the original 11 would have avoided a recorded event before the operations. Censoring both patients at surgery leaves the estimate at 7/11 (63.6%) through six months. Classifying any of the four earlier exits as censored raises this value. We checked all 256 assignments of event or censoring status to the eight unmarked entries. Each gives at least 63.6%. Rounding times to the nearest month preserves this lower bound.

A second check requires less timing information. Figure 2 shows five patients at risk at six months and no step there. If both early operations occurred strictly before six months, at least two of the six exits were censors. The smallest estimate occurs when exactly two patients leave observation before all four events. This leaves nine at risk before the first event and gives 5/9 (55.6%), still above the plotted value. Both the plotted curve and a calculation treating every unmarked entry as an event reach a median of eight months. Agreement on the median therefore misses the discrepancy.

Neither lower bound is a corrected clinical estimate. The published information cannot establish which assumptions or definitions account for the difference. Could the authors of the 2013 series clarify the time origin, the analysis population and how surgery entered the PFS calculation? A suitably de-identified summary of numbers at risk, events and censorings by time through six months would allow independent verification. Until then, the six-month figure merits a qualification when used as a historical comparison.

## References

1. Wąż J, Remiszewski P, Spałek M, et al. The role of metastasectomy and chemotherapy in the multimodal treatment of extraskeletal myxoid chondrosarcoma — a case series with literature review. Oncol Clin Pract. 2026, 22, e00526091. [doi 10.5603/ocp.108816](https://doi.org/10.5603/ocp.108816).
2. Stacchiotti S, Dagrada GP, Sanfilippo R, et al. Anthracycline-based chemotherapy in extraskeletal myxoid chondrosarcoma: a retrospective study. Clin Sarcoma Res. 2013, 3, 16. [doi 10.1186/2045-3329-3-16](https://doi.org/10.1186/2045-3329-3-16).

## Data and methods

This analysis used publicly reported aggregate outcomes and published follow-up times. The [calculation and sensitivity checks](../benchmark/README.md) and [event-order enumeration](landmarks.py) are available for inspection.

## Use of artificial intelligence

OpenAI language models were used to search the literature, extract reported measurements, write and run analysis code, draft this letter and check the interpretation. This draft awaits independent human verification and author approval.
