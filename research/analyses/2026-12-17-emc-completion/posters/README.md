---
id: DOC-EMC-COMPLETION-POSTERS-20261217
title: What the 2015 conference abstracts actually report
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Trace cohort updates, mixed histologies and denominators back to the final meeting program.
scope: CTOS 2015 meeting reports and later versions. AI assessments only.
audience: [external reviewers, maintainers]
---

# What the 2015 conference abstracts actually report

[Original conference program](https://www.ctos.org/Portals/0/PDF/2015%20CTOS%20Final%20Program.pdf) · [Comparisons](checks.csv) · [Coverage](coverage.csv) · [Source log](sources.json)

## Diagnosis determines which comparison applies

[Syed, poster 036](https://www.ctos.org/Portals/0/PDF/2015%20CTOS%20Final%20Program.pdf#page=163) appears under the title spelling “Trabectidin.” On printed pp 149–150, the five patients classified as myxoid were pooled with eight other patients. The **36-month median time without progression applies to mesenchymal chondrosarcoma**, a different group of five. The [2016 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4939148/) correctly associates the medians with their groups. It reports mean age 53. The two means at consent in the abstract weight to around 47.3. Whether the review used another age landmark is unknown.

| Quantity | Text | Raster table on printed p 150 | Interpretation |
|---|---|---|---|
| Metastatic disease | 14 of 18 | 5 + 11 of 18 | Both distributions sum to 18. Check timing. |
| Median months on treatment in the other group | 3 | 2 | Three is the median number of cycles. Check actual dates. |
| Two or more prior lines | 11 of 18 | 3 and 8 with 27% and 73% | The percentages divide by 11. Within groups the counts give 60% and 61.5%. |
| Other group progression-free at six months | 8% | 8% plus two PFS exclusions | Verify which denominator entered the analysis. |

The table footnote excludes two people given just one cycle without follow-up imaging. The five mesenchymal patients had at least five cycles each. Under a literal reading, 11 of 13 others remain for PFS. Any **positive** ordinary unweighted Kaplan–Meier estimate from 11 simultaneous entrants is at least 1/11, or 9.1%. With any fixed number of events, putting all withdrawals first minimizes the estimate. If positive, at least one person remains immediately after the last event. Later withdrawals do not change its height. The asterisk sits on the row for PFS in months. If the exclusions applied only to those time summaries, a separate six-month binary calculation could still use all 13. One of 13 rounds to 8%. It cannot identify the method or the correct result. Neither group supplies an EMC-specific comparison.

The other group includes nine men and four women. The printed 70% and 31% compare with 69.2% and 30.8% from the counts. Coarse rounding is possible. The counts reconcile with the later review. A second AI reading checked the table, including the exclusion footnote and possible alternative denominators.

## Two primary EMC abstracts

- [Chugh, poster 198](https://www.ctos.org/Portals/0/PDF/2015%20CTOS%20Final%20Program.pdf#page=279) spans printed pp 265–266. Four of five current samples passed quality checks. The fifth result involved an archived primary. The [six-person journal report](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/) extends the enrollment window. Keep both versions linked and do not pool patients. Both archived-sample sentences print N4A3 in place of NR4A3. Count one spelling issue. The [2014 response series](https://pubmed.ncbi.nlm.nih.gov/24703573/) does not validate expression as a predictor.
- [Brenca, poster 033](https://www.ctos.org/Portals/0/PDF/2015%20CTOS%20Final%20Program.pdf#page=162) starts midway down the left column and continues at the top right. The finding concerns models. For chemotherapy the [2013 clinical series](https://pubmed.ncbi.nlm.nih.gov/24345066/) illustrates how the denominator affects the reported threshold. The [trial record](https://clinicaltrials.gov/study/NCT02066285) and [later report](https://pubmed.ncbi.nlm.nih.gov/31331701/) support chronology.

Paper 037 pp 115–116 excluded suspected EMC. Posters 089 and 191 include myxoid chondrosarcoma rows. Verify site filters, coding and analysis populations. This search used the final program and literal terms including myxoid chondrosarcoma, EMC, NR4A3 and the poster number. Image-only mentions elsewhere could be missed. Full coverage here refers only to the two specified abstracts, with no claim about separate posters or later articles.

Run `python -B check.py` here for arithmetic or add the receipt directory for source and page verification. Compare the image transcription independently. No human review yet.
