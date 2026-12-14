---
id: DOC-EMC-IMMUNOSARC-CORRELATIVES
title: How many IMMUNOSARC participants with EMC contributed both tumor and blood measurements?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Locate pathology labels in the trial supplements and bound how much evidence comes from the same people.
scope: Initial soft tissue cohort of IMMUNOSARC and the combined molecular score in its 2024 correlative report.
audience: [external reviewers, maintainers]
---

# How many participants with EMC contributed both measurements?

**At least two of the original four, possibly three.** In the 2024 IMMUNOSARC report, three people with extraskeletal myxoid chondrosarcoma (EMC) had tumor measurements at baseline and week 13. Three had blood measurements at both times. If these were different subsets of four people, two still had to appear in both. One or more of those with both measurements had metastatic disease. The organ involved is unspecified.

An earlier graphic also labels two individual EMC tumor samples. Neither report connects a sample to the person whose tumors partially shrank. A separate check of the 2024 graph found a tenfold difference in a published P value for a comparison across all included sarcoma types.

## Evidence of overlap

- [Martin-Broto et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/), [2020 supplement, methods pp. 1, 3 and 5 and figure on p. 12](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561supp001.pdf). Of 16 phase Ib entrants, three had bone sarcomas, including one chondrosarcoma listed separately from EMC. The four EMC cases entered phase II (52 entrants). The initial soft tissue total was 13 + 52 = 65. The protocol required baseline and week 13 biopsies. Availability of both specimens cannot be assumed from that requirement.
- [Moura et al., repository manuscript](https://iris.unito.it/bitstream/2318/2019431/1/ccr-24-1782.pdf), printed pp. 8–12 and 16–17, Table 1 on PDF p. 45 and [Supplementary Figure S1](https://ndownloader.figshare.com/files/50517486). Recruitment counts of 16 and 52, all nine soft tissue diagnosis totals and the explicit reference to the earlier clinical report support reuse of the same cohort. There were 64 baseline and 34 paired tumor profiles, 59 baseline and 35 paired plasma profiles, and separately 42 baseline and 22 week 13 blocks for immunophenotyping. Each of the first two paired groups contained three EMC cases and just one locally advanced, nonmetastatic participant of any diagnosis. Thus at least one EMC with both assays had metastases. No case-level fusion, biopsy site or lesion measurement was linked.
- The [prior clinical chart analysis](../../2026-12-14-emc-lung-growth/mixed/README.md) found all four EMC bars extending beyond 11 months without an earlier progression or death, with one reported partial response. Under common membership, the people with repeated samples must come from those four. The single responder could have been absent from either paired group. A six-month assessment, partial response and change in a specific lung lesion answer different questions. Exclude the [later EMC expansion](../../2026-12-14-emc-lung-growth/membership/README.md) from these counts despite the shared trial number.

## Two traces of EMC in the 2020 supplement

The 2020 supplement reports sufficient tissue for the baseline gene panel in 28 of 65 samples. **Supplementary Figure 1 has EMC in columns 10 and 22, counting from one at left.** The first falls in expression group 1, orange for overall survival below the median. The second falls in group 2, blue for above. Supplementary Methods define this split at 17.4 months. How censoring was handled for the color labels is unclear. These colors cannot establish a death date or a verified survival duration. Gene selection used survival in the same study, limiting prognostic interpretation.

If these were two distinct people among the same four, at least one must be among the three with repeated tumor profiles in the later paper. Even the earlier **28 usable** and later **64 baseline** tumor samples need separate definitions. The earlier paper describes 65 collected. The public record does not settle assay reruns, eligibility for specific analyses or specimen identity. No additional EMC patients should be counted.

## What the score comparisons can tell us

In the [2024 manuscript, Figure 4, PDF p. 42](https://iris.unito.it/bitstream/2318/2019431/1/ccr-24-1782.pdf#page=42), sums at time zero are 23 in all three panels for changes over time (A–C) and 57 in the three panels for scores calculated at baseline (D–F). Panel C splits 16 and seven people, panel F splits 42 and 15. None labels individual diagnoses.

1. Use the counts of people in each of the nine diagnostic groups from Table 1. For a group of *n* people with *a* paired tumor profiles and *b* paired plasma profiles, at least max(0, a + b − n) and at most min(a, b) could have both. Summing across groups gives **14 to 31** across diagnoses using these margins alone. Up to 28 could be non-EMC. If all participants with both measurements were scored, the 23 would have to include two or three with EMC. If further exclusions applied, even zero is compatible with those diagnosis margins. No diagnosis key to the curves was verified.
2. At least **15 of the 23** must also be among the 57 baseline scores if both groups came from 65 people. If both combined scores required an observed baseline blood sample, at least **21 of the 23** recur because only 59 people had one. The 64 and 59 baseline sample sets imply at least 58 shared people if they are unique within each assay. The 57 analyzed therefore need at least one further exclusion or a difference in counting. Published sample totals alone cannot identify why.
3. The Methods on printed p. 13 describe choosing marker cutoffs with MAXSTAT, assigning points according to the direction of the Cox coefficients and then optimizing the split for each final score, again with MAXSTAT. Figure 4 labels show the higher group starting at 5, 4 and 10 points for the dynamic gene, protein and combined scores, respectively, versus 4, 7 and 13 at baseline. The combined score thus changes its threshold as well as its input. The changes of individual markers were selected in these data and the outcome-informed cutoffs were derived in the same study. The legend says “MAXSTAR.” The exact optimization calls and any correction for trying multiple thresholds were unavailable.

4. PFS was measured from treatment start. Availability of repeat samples depends in part on remaining on study until week 13. The authors acknowledge possible loss of early progressors and the absence of external validation on printed p. 28. Histology was omitted from the bioinformatics analysis. Treat the score as exploratory. This single-arm comparison cannot establish who benefits from treatment.

## A discrepancy in the mixed cohort

For the dynamic combined score the [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/39283727/) and [Crossref abstract](https://api.crossref.org/works/10.1158/1078-0432.CCR-24-1782) give median progression-free survival of 4.1 versus 17 months and **P = 0.014**. The repository manuscript prints the same abstract value. The Results on printed p. 21 give **P = 0.001** for those medians. The separate hazard ratio test has P = 0.003. Figure 4C gives **P = 0.0014**.

The [graph reconstruction](check.py) gives a two-sided unadjusted log-rank P of **0.00137**, matching the figure and Results at their displayed precision. The printed abstract value is ten times the plotted value. Both are below 0.05. The reconstruction reproduces an ordinary unadjusted comparison after fixing the displayed split. It cannot tell whether the abstract refers to a selection-adjusted statistic, a different test or a typographical error. The observed separation does not establish predictive performance on new patients. It has no bearing on an EMC-specific response rate.

Read the jumps in order and the small plus marks as right censoring, without inferring exact dates. The low and high score risk sets at months 0, 6, 12 and 18 are (16, 7), (6, 6), (1, 4) and (0, 1). An apparent double event in the lower score group is treated as tied. With a and b at risk, n = a + b and d events, use expected lower-group events da/n and variance dab(n−d)/(n²(n−1)) for n greater than one. Compare the summed observed minus expected events with its standard error. Splitting the double drop gives 0.00138. Moving the first higher-score event one step earlier or later gives 0.00163 or 0.00123. These checks cannot recover hidden ties or substitute for the raw analysis.

## Verification and decision

Run `python check.py` offline for the counts and log-rank arithmetic, adding `--scipy` for a second implementation. With archived originals named by [receipt keys](sources.json), use `python check.py DIRECTORY --scipy` with PyMuPDF and Pillow to check the hashes, text, heatmap colors and plotted event positions. The university PDF has a generated cover page. Hashes may differ on a new request. No patient-level data were accessed. Graphics and source readings are AI-assisted and require independent human review.

We evaluated Figures 1–6 and Table 1 of the repository version, and all nine associated Figshare supplements. The four supplementary tables concern biomarkers. The five figures cover sampling and pooled or laboratory results. No further case key was identified. The 2020 trial and supplement supply the earlier profile and clinical counts. [ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT03277924) showed no results in the checked record. The [publisher](https://doi.org/10.1158/1078-0432.CCR-24-1782) was inaccessible and the [Spanish repository](https://digital.csic.es/handle/10261/387103) listed a restricted file. Forward citation retrieval is incomplete. No linked correction appeared in the retrieved PubMed record.

Retain the two labeled profiles and overlapping counts for the clinical retrieval study. Before any correction request, verify the final typeset Figure 4C, text and analysis populations, including whether the 23 are all the paired complete cases. A diagnosis breakdown of the combined score groups could change the EMC interpretation. The authors' data statement limits access to the underlying observations. Do not pool the molecular analyses with enrollment or promote an EMC biomarker claim.
