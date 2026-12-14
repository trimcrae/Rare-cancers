---
id: DOC-EMC-CLINICAL-REPORT-CHECKS
title: A lung response claim, two survival timelines and a drug unit discrepancy in EMC
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Assess whether published reports support a measured pulmonary response and which findings warrant verification before reuse.
scope: Selected public reports of extraskeletal myxoid chondrosarcoma, citation paths and a repeat check of archived article tables.
audience: [external reviewers, maintainers]
---

# Did chemotherapy shrink lung metastases in the 1987 report?

**The evidence still stops at a secondhand account.** Two later Japanese papers describe shrinkage after cisplatin and doxorubicin. Both appear to refer to the same patient. The [1987 catalogue title](https://cir.nii.ac.jp/crid/1573105975743576576) names extraskeletal myxoid chondrosarcoma (EMC) and lung metastasis. The original clinical text, measurements, pathology and pretreatment trajectory remain unavailable. One later citation omits “myxoid.” Count one lead, with no verified magnitude or duration of response.

Following the treatment citations exposed two more consequential issues for the clinical evidence paper. Both concern discrepancies between public sources. Neither establishes what happened in an individual patient's care.

## Two findings to verify first

1. **The units changed in a treatment review.** [Honda et al., Treatment](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890794/#s4) describe total amounts of cisplatin for one person. A [2025 review, printed p. 12](https://link.springer.com/content/pdf/10.1007/s00432-025-06316-5.pdf) repeats the same numbers per square meter of body surface area, twice. Neither account supplies a conversion. The case describes toxicity after two courses and dose reduction after three. The review puts the reduction after two. This warrants a human comparison of both versions, with a pharmacist or oncology reviewer where possible. The [paired passages](cohorts/README.md) give no evidence of an administration error or patient harm. The treatment combined radiation and chemotherapy for a pelvic tumor with no initial lung metastasis. The [imaging timeline](both/honda.md) cannot establish a pulmonary response or the contribution of either drug.
2. **Every endpoint in a 13-person surgical series appears about ten months later in two graphs than in the individual table.** In [Ulucaköy et al., p. 1185](https://pmc.ncbi.nlm.nih.gov/articles/PMC10387953/), all seven deaths and six last observations show this pattern. One death moves from before the five-year mark to just after it, with only three people still under observation immediately beforehand. The resulting difference is large.

| Five-year overall survival | Recalculated from Table 1 | Recalculated with ten months added | Published |
|---|---:|---:|---:|
| Whole surgical series (13) | 34.5% | 51.8% | 51.8% |
| Lung spread recorded (6) | 16.7% | 33.3% | 33.3% |

The [reconstruction](timing/README.md) compares all linkable groups. With the ten-month shift, all 13 calculable medians and 15 of 15 three-year estimates agree with the paper. At five years 13 of 15 agree. The groups reuse the same patients. The [graph readings](survfig/README.md) support the longer timeline, as does a [likely overlapping conference report](turkey/README.md). Several printed subgroup values still conflict. The source of the difference remains unknown. **Do not substitute a new prognosis or measure survival from first lung spread.** The study supplies no dates for that calculation. Five of six with recorded lung spread received chemotherapy, compared with none of the other seven. This treatment selection prevents a fair comparison of benefit or harm. Retain the [reported diagnoses and diagnostic caveats](pathology/README.md).

The [forward citation check](forward/README.md) found no confirmed repetition of the disputed unit, a separate time interval or the five-year estimate in ten accessible full texts and one abstract. Coverage is incomplete.

## What else the search recovered

- [Two Japanese citations](citations/README.md) independently locate the same earlier report by volume and page. A separate 13-year interval in the 2025 review runs from first noticing a lump to assessment in the original narrative. Lung spread was already known by the preceding year. See the [1987 archive search](origin/README.md) and [older meeting reports](older/README.md) for missing pages and suspected duplicates.
- [Other platinum combinations](platinum/README.md) include a pediatric case with lung surgery after one course. The two [Drilon combination courses](cohorts/README.md) with stable disease have no linked lung measurement. [Other Japanese reports](both/README.md) separate local measurements from lung findings. A [Chinese report](asian/README.md) describes suspected lung spread after chemotherapy, with no measurable lung lesion before treatment. None of these observations supplies a pretreatment lung growth rate and a subsequent change attributable to the 1987 combination.
- [Rechecking 944 archived reports](back/README.md) uncovered 74 table elements outside the previously searched sections of 25 papers. Khoury and colleagues document **one EMC participant** in a pooled pathology analysis. That corrects the supplementary screening rationale. Treatment and response remain unassigned. The [five trial groups with assignable overall response](../2026-12-13-emc-validation/README.md) in the main 659-report comparison are unchanged. A different appendix gives a descriptive median of 59.2 months from metastatic diagnosis in five EMC cases. The censoring method is unclear, and the sites of spread cannot be inferred.
- [A trial abstract and registry search](voncheck/README.md) found no public record resolving the discrepancy in the number with prolonged stability on trabectedin and docetaxel. Keep the explicitly reported 15 months of stable disease in one EMC case separate from the aggregate counts. There are no linked lung measurements.

## Decision and handoff

Retain the source comparisons as candidates for the clinical corrections and retrieval paper. The reporting differences justify deeper review even if they prove to have simple explanations. A separate estimate of pulmonary response to platinum chemotherapy is unsupported. The targeted searches were exploratory, and the new observations should stay outside the fixed retrieval comparison. No result is ready for clinical guidance or manuscript promotion.

For the next public-data run, seek an accessible institutional or journal copy of [Ibrahim et al., 2014](https://doi.org/10.1177/230949901402200331). Check the pathology of the lung mass and look for scans before the first course and before surgery. Later remission cannot separate the effects of surgery and drugs. If blocked, check the full pediatric trial reports and appendices identified in the [table search](back/README.md) for assignments by diagnosis. Reopen the 1987 question when a scan of volume 31, p. 182 or a distinct primary account appears. Human review priorities are the original dose wording, the dates defining the Ankara survival analysis and the Japanese clinical wording. The [prior handoff](../2026-12-14-emc-mie/README.md) lists other pending sources.

## Reproduce

From this directory in the repository, run `python -B replay.py` with Python 3.12, Pillow and PyMuPDF. The 14 offline checks use committed transcriptions, source metadata and the [previously transcribed durations](../2026-12-13-emc-trials/mixed/durations.csv). Each section describes its source checks, including where archived responses, PDF tools or network access are needed. [PubMed metadata](pubmed.json) supports the linked PubMed records. The offline checks cannot verify the original charts or the interpretation of translations.

This [investigation](plan.txt) began around 08:00 UTC on 14 December 2026 and resumed around 12:15 UTC from a8208a6a4f. One coordinator and up to six parallel workers assessed public reports, overlapping cohorts, alternative explanations and retrieval gaps. Settings were inherited and usage was unavailable. The source readings and repeat calculations are AI-assisted. Independent human review is pending.
