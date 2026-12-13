---
id: DOC-EMC-IMMOTION150-20261213
title: How the EMC RNA lists behave in a randomized kidney cancer study
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Compare outcome ordering for published panels under three treatments.
scope: Exploratory reanalysis in renal cancer with no EMC participants or pazopanib arm.
audience: [external reviewers, collaborators]
---

# A vascular signal with sunitinib in kidney cancer

The broad EMC list separated responders from nonresponders poorly in both treatments targeting blood vessel growth. A smaller ten-gene panel did better with sunitinib. It also scored in the **opposite direction** with atezolizumab plus bevacizumab. The kidney trial's own six angiogenesis genes performed at least as well numerically with sunitinib.

This pattern is consistent with previously reported vascular biology in kidney cancer. It gives no basis for predicting benefit from pazopanib in EMC, choosing a drug or promoting a new biomarker.

## What the scores show

Each entry is the fraction of within-treatment responder versus nonresponder pairs where the responder had the higher pretreatment score. A value of 0.50 means no ordering advantage. A value of 0.76 describes **pair ordering** and says nothing directly about the chance of responding. The panel names refer to the [EMC trial supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf), except for the kidney control.

| List | Genes used | Atezolizumab | Atezolizumab + bevacizumab | Sunitinib |
|---|---:|---:|---:|---:|
| Table 2-1, broad, primary analysis | 199 | 0.341 | 0.536 | 0.549 |
| Broad, excluding normal lung peaks | 157 | 0.356 | 0.563 | 0.511 |
| Figure 2C, VEGF and Notch | 10 | 0.447 | 0.360 | 0.764 |
| Table 2-4, angiogenesis | 52 | 0.443 | 0.445 | 0.737 |
| Kidney trial angiogenesis genes | 6 | 0.447 | 0.396 | 0.784 |

- **Primary comparison.** The broad list's separation exceeded that for atezolizumab alone by 0.195 with the combination and 0.208 with sunitinib. The 95% bootstrap ranges were 0.009–0.382 and 0.021–0.394. Much of this difference arose because the atezolizumab-alone arm ordered responders *lower*. In both other arms the individual ranges include 0.50.
- **Strongest secondary finding.** Figure 2C gave 0.764 with sunitinib (0.645–0.872) and 0.360 with the combination (0.245–0.483). With every possible assignment of missing responses among people with RNA, the respective ranges are 0.661–0.789 and 0.352–0.379. This does not address the 42 participants without RNA.
- **Prior work.** The [original investigators](https://pmc.ncbi.nlm.nih.gov/articles/PMC6721896/) had already reported 46% versus 9% response for angiogenesis-high versus low sunitinib groups. Applying our rank method to their six genes gives 0.784. In a follow-up comparison, Figure 2C minus this control gave −0.020 (paired bootstrap −0.086 to 0.046). Removing the shared VEGFA and KDR genes leaves an eight-gene score of 0.737 with sunitinib. This is a benchmark using different normalization from the original paper.
- **Progression-free ordering.** Among comparable pairs, the ten-gene panel favored the person observed progression-free longer in 0.545, 0.532 and 0.658 of pairs respectively, in table order. The difference between sunitinib and atezolizumab alone was 0.113 (−0.004 to 0.237). For the broad list, both differences against atezolizumab also span zero. The progression-free comparison offers weaker evidence of differences between arms.

## Which patients are represented?

[IMmotion150](https://clinicaltrials.gov/study/NCT01984242) randomly assigned 305 people with advanced renal cancer. The [public iAtlas data](https://github.com/cBioPortal/datahub/tree/1da5c747e4fdb6125e46410e61842a786e134833/public/rcc_iatlas_immotion150_2018) link one pretreatment RNA sample per person for 263 people. Arm counts agree with the original [supplement](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41591-018-0053-3/MediaObjects/41591_2018_53_MOESM1_ESM.pdf), Figure 1 and Table 2. The source paper required specimens obtained less than 12 months before treatment. The public labels cannot establish the anatomical origin of each specimen.

| Treatment | Randomized | With RNA | Response | Stable or progressed | Unknown response | Progression-free events |
|---|---:|---:|---:|---:|---:|---:|
| Atezolizumab | 103 | 86 | 20 | 61 | 5 | 51 |
| Atezolizumab + bevacizumab | 101 | 88 | 28 | 56 | 4 | 58 |
| Sunitinib | 101 | 89 | 24 | 58 | 7 | 55 |

The RNA subset is selected. For example, Supplementary Table 1 gives 157/263 PD-L1 positive with RNA and 172/305 overall, leaving 15/42 positive among those without RNA by subtraction. Individual trial assignments for the omitted people are unavailable here. The files identify treatment via ICI_RX and NON_ICI_RX. They lack a separate randomization record for each participant. No adjustment for the trial's original randomization strata was attempted. Differences between rank measures cannot establish a causal biomarker-by-treatment interaction. Response frequency, case mix and censoring may differ.

## Methods and replay

The [analysis note](design.md) distinguishes choices made before scoring from the additional paired benchmark. This analysis is exploratory. No correction was made for testing multiple correlated panels and outcomes.

1. Use the [original inputs](../../2026-12-12-emc-lung/inputs/) and [GTEx mapping](../../2026-12-12-emc-lung/results/mapping.csv). Retain unique exact gene symbols with complete measurements. The broad analysis lacks FAM19A3. The lung-excluded set additionally omits 41 lung peaks and one gene without GTEx assignment. Rank each gene across all 263 samples before splitting by treatment or endpoint. Divide average ranks by 263. Subtract the negative mean from the positive mean, using only the positive mean for all-positive lists.
2. Match sample and patient identifiers exactly. Use deposited complete or partial response versus stable or progressive disease, excluding 16 missing labels. Use the recorded progression-free months and event status in all 263. The shorter time must end in an event. Exclude tied times and give half credit to tied scores. The harmonized file describes modified RECIST and follow-up from treatment start. Exact reviewer, death coding and cut date cannot be established from those labels. Treat these as deposited outcomes.
3. Resample participants within each arm 2,000 times with fixed scores. Report percentile ranges and paired differences. Each draw uses the same reference group for comparisons. Repeated pairs are dependent. The estimates do not reflect all sources of uncertainty.
4. From this folder run `python replay.py` with Python 3.12, pandas 2.2.3 and NumPy 2.3.5. About 126 MB are downloaded into temporary storage. Use `--cache DIR` for an existing persistent directory, `--pilot DIR` for another path to the parent study, or `--write DIR` to regenerate output elsewhere. The default verifies [flow](flow.csv), [coverage](coverage.csv), [all arm estimates](arms.csv), [between-arm contrasts](contrasts.csv) and [paired control differences](renal_benchmark.csv). See [sources](sources.json) for file hashes.
