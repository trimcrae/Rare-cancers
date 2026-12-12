---
id: DOC-EMC-DFSP-BASELINE
title: Can another pazopanib trial test the ten-gene panel?
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Check the available measurements, outcome linkage and paired sampling in GSE150787.
scope: Public baseline expression data from dermatofibrosarcoma protuberans.
audience: [external reviewers, maintainers]
---

# Another sarcoma trial has all ten genes but lacks linked outcomes in GEO

**The public deposit cannot test whether the panel predicts response or changes during treatment.** [GSE150787](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE150787) covers dermatofibrosarcoma protuberans (DFSP), a different sarcoma treated in this trial with pazopanib. It supplies all 200 measurements for the ten genes in [the EMC trial's Supplementary Figure 2C](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf) across 20 baseline tumors. We calculated the [baseline scores](baseline.csv) to allow a future comparison if outcome labels become available. They have no established clinical interpretation.

## What the files actually contain

- The [DFSP paper](https://pubmed.ncbi.nlm.nih.gov/32956651/) reports 23 participants and distinguishes the primary six-month or surgery endpoint from best RECIST response. Neither aggregate count can assign outcomes to the 20 public samples.
- GEO describes 302 genes at baseline and during treatment. Its [workbook](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE150nnn/GSE150787/suppl/GSE150787_data_sheets.xlsx) labels the normalized sheet **Baseline samples**. It has 296 measurement rows and 295 distinct trimmed row labels. ABL1 appears twice. Every panel symbol appears once. The other sheet contains the same participant codes in unnormalized form. Treating the two sheets as paired time points would manufacture a treatment comparison.
- The [series matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE150nnn/GSE150787/matrix/GSE150787_series_matrix.txt.gz) maps the columns to 20 distinct patient titles and sample accessions. Its sample descriptions give no individual response or later time point. The [trial registry](https://clinicaltrials.gov/study/NCT01059656) returned no results section on 12 December 2026. Access attempts for the complete article and supplements were unsuccessful, including the [HAL copy](https://amu.hal.science/hal-03623658v1). A Europe PMC query for GSE150787 yielded no records on the same date. A link outside GEO remains possible.

## Reproduction and next decision

Run `python replay.py` from this folder using Python 3.12 with openpyxl 3.1.5. It checks both GEO file hashes and compares all 20 results. For offline use, pass `--cache DIR` with both original files. The [analysis choices](design.md) were written before inspecting measurements and individual sample metadata. This was an exploratory internal plan.

Use the authors' normalized copy-number ratios relative to PPIA, multiplied by 1,000 and averaged by the authors over duplicate measurements. Retain the exact ten [input symbols](../inputs/figure_signs.csv), including VEGFA itself. Rank each gene across all 20 baseline samples from low to high, averaging ties. Divide by 20 and average the ten ranks per participant. The observed range is 0.275–0.855. These relative scores cannot be compared numerically across cohorts.

Reopen the response analysis if investigators provide an independently verified mapping of the GEO sample codes to a defined clinical endpoint. Reopen the paired analysis if they supply linked on-treatment measurements. Either analysis would address transfer to DFSP. EMC-specific validation would still require EMC patients.
