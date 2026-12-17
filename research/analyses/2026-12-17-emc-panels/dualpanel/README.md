---
id: DOC-EMC-PANELS-DUALPANEL-20261217
title: Which treatment comparison does the C-CAT dual-panel report support?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Separate treatment receipt from molecular therapy, test the survival plots and bound conclusions for six EMC diagnoses.
scope: Whole public report and all eleven supplements of the mixed Japanese profiling comparison.
audience: [external reviewers, maintainers]
---

# Two treatment comparisons became one sentence

[Nakata et al.](https://doi.org/10.1111/cas.70214) compare two ways of testing sarcomas for gene changes. **The Discussion pairs the percentage for any matched therapy with the statistical test for molecular targeted therapy.** The distinction changes whether the difference meets the authors’ statistical threshold. The [abstract](https://pubmed.ncbi.nlm.nih.gov/41128349/) and [Results §3.6, printed page 161](https://pmc-oa-opendata.s3.amazonaws.com/PMC12775561.1/PMC12775561.1.pdf#page=6) already separate the outcomes correctly.

| Reported endpoint | GenMineTOP (G) | FoundationOne CDx (F) | Two-sided Fisher p |
| --- | ---: | ---: | ---: |
| Any genotype-matched therapy | 10/231 (4.3%) | 12/464 (2.6%) | .25115 |
| Molecular targeted therapy | 10/231 (4.3%) | 7/464 (1.5%) | .03443 |

In the [Discussion, page 165](https://pmc-oa-opendata.s3.amazonaws.com/PMC12775561.1/PMC12775561.1.pdf#page=10), look for the paragraph citing references 19–21 and the sentence mentioning TRK inhibitors. For that sentence alone use **4.3% versus 1.5%, p = .03**. The earlier 4.3% versus 2.6% comparison in the paragraph can stand for the broader outcome. These are pooled, observational measures of who received treatment. Of 965 people with sarcoma other than gastrointestinal stromal tumor, 695 had recommendation information. The study supplies no response evaluation for the six people labeled with extraskeletal myxoid chondrosarcoma (EMC).

This finishes the public assessment begun in [tokyo-21 through tokyo-28](../../2026-12-17-emc-treatment/tokyo/checks.csv). Keep those checks, including the unresolved second initial diagnosis in Table 1 and the inconsistent counts in Table 3. Rows with earlier root keys in [checks.csv](checks.csv) test additional explanations. Count no extra independent mistake from a repeated symptom. This is an AI audit awaiting human verification. No public correction is assumed.

## What 100% survival can mean

In [Figure S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC12775561.1/CAS-117-156-s004.pdf), the blue line starts with an estimated 22 people who received matched treatment. By six plotted months, about **10 remained under observation beyond that point**. There were no deaths before the landmark in that group. People followed for shorter periods still contribute observation time. The plot does not tell us all 22 survived for six months. The green lines for people without druggable findings give a separate reason to request the underlying risk table.

| Survival without druggable findings | §3.8 | Replay at six plotted months | Sensitivity at 6.1 months |
| --- | ---: | ---: | ---: |
| S3A pooled | 81.5% | 82.76% | 81.45% |
| S3B F | 81.5% | 82.41% | 81.47% |
| S3C G | 83.6% | 83.62% | 81.47% |

Moving slightly later almost reconciles A and B while losing C. No common tick between 5.5 and 6.5 months reproduces all three within 0.10 percentage point. All six other S3 levels and both one-year levels in [Figure S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12775561.1/CAS-117-156-s010.pdf) fit at the printed landmarks. Keep the green differences unresolved pending the time convention and source output. Neither an exact replacement nor a survival benefit follows. Classifying people by treatment received after testing could favor those who lived long enough to receive it. An analysis allowing treatment to start during follow-up would require dates.

### How to challenge the reading

[Survival data](survival.csv) are aggregate reconstructions. Read the vector plots in PyMuPDF path order. S2 codes have 1000 added to distinguish them from S3. Scale the 0–16 month axes by 30 ticks per month, a fitted grid with maximum rounding distance below 0.21 tick across vertices and marker centers. Treat each matching filled diamond as one censor, retaining coincident symbols. Read each vertical drop after collapsing repeated vertices. Assuming events precede same-tick censoring, work backward with n observations remaining immediately after deaths including same-tick censors. Round n × (survival before / survival after − 1) to infer the number of deaths. Test one to six terminal deaths for the two drops to zero. S3B blue also fits four terminal deaths in isolation, but this breaks the pooled event counts and the stated treatment total.

Replay forward and require agreement within 0.038 percentage point on the survival scale. Independently read each plotted landmark height without censor counting. Verify at **each tick** that the F and G panels add to pooled S3 by arm and all arms add to S2 by test, separately for deaths and censors. This yields 574 observations and 96 deaths under the stated assumptions. §2.8.1 restricts chemotherapy timing. S5 lists prior therapy counts and cannot reproduce exact inclusion. The largest time coordinate is 424 ticks, compared with §3.1 maximum follow-up 407 days. Ticks have no guaranteed calendar interpretation. The p-value comparison uses unadjusted log-rank statistics as a sensitivity check. It cannot recover the authors’ precise Cox settings from plots.

## Diagnostic evidence that survives

* In the [S7 workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC12775561.1/CAS-117-156-s003.xlsx), all 48 subtype counts by assay match S6. Two of six EMC rows have populated sequence-change slots. These columns supply no separate fusion calls. Both DNA lists in [S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC12775561.1/CAS-117-156-s005.xlsx) include EWSR1. Only the G RNA list includes NR4A3 by name. The tables still report the pairing with both assays. Different participants received each assay. These observations cannot rank the tests for EMC.
* [Figure S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12775561.1/CAS-117-156-s008.pdf) can look inconsistent with the oncoplot. The F KIT figure corresponds to 99 changes in just 69 S7 rows. Splitting comma-separated changes instead of counting rows reconciles 28 of 30 blue bars. Both residual gaps are one TP53 change in comparisons including F. This weakens a broad discrepancy claim. The estimated 14.6 changes per 100 tested and 10.2% of rows with KIT address different questions. [Bars](bars.csv) uses vector heights times the full panel denominator, rounded to nearest integer. Copy-number counts lack a matching individual matrix.
* [Reference 11](https://pubmed.ncbi.nlm.nih.gov/40755265/) overlaps the registry window and reports an EMC reassignment. Its original diagnosis and fusion order cannot jointly identify a row here. Keep its [three pazopanib observations](../../2026-12-16-emc-recurrence/genomics/README.md) separate. A [second national comparison](https://pubmed.ncbi.nlm.nih.gov/42202043/) uses three panels and a different evidence cutoff. Cohort overlap remains possible.
* Reference 38 contains the previously [flagged guideline symbol](../../2026-12-15-emc-followup/parsai/README.md). Both its PDF page 10 and XML show NR3A3 in Table 2. The [earlier source](https://pubmed.ncbi.nlm.nih.gov/36599184/) remains a separate report. The current article cites the guideline for another disease, DFSP, and uses NR4A3 for EMC. No transmission shown.

## Verification and next step

[Coverage](coverage.csv) records sections, figures, tables, supplements, results and remaining limits. [References](references.csv) maps all 47 uses and accessible sources. A key of PMC12775561 in that file indicates a target identified from the bibliography alone. Refmeta denotes PubMed records. Availability of XML does not imply that a separate audit of the cited paper is complete. PubMed and Crossref showed no linked correction for the main report. OpenAlex, Europe PMC, OpenCitations and Semantic Scholar returned no indexed citing records. The iCite field was null. A PubMed link request and two auxiliary index searches failed. These are bounded checks as of 17 December 2026.

Run `python -B check.py` here for arithmetic and internal verification. Pass the receipt directory as the sole argument to verify downloaded hashes and extract the tables, Excel data, bars and curves. Cache each successful URL in [sources.json](sources.json) under its exact key, without adding an extension. Full replay needs lxml, openpyxl, NumPy and PyMuPDF. The study data are available by request according to the paper. No individual records are redistributed.

Next, independently compare the two F numerators in §3.6 with the targeted therapy sentence in §4 and visually verify the green steps near six months in S3. A public risk table with sample selection, exact time cut and treatment starts would resolve more than additional rounding analysis.
