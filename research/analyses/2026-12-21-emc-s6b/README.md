---
id: DOC-EMC-S6B-REPLAY-20261221
title: What samples reproduce the external EMC comparison in PeerJ Figure S6B?
kind: memo
status: live
date: 2026-12-21
last_verified: 2026-12-21
purpose: Test whether a mistaken dataset citation alone explains the disputed H1FX comparison.
scope: Public microarray data, study histology sheets and two published expression panels. AI-only analysis.
audience: [maintainers, external reviewers]
---

# Which samples reproduce Figure S6B?

**The 19 samples plotted as extraskeletal myxoid chondrosarcoma (EMC) match the 19 myxoid liposarcomas in GSE6481.** The comparison group matches 59 other soft-tissue sarcomas. Neither group has a chondrosarcoma label in the source study. A citation typo alone is very difficult to reconcile with these data.

This changes the reading of [Chaiboonchoe et al., PeerJ 14, e21497 (2026)](https://doi.org/10.7717/peerj.21497). Their [Results and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374579/) use the significant H1FX difference to argue that the gene distinguishes EMC from cartilaginous tumors. **Withdraw that comparison as evidence for EMC specificity.** The data reproduce a difference between other tumors. This does not settle how H1FX behaves in true EMC or test the separate survival analysis in the primary cohort. No change to treatment or patient diagnosis follows.

## Side-by-side test

The [original Figure S6](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s008.png) labels panel B as GSE6481 with 147 samples. Methods and Results describe 19 EMC and 128 other chondrosarcomas. The x-axis labels give 19 and **59**. The 78 plotted dots per gene and the printed statistics agree with the smaller counts. The deposited series has 105 samples.

| Gene | Published log₂ difference | Reconstructed | Published P | Reconstructed P | Largest vertical difference in original pixels |
|---|---:|---:|---:|---:|---:|
| PXN | −0.52 | −0.522462 | 0.061 | 0.060912 | 0.1472 or less |
| TYMS | −0.44 | −0.435437 | 0.085 | 0.084924 | 0.0196 or less |
| H1FX | +0.64 | +0.636272 | 0.001 | 0.000908 | 0.0945 or less |

![Expression levels ranked separately by gene and group. All 234 figure heights match the public values within 0.15 pixel.](overlay.png)

[Exact results](results.csv) · [All heights and errors](comparison.csv) · [105 GEO arrays and source diagnoses](arrays_B.csv) · [Alternative tests](alternatives.csv)

## What identifies the samples?

1. **Two sources for the diagnoses.** [GSE6481](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6481) identifies GSM149115–GSM149133 as myxoid liposarcoma. The [original study](https://www.nature.com/articles/3800794#MOESM263) by Nakayama et al., [Supplementary Data 1](https://static-content.springer.com/esm/art%3A10.1038%2Fmodpathol.3800794/MediaObjects/41379_2007_BF3800794_MOESM263_ESM.xls), calls the corresponding NCCS017–NCCS035 “Myxoid/round cell liposarcoma”. The two annotations agree for all 105 study IDs after four explicit spelling or terminology mappings in [prepare.py](prepare.py). These are records of one cohort, without independent pathology review.
2. **A bounded search.** Fix those 19 cases. Of ten selections of intact diagnoses totaling 59 others, one reproduced the three differences and three P values to print precision. It contained synovial sarcoma (16), dedifferentiated liposarcoma (15), myxofibrosarcoma (15), leiomyosarcoma (6), fibrosarcoma (4) and well-differentiated liposarcoma (3). Outside the plot were malignant fibrous histiocytoma (21), malignant peripheral nerve sheath tumor (3) and lipoma (3). The 59 correspond exactly to remaining labels containing the string “sarcoma”. That pattern was recognized retrospectively. The authors' selection process is unknown.
3. **A challenge without fixing the cases.** Across all 36 intact-diagnosis partitions into groups of 19, 59 and 27 omitted, the same one matched all six printed numbers. The next best matched two. A second extraction using the GEO series matrix confirmed the signals in the family SOFT file for every selected probe and array.
4. **A challenge without using diagnosis labels at all.** An AI reader without the expression data measured the [dot centers](points.csv) from the original 3000 × 5100 PNG. For each of 105 arrays, each of its three expressions had to fall within one vertical pixel of some dot for that gene in the proposed group. Only 19 arrays could fit the EMC column. There were 60 candidates for the other column. Trying each possible omission and requiring a one-to-one match after sorting within each gene left **one set of 59**. The selected sets are exactly the ones above. The largest absolute discrepancy across all 234 sorted heights was 0.1472 pixel or less. This is conditional on the stated processing, one dot per distinct array and the same group membership across genes. The unlabeled dots do not link individual samples between genes.

**Could the significant H1FX result be driving the match?** Repeating the same selection with just PXN and TYMS dot heights again left exactly one set per group. Of 62 candidate comparison arrays, just one selection of 59 worked. The resulting samples reproduce all 78 H1FX heights to within 0.095 pixel without using H1FX heights for that selection. This is a sensitivity check and the H1FX result was already known.

This was a retrospective test with published values known. See the [working plan](plan.txt). The one-pixel test is a sensitivity check chosen during analysis. It is not a confidence interval. The three P values test expression differences, not the probability of a dataset match.

## How to reproduce the numbers

- Use all platform probe sets mapped to Entrez IDs 5829 (PXN), 7298 (TYMS) and 8971 (H1FX). For GSE6481 (GPL96), average 201087_at with 211823_s_at for PXN and 202589_at with 217684_at for TYMS. Use 204805_s_at for H1FX. These are the deposited, scaled GCOS signals. Take log₂(1 + mean signal) per gene per array. Subtract the comparison mean from the case mean on this scale. Apply a two-sided Wilcoxon rank-sum test with normal approximation, continuity and tie correction. Case U values are 399, 412 and 846. The paper specifies the test. The probe processing and implementation are reconstructed.
- The [earlier single-probe check](../2026-12-17-emc-sunitinib/risksets/README.md) did not reproduce all three results. Averaging after log transformation gives PXN −1.06 and TYMS +0.05. Omitting the offset gives PXN −0.53. Using all 86 other arrays gives PXN −0.60 with P = 0.008. These alternatives fail joint agreement. A rounded H1FX result alone would have been inadequate.
- A separate reader calibrated panel A using [GSE24369](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE24369). Average the two PXN probe sets 7967002 and 7967021 on the deposited RMA log₂ scale. TYMS and H1FX each have one set (8019842 and 8090555). Compare [six EMC-labeled arrays and the other 36](arrays_A.csv), including two pooled skeletal muscle RNA samples in the latter. All 126 heights agree within 0.08 pixel, and the exact two-sided rank tests and mean differences reproduce every printed pair. An exact panel A replay tests the method. It cannot establish the identities in panel B.
- The [image extraction](digitize_s6.py) fits overlapping markers independently of the GEO signals. See [calibration and sensitivity](calibration.md) and [box and axis checks](checks.csv). Use the original signal ranks for statistical tests where raster resolution could obscure a tie. Figure measurements are derived from Chaiboonchoe et al., *Prognostic biomarkers for enhanced risk stratification in extraskeletal myxoid chondrosarcoma: a retrospective cohort study*, [Figure S6](https://doi.org/10.7717/peerj.21497/supp-8), [CC BY](https://creativecommons.org/licenses/by/4.0/). The overlay reorders the data and uses original graphics.

## What remains open?

This is AI-only verification with independent alternative checks. It identifies the public expression data compatible with the displayed results. It cannot establish the authors' actual code, a reason for the labels, intent or an undocumented later pathology revision. A search of GEO, the [BioProject](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1357027), [Figshare](https://doi.org/10.6084/m9.figshare.30385468) [metadata](datacite-receipt.json), public code indexes and linked correction metadata found no alternative sample key or correction accounting for this match. The search was bounded. The S6 legend's total of 25 external EMC tumors from the two GEO series loses support for 19 of them. Panel C and the primary cohort were outside this reproduction.

**Recommended action.** Prioritize a focused request for the array-to-diagnosis key, probe processing, code and counts behind panel B. If the mappings stand, correct the figure, external cohort totals, Results and Discussion, or replace the comparison using documented EMC and cartilaginous tumors. A new accession by itself would leave the matching plotted values unexplained. This warrants a targeted correction inquiry before any separate paper. It strengthens the existing **Major** finding `biomarkers-series` in the [decision review](../2026-12-21-emc-decisions/README.md). No additional error, report or audit is counted.

## Replay

Run from this directory with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. Use ordinary Python with assertions enabled. The first command is offline. Plotting uses Matplotlib 3.10.8.

```sh
python -B replay.py
python -B plot.py
```

For an independent source check, save the six files in [sources.csv](sources.csv) under the exact names in its first column in a separate directory. The file lists the public URLs and SHA-256 hashes. With Pillow 13.0.0 and xlrd 2.0.1 also installed, run the following command.

```sh
python -B prepare.py /path/to/sources
```

This checks the pinned versions, regenerates the probe extracts in memory, compares the separate matrix and histology sheet, and reruns the image measurement in a temporary directory. The published values in [replay.py](replay.py) were manually transcribed against the original figure and article XML. Use `prepare.py /path/to/sources --write` to regenerate the array files, `digitize_s6.py /path/to/sources/S6.png` to regenerate the image tables and `replay.py --write` for the derived tables.
