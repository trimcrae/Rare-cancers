---
id: DOC-EMC-SURVIVAL-APATINIB-20261216
title: How much of the apatinib survival analysis can be recovered?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test survival estimates, prognostic comparisons and drug attribution against figures and appendix records.
scope: Rank 101, the Xie 2020 series and selected subsequent uses.
audience: [external reviewers, maintainers]
---

# How much of the apatinib survival analysis can be recovered?

**The case for greater benefit in EMC remains unproven.** In [Xie et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7237692/), p. 3518 calls the association significant at p = 0.08. The stated screening threshold was 0.05. Figure 4 gives p = 0.14, with a hazard ratio of 0.31 compared with conventional tumors and a 95% interval of 0.07 to 1.44. Values on either side of equal hazards are compatible. A log-scale Wald calculation with values that round to the displayed entries can produce that p-value. The source of the earlier p-value and the multivariable model specification remain unknown. Every analyzed patient took apatinib. Natural history could differ by diagnosis.

The [registration](https://clinicaltrials.gov/study/NCT04260113) lists 40 people. The authors describe a retrospective review at two Peking University centers. Seven patients were lost before analysis. Among the 33 analyzed, the appendix identifies three myxoid cases, separate from four mesenchymal cases. Individual molecular confirmation is unavailable. All three had lung involvement. The progression codes for two indicate deterioration and the third indicates no progression. There are no death dates or lesion-specific changes in these fields. A hazard ratio cannot be validated by treating all deterioration as progression. Do not infer an EMC survival estimate from the mixed curves.

## What the survival figures show for all 33

[Original PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC7237692.1/PMC7237692.1.pdf), Table 2 p. 3516, Figures 2 and 3 pp. 3517–18, Table 3 p. 3521. The two clocks start at apatinib initiation. Progression-free survival (PFS) counts progression or death. Overall survival (OS) counts death from any cause.

| Measure | Printed estimates | Conditional reading of the plotted analysis |
|---|---|---|
| Six-month PFS | 72.90% in Table 2, 76.40% in Table 3 | 75.91%, with the exact Table 2 confidence limits of 55.90–87.75% after rounding |
| Twelve- and 24-month PFS | 54.82% and 12.46% | Both agree. At 24 months the reconstructed lower limit is 2.19% versus 2.22% in Table 2. |
| Twelve-month OS | 75.8%, interval 87–100% | About 75.8%. The printed interval excludes its own estimate. |
| Twenty-four-month OS | 61.9%, interval 77–100% | About 66.3%. This interval also excludes its estimate. |
| Median OS | Unreached in abstract and Table 2, 42.10 months in Table 3 | First drop below half near 42.1 months, from 55.25% to 27.63%. One death among just two still at risk determines this median. |

At month 24, the OS tick lies between the eighth and ninth drops. Figure 3 has ten deaths, matching eight disease deaths plus two deaths described as infection-related with uncertain treatment attribution. The paper cannot establish which analysis version to prefer. The reconstructed medians and percentages describe a graph. They do not supersede the need for event and censor data.

### Reconstruction and alternatives

The [program](check.py) uses the 4499 × 3771 embedded JPEGs, measuring down from pixel zero. In both plots 100% is near y = 209.5. Zero is near 3092 for PFS and 3092.5 for OS. Tick centers for 0 and 24 months in Figure 3 lie at x = 436.5 and 2432.5. The last OS fall centers on 3938. For each visible level, search decreasing integer risk counts from 33, allowing intervening censors. Apply the ordinary Kaplan–Meier step with no weights or delayed entry. Each drop is one event except two events compressed near PFS month 21.4 based on the cumulative event totals, represented as consecutive events without intervening censoring. Constrain each selected risk-table entry to lie between the preceding post-event count and the next pre-event count. This assumes the printed counts and their event order apply to the curve.

With two pixels of tolerance per level exactly one sequence remains per figure. PFS starts at risk 31 at the first event, then 29, 28, 26, 25, 24, 21, 18, 17, 16, 15, 14, 11, 8, 7, 6, 5, 4, 3 and 1. OS uses 33, 30, 27, 26, 24, 23, 21, 8, 6 and 2. Allowing seven pixels, approximately half the line thickness, retains 110 PFS sequences giving 75.68–76.17% at month six and 35 OS sequences giving 66.09–66.51% at month 24, rounded outwards. Neither range is a statistical interval. With Greenwood variance and normal limits on the log of minus log survival, only one of the 110 PFS sequences also matches both printed six-month limits, all three values at month 12, and the point and upper limit at month 24 at reported precision. Those constraints were explored after seeing the printed limits. Hidden ties, other censor conventions or inaccurate tables could change the reconstruction.

## Is treatment timing recoverable?

The [appendix](https://web.archive.org/web/20200627202040id_/https://www.dovepress.com/get_supplementary_file.php?f=253201.docx) agrees with Table 1 for age, sex, performance status, diagnostic mix, prior systemic treatment and site counts. [Treatment minus diagnosis in days](lag.csv) gives one negative interval in conventional case 13. The dates imply treatment 200 days before diagnosis. Using 30-day months, a sensitivity check moving that diagnosis back two calendar years reproduces the mean, standard deviation and both confidence limits with a Student t interval for the mean. This is an illustrative hypothesis only.

The same change leaves 11 of 33 over 24 months, compared with 17 in Table 1. Even reassigning one case cannot close this gap. The illustrative change yields 17 over **12** months. Neither the intended date nor the group used in regression can be recovered. The 60 mm threshold also changes inclusivity between Table 1 and Figure 4. Exact sizes and model output would resolve these questions.

## Follow the actual use of the claims

* [Stacchiotti, ref 61](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) repeats 21.2 months as median response duration with one partial response and two stable cases. [Prior checks](../../2026-12-16-emc-systematic/landmark/README.md) show how the value can arise from treatment starts. Dates from first objective response are missing. The second appendix partial response and the plotted single EMC bar crossing 30% still need reconciliation. This is the same source problem. See also the [possible earlier cohort overlap](../../2026-12-13-emc-trials/apatinib/README.md).
* [Discussion ref 16](https://pmc.ncbi.nlm.nih.gov/articles/PMC11024735/) compares a case at 11.8 months with 4.7 months on apatinib. The published mixed apatinib median is 12.4 months. The case falls on the opposite side of the benchmark. The 4.7 appears in the separate 180-person [chemotherapy](https://pubmed.ncbi.nlm.nih.gov/24099780/) row of Xie Table 3. That match does not establish how the value was chosen. No efficacy comparison follows.
* [Skull base review Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10971225/) pairs 33 cases with the seven-month median of 20 conventional cases. The full cohort also lacks a demonstrated skull-base-only denominator. [Two](https://pmc.ncbi.nlm.nih.gov/articles/PMC9697271/) [other reports](https://pmc.ncbi.nlm.nih.gov/articles/PMC12650801/) preserve the mixed median.
* The 26-person [pazopanib trial](https://pubmed.ncbi.nlm.nih.gov/31331701/) in Xie Table 3 had 23 in the modified set and four responses among 22 evaluable. [Registry enrollment](https://clinicaltrials.gov/study/NCT02066285) spans two diagnoses. In a separate ten-person row the 22.6-month estimate belongs to eight conventional or clear-cell cases per [earlier Jones verification](../../2026-12-16-emc-recurrence/exposure/README.md).

[Comparisons](checks.csv) · [Citation ledger](citations.csv) · [Receipts](sources.json). Europe PMC returned eleven citing records including all nine from PubMed Citedin. Eight full texts, two publisher bibliographies and one failed article route were available. OpenAlex listed 13 but returned rate limits for its citing set. The limited Crossref update search yielded no correction. Missing citations, additional publication versions and unresolved conference overlap remain open.

Run `python -B check.py` with SciPy or pass a directory containing the named archive files for source verification with NumPy, Pillow and Poppler pdfimages. This AI-assisted check reuses the earlier same-day verified public sources and two matching archive copies. Have a human verify the figures and definitions independently. Request the analysis version, death times, first-progression dates, model coding and landmark estimates before substituting values.
