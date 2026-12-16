---
id: DOC-EMC-SYSTEMATIC-BIOMARKERS-20261216
title: Which risk group had worse survival in the 12-person biomarker study?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Recheck the clinical results of a retrospective EMC prognostic study against the published data.
scope: Chaiboonchoe et al., PeerJ 2026, including all nine supplements and the named external cohorts.
audience: [external reviewers, maintainers]
---

# Which risk group had worse survival?

**Four of the five deaths appear in the higher-score half of [Figure S3C](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s005.png). [Figure 3B](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-g003.jpg) labels the worse curve low risk.** The published score applied to the supplied expression data reproduces the two halves in S3C. Both reported survival comparisons reproduce numerically. Their p-values cannot tell readers which label goes with which curve.

[Chaiboonchoe et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374579/) warn that the model is severely overfitted. That warning stands. These data should not guide an individual's prognosis, treatment or monitoring. The [checks](checks.csv) cover the primary cohort, model, figures, statistical tables and external comparisons. The [plan](plan.txt) selected this report by title and design. A [previous source review](../../../literature/emc-census-2026-09-12/peerj2026-source-audit.json) had already flagged possible discrepancies. This is a new AI reanalysis, without human adjudication or a blinded discovery claim.

## What the survival plots let us test

Twelve of 22 patients entered the analysis. Seven specimens failed quality checks, one was removed as an outlier, one patient died of an unrelated cause and one lacked a prognostic record. Table 1 calls all six poor-prognosis cases deaths shortly after spread. Its last rows give only five deaths in the whole cohort. Results allow progression **or** death. That broader definition can accommodate the display, where the six people observed for less than eight years include three deaths and three censored observations. The other two deaths appear beyond eight years. A short observed follow-up cannot establish whether a person would survive eight years.

We read the chronological order of the dots and status strips from S3C. Code checks pixel locations against the downloaded figure. The ordering is stable to shifts of two vertical pixels in either direction. For each death, we counted everyone still at risk, including the person dying. No two deaths appear tied.

| At successive deaths | First | Second | Third | Fourth | Fifth | Deaths in group | Two-sided log-rank p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Everyone at risk | 12 | 11 | 10 | 5 | 4 | 5 | |
| Poor clinical prognosis | 6 | 5 | 4 | 0 | 0 | 3 | 0.05543 |
| Higher molecular score | 6 | 5 | 4 | 1 | 0 | 4 | 0.00986 |
| EWSR1 negative, from [Fig. 1D](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-g001.jpg) | 4 | 3 | 3 | 2 | 2 | 2 | 0.85463 |

For the molecular split, the last person still at risk in the higher half dies at the fourth event. Survival then reaches zero. In the other half one death among four still under observation at the fifth event leaves survival at 75%. These are the two curve shapes in Figure 3B with labels interchanged relative to S3C. Swapping labels changes the sign of the log-rank contrast and leaves its squared statistic unchanged. Figures 1D and 3A serve as checks on the time ordering. The clinical groups were defined using outcomes, limiting interpretation of their separation.

**Challenge to the label interpretation.** We matched the 12 public expression columns in [Data S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s009.xlsx) to the labels in S3C. We used weights of 1.16 for PXN, 1.58 for H1FX and 1.0 for TYMS, first on standardized expression, then on unscaled log values. The halves agree in both calculations and at all corners of the rounding ranges. All pairwise score differences are linear in the weights, so agreement at every corner protects the ranking throughout this range. Two pairs within the lower half change order relative to S3C. A different fitted score or preprocessing could explain that detail. The precise reversal mechanism remains unknown.

**Perfect discrimination needs clarification.** Under conventional survival concordance, each earlier death is compared with people observed longer. The five risk sets yield 11 + 10 + 9 + 4 + 3 = 37 comparisons. The earliest death has two higher scores still at risk. Both the plotted ordering and the recomputed scores give 35/37 concordant pairs, about 0.946. This is conditional on a shared model, ordinary unweighted concordance and the displayed event order. It cannot replace the authors' reported 1.00 or their bootstrap calculation. Subtracting their optimism estimate of 0.9013 from 1 does round to their 0.10. The distinction has no bearing on their warning against clinical use.

## What else changes a reader's interpretation?

* **Clinical estimates.** [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s001.docx) omits sex among ten variables named in Methods. The metastasis interval starts at 1.71 but p is 0.179. A confidence interval formed by inverting the same two-sided test would disagree with that p-value. The estimation method for sparse groups, different tests or convergence could matter. Margin status and all seven standard models agree at the 0.05 threshold.
* **Gene labels.** [Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s002.docx) places PXDN third and PXN sixth by hazard ratio. The top-five sentence substitutes PXN. The selected model itself uses PXN. Only COL16A1 has a listed ratio below one. A separate reference to COL12A1 could concern an unlisted result. The workbook lacks survival columns and four exact symbols. Its 9,500 genes fall 409 short of the reported analysis count. Different filters or aliases remain possible.
* **Pathways.** [Figure 2B](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-g002.jpg) reports p below 0.005 for both TNF signaling through NF-κB and allograft rejection. [Figure S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s004.pdf) prints 0.75 and 0.9. The larger circles alongside these large values conflict with the legend that assigns larger circles to smaller p-values. Reordered labels could explain this. Neither figure settles the adjusted significance.
* **Immune results.** Figure 3C shows higher estimated B cells for low risk. [Figure S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s006.pdf) puts the higher TIMER box under High. The horizontal order changes across figures. Both B-cell scales are near 0.09, withdrawing the earlier suggestion of a tenfold difference. S4 shows 33 numerical p-values in 36 cells. None survives Benjamini–Hochberg correction across 33, or across 36 if the text's MCP-counter value of 0.006 is added and the two remaining blanks set conservatively to one. The actual full computation remains unverified. The [two stained tumors](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-g004.jpg) cannot validate between-patient associations. H1FX protein was undetected in both.
* **External comparisons.** [Figure S6B](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s008.png) labels 19 plus 59 samples under a heading of 147. Methods gives 19 plus 128. [GSE6481](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6481) has 105 samples, no EMC label and 19 myxoid liposarcomas. This [known mismatch](../../../autonomy/fresh-discovery-2026-10-04-round2/h1fx/RESULTS.txt) leaves the stated H1FX comparison and the total of 31 external EMC cases unsupported. The source of the plot is unknown. No external cohort provided a survival validation.

### A reproducible comparator correction

[Figure S6A](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s008.png) describes six EMC tumors versus 36 other sarcomas. [GSE24369](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE24369) includes **two skeletal muscle RNA pools** among those 36. The other 34 comprise 17 low-grade fibromyxoid sarcomas, six myxofibrosarcomas, six desmoid samples and five solitary fibrous tumors. Calling all 36 other samples is safer. We used the [committed array extraction](../../../autonomy/fresh-discovery-2026-10-04-round2/h1fx/expression-results.json), averaging the two PXN probes. The mean difference on the log2 scale and exact two-sided rank-sum p-values reproduce all three published results at the printed precision.

| Marker | All 36, difference | p | Excluding the two pools, difference | p |
|---|---:|---:|---:|---:|
| PXN | −0.020 | 0.793 | +0.001 | 0.618 |
| TYMS | +0.017 | 0.739 | −0.120 | 0.566 |
| H1FX | −0.263 | 0.129 | −0.270 | 0.127 |

The comparison labels matter even though all six tests remain nonsignificant. This sensitivity analysis neither verifies equivalence nor establishes independence of donors across datasets.

## Coverage, reproduction and decision

The [source log](sources.json) covers Dec 16 retrieval of publication XML, all main figures, Table 1 and all nine supplements with hash checks. No linked correction appeared in PubMed or Crossref updates, and Europe PMC returned only the study for the recorded query. The publisher HTML and PDF returned 403. No assumption of complete notice coverage. The two GEO inventories reuse public October extractions, including all 105 labels and all 42 array samples respectively. The six MI-ONCOSEQ cases were compared for expression only in the paper. Its exact data transfer is unavailable here. Raw sequencing cannot independently supply missing event coding.

Run `python -B check.py` for offline arithmetic. For `python -B check.py ../raw`, use Python 3.10+, Pillow, openpyxl, python-docx and SciPy. Name downloads by receipt key and copy the two repository snapshots identified in the log under their filenames. The script validates source bytes, tables, score sensitivity, plotted events and array comparisons. Other figure labels were read directly by AI. No patient files are redistributed.

**Shelve a standalone biomarker paper.** Carry these candidate corrections into the review. Before promotion, verify labels and event ordering independently with human readers, check all background references, and resolve the original score, event coding, preprocessing, fitted model, external sample roster and unrounded statistical outputs if published. This section establishes conflicts in the displayed evidence. It does not establish their causes.

## Independent checks and a conditional statistical question

A [second AI reading and implementation](receipt.txt) independently reproduced the event order, the two group comparisons and the 35/37 result. [Reproduction code](crosscheck.py) accepts the archive as its optional argument. Both the score ranking and the risk table support the label concern. Neither establishes whether the main figure or another underlying artifact needs revision.

**How was the correction for overfitting calculated?** A model usually looks better on the observations it was fitted to. The authors report a difference of 0.9013 on a scale normally between zero and one. The subtraction from 1.00 is correct. A statistical check raises a separate implementation question. In ordinary resampling with replacement, each sample reuses many of the original people. A pair of patients scored in the same order by the same model contributes to both calculations, limiting the average difference.

Under the [specified assumptions and derivation](optimism.txt), the expected difference cannot exceed 0.7712. The observed average over 1,000 independent draws would be highly unusual on that interpretation. The bound applies to an expectation. It is neither a limit on every sample nor a replacement estimate. A change in the orientation of risk, evaluation on omitted patients, selective refitting, differing predictions, or a statistic on another scale such as Somers’ D could invalidate the comparison. No particular implementation is established. Obtain the code, scoring convention and fit exclusions and have a statistician review this before citing it. [Exact subset calculation](optimism.py) and [independent dynamic enumeration](bound_check.py) agree. The latter takes the original archive as its argument.
