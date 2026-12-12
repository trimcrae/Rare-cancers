---
id: DOC-EMC-LUNG-DRUG
title: Pazopanib outcomes in a separate sarcoma series
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Distinguish the evidence for site, metastatic spread and treatment response.
scope: Public human data on biopsy location, metastasis and pazopanib response in sarcoma.
audience: [external reviewers, maintainers]
---

# Does the pattern track pazopanib outcomes in a different sarcoma study?

**The main ten-gene pattern showed little separation. A broader secondary list deserves a separate test.** The study contains 23 tumors from people treated with pazopanib. None is labeled extraskeletal myxoid chondrosarcoma (EMC). The study cannot tell whether the broader result applies to EMC or identifies people who benefit specifically from pazopanib.

## What counted as a response?

[Yamada and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC8063340/) counted patients as responders if they went at least six months without progression **or** had a maximum change in tumor size of zero percent or less. This includes some people without measurable shrinkage. The paper reports three partial responses among 18 evaluable for tumor size. We use the authors' supplied categories throughout.

Of 39 treated patients, 23 had RNA of sufficient quantity and quality for analysis. That retained 13 of 16 responders and 10 of 23 nonresponders. Unequal inclusion could bias the results. The [corrected Table I](https://pmc.ncbi.nlm.nih.gov/articles/PMC8358600/) also shows better starting performance status in responders. There was no comparison group receiving a different treatment. Disease growth rate, diagnosis, tissue composition and other differences can therefore account for an association. Original tumor sites were reported in aggregate. I found no case-level biopsy-site and sampling-time information sufficient to test those explanations or establish pretreatment sampling.

## How often did the responder score higher?

Each of 13 responder samples was compared with each of 10 nonresponder samples. Ties count half. The same patients appear in multiple pairs. These are 23 observations, not 130 independent tests. The lists come from the [2019 EMC trial supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf). The ranks are exploratory scores constructed for this analysis.

| List | Genes scored | Higher scores among 130 pairs | Fraction |
|---|---:|---:|---:|
| Primary, Figure 2C signaling genes | 10/10 | 73 wins, 1 tie | 56.5% |
| Secondary, Table 2-1 broad | 193/200 | 116 | 89.2% |
| Secondary, broad excluding normal lung peaks | 152/159 | 111 | 85.4% |
| Secondary, Table 2-4 blood vessel formation | 52/52 | 64 | 49.2% |
| Secondary, Table 2-7 partial response vs progression gene list | 163/200 | 70 | 53.8% |

The primary fraction ranged from 51.3% to 60.4% when omitting one sample and 50.0% to 65.0% when omitting one gene. The broader lists overlap and reuse the same patients. They cannot count as separate replications. Table 2-7 describes where that list came from. Its score here still uses the supplied responder groups.

## Checks and discrepancies

- Only four exact GEO diagnosis labels occur in both groups, permitting a total of nine within-diagnosis pairs. The primary panel favored responders in five, both broad panels in all nine. The comparisons are tiny and reuse the full set of ranks.
- Additional checks followed inspection of the results. The [GEO records](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156344) list four myxoid liposarcomas plus one myxofibrosarcoma (NR-05). Corrected Table I lists five myxoid liposarcomas. We retained the original labels. Omitting NR-05 gave 104/117 for the broad list. Omitting each exact histology in turn gave 87.5% to 93.2% for that list.
- The raw file names contain four apparent slide identifiers. These are proxies for possible technical grouping. All four contain samples from both response groups. Counting only pairs within the same identifier gave 16/31 for the primary panel and 30/31 for the broad list. Omitting each identifier in turn gave 42.4% to 74.1% and 78.6% to 94.4% respectively. Such checks cannot rule out technical bias.

## Is the association specific to these genes?

![Individual scores and number of signals above background](quality.png)

**Measurement quality is a serious alternative explanation.** The manufacturer’s raw files show that a responder had fewer noncontrol spots clearly above background in 107/130 comparisons. This single feature alone almost separated the groups as well as the broad score. It could reflect array performance, specimen handling, RNA quality or genuine biology. The study says tumor cells were macrodissected, meaning selected from tissue before extraction. No independent tumor purity measure is available here.

| Check using the same 23 tumors | Broad | Broad excluding lung peaks | Figure 2C |
|---|---:|---:|---:|
| Original comparisons favoring responders | 89.2% | 85.4% | 56.5% |
| Retain probes detected in at least half the tumors | 78.5% | 73.8% | 56.5% |
| Retain probes detected in at least 80% | 72.3% | 69.2% | 56.5% |
| Remove linear association with ranked number of detected spots | 80.0% | 73.1% | 52.3% |
| Remove linear association with ranked median net signal | 77.7% | 72.3% | 53.1% |
| Remove leading background expression component | 75.4% | 72.3% | 60.8% |

Each row changes one thing. The broad list retains 152 genes at the 80% threshold, including 25 of the original 43 negative genes. Several checks weaken the apparent association. None establishes how much is technical. The numbers describe repeated pair comparisons and are unsuitable for estimating patient classification accuracy.

* **Other gene lists.** Of 5,000 matched panels, 49 scored at least as highly as the broad list and 1,361 matched or exceeded Figure 2C. Of 5,000 reassignments of the signs on the same broad genes, six scored at least as highly. These controls do not reproduce gene selection or dependence among genes.
* **Different allocations of outcomes.** Only 1 of 108 reassignments within diagnosis and 5 of 17,640 within slide gave at least as many broad wins. Requiring both diagnosis and slide to match left just three pairs, with only six allocations. These are descriptive conditional benchmarks. The grouping checks overlap and cannot eliminate selection bias or unmeasured differences.
* **Cell lines.** The same source also has 16 separate sarcoma lines, four labeled sensitive and 12 resistant. The broad list gave only 23/48 favorable comparisons. Figure 2C gave 80.2% with half credit for ties. Only four sensitive lines and a mix of sarcoma types limit the interpretation. Cell lines lack a patient's blood vessels and immune environment. The patient endpoint and a laboratory sensitivity label test different questions.

## Reproduction

Run `python evaluate.py` in this directory with Python 3.12, pandas 2.2.3 and NumPy 2.3.5 as tested. Add `--xlsx` and openpyxl 3.1.5 for the workbook check. Keep the parent project's `inputs/*signs.csv` and `results/mapping.csv` in the neighboring directories. The script downloads the [GEO family SOFT file](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE156nnn/GSE156344/soft/GSE156344_family.soft.gz) and optionally the [processed workbook](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE156nnn/GSE156344/suppl/GSE156344_Processed_data_file.xlsx) to a temporary directory as `soft` and `tissue.xlsx`. Set GEO_CACHE to an existing directory to keep or reuse the downloads. SHA-256 digests are pinned in the code.

All 23 preserved tumor samples were linked by sample code, with the GEO title and tissue labels agreeing. We excluded all 16 cell lines from this patient comparison. No group mean, p value, fold change or regulation column from the workbook was used. We matched noncontrol GPL21185 probes by unique probe ID and exact gene symbol. There were 488 eligible probes for 326 distinct genes across all lists, with no missing values. Every eligible probe matched the workbook's F58341 sheet in symbol. The largest numerical discrepancy was below 0.0000005, and all scores agreed exactly. Desktop spreadsheet software is unnecessary.

Take the median of processed probe values within each gene and sample. Rank each gene across tumors from low to high, average ties and divide by the number of tumors. For each sample average the positive ranks and subtract the mean negative rank if applicable. Comparisons treat score differences rounding to zero at 12 decimals as ties. Within-group comparisons retain full-cohort ranks. Omission checks rerank retained samples. The lung exclusion removes the 41 exact symbols with a unique GTEx lung maximum. Genes without a unique GTEx match remain eligible for the array analysis.

The [design](design.md) was recorded locally after inspecting study metadata and before scoring. See [panel totals](summary.csv), [sample scores](cases.csv), [exact diagnosis comparisons](shared.csv), [primary omission checks](deletions.csv), [probe coverage](probes.csv), [gene mapping](mapping.csv), [technical groups](slide.csv) and [additional omission checks](exploratory.csv). No clinical decision should be based on these results.


For all follow-up checks run `python -B evaluate.py --xlsx --challenge --raw`. The default action compares against the committed CSVs. The optional `--write` flag regenerates outputs. Raw inputs total about 180 MB in addition to the study workbook and SOFT file. [Decisions](../decisions.md) give the timing of these additional checks. The literature provides no untreated arm against which to test a drug-specific interaction in this cohort.

1. [Matched controls](controls.csv) use 34,403 other nonempty gene symbols with complete measurements. Match ten bins of mean and ten of standard deviation crossed as in the parent analysis, excluding all trial symbols. Preserve sign counts in each bin, with no duplicate genes. Shuffle signs separately within each panel with both signs. The first principal component of centered sample ranks over the background genes explains 26.2% of their total variation. Remove its projection from each fixed score before repeating comparisons. This is a sensitivity check, with potential to remove relevant biology too.
2. [Stratified totals](stratified.csv) keep the original sample scores fixed. Count all pairs within each relevant stratum, pooling over strata. Enumerate label allocations with the number of responders fixed in each stratum. A stratum with only one outcome gives no pairs.
3. [Cell line comparisons](cell_lines.csv) use the GEO source labels, the same probe mapping and the same calculation ranked separately within the 16 lines. Cell lines contribute no patient observations.
4. [Array files and hashes](raw_sources.csv) come from the 23 GEO tissue records. [Quality checks](quality.csv) compare ranked manufacturer metrics against panel ranks. For each metric separately, subtract the fitted linear relationship of panel score with metric rank before recounting pairs. [Detection checks](detected.csv) require a strict majority of a probe's noncontrol spots marked well above background per array before counting that array as detected. Retain probes meeting the indicated proportion of arrays, then repeat the original calculation on processed values. These use the same people and measure the robustness of the result to weak signals. The chart shows points for individuals without estimated intervals.
