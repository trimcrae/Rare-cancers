---
id: DOC-EMC-LUNG-METHODS
title: Data sources and computational replay
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Document the cohort definitions, formulae, exclusions and replay commands.
scope: Public human data on biopsy location, metastasis and pazopanib response in sarcoma.
audience: [external reviewers, maintainers]
---

# Data, definitions and replay

Read the [research summary](README.md) first. The [decision record](decisions.md) distinguishes questions chosen after seeing results from checks specified before scoring. The work is exploratory. Neither an external preregistration nor a search guaranteeing complete coverage is claimed.

## Original lists

* [Stacchiotti et al.](https://pubmed.ncbi.nlm.nih.gov/31331701/) and [supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf) provide three tables and a heatmap. The inputs retain exact symbols, published fold change directions and indicators for listed false discovery rate at most 0.05 where reported. Direction is relative to the first trial group, shrinkage in the main comparison and partial response in the comparison with progression. No gene weights were learned. The lists come from the same trial and overlap. The 52 genes are the angiogenesis entries marked in Table 2-4. The ten genes are all rows in Figure 2C. Eight of those also occur in the 52.
* Table 2-1 has 200 entries, of which 75 meet the reported false discovery threshold. The 74 present in both GTEx and MET500 give 273/319 in the other SARC samples. Table 2-7 reports a separate contrast within six of the same cases. [Figure values](figure/values.csv) and [labels](figure/labels.csv) are manual transcriptions checked visually. [Detailed scope and scale limitations](figure/README.md)
* [GTEx v8](https://gtexportal.org/home/downloads/adult-gtex/bulk_tissue_expression) supplies tissue medians. Use unique exact symbols and require a single highest median among 54 tissue categories for a lung peak. Map to MET500 by Ensembl identifier without version. The [mapping](results/mapping.csv) records omissions. Lung-enriched genes may also be expressed elsewhere. Removing all normal lung peaks does not remove all effects of tissue composition.

## Specimens and comparisons

1. [MET500 clinical and fusion tables](https://pmc-oa-opendata.s3.amazonaws.com/PMC5995337.1/NIHMS888166-supplement-Supplementary_Tables.pdf), [Davis report](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/), [specimen supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC5400622.1/oncotarget-08-21770-s002.docx), [Xena manifest](https://ucscpublic.xenahubs.net/download/MET500/geneExpression/M.meta.plus.txt) and [prior evidence index](../../EMC_EVIDENCE_INDEX.md) together support four donors with EWSR1::NR4A3 linked to the expression specimen. MO_1088 and MO_1381 are lung biopsies. MO_1180 and MO_1222 are soft tissue biopsies. The groups contain different people. MO_1023 had fusion evidence in different, archived tissue. Including this donor as a third lung biopsy gives 6/6 for the broad score and 3/6 for Figure 2C. The sixth published Michigan case MO_1582 has no match in this manifest. Earlier reanalyses may reuse these people.
2. Use one capture library per donor. The other 52 records have the Xena SARC label, excluding all five confirmed or possible EMC donors. This heterogeneous group includes an apparent kidney carcinoma. It is distinct from the stricter reference group used in earlier gene-specific work. Eleven lung and 29 soft tissue specimens form the location comparison. The other 12 contribute to ranks. Separate poly(A) analyses reuse donors. Avoid pooling library types.
3. Within each analysis population, divide a gene's average-tie rank across samples by the sample count. For each sample, average those values across genes with positive signs and subtract the mean for negative signs if present. The all-positive Figure 2C score is just the positive mean. These are dimensionless within-group scores. The charts show individual observations without estimated intervals. For comparison fractions give ties half credit, treating score differences within 1e-12 as ties in the core site analysis. The “other lung peaks” calculation subtracts only one negative gene and deserves little weight.
4. [Pilot calculation](pilot.py) and [subgroup checks](checks.py) use the supplied tc field split at 0.50 and the [manually linked diagnosis codes](inputs/diagnoses.csv) from MET500 Table 1. Excluding MO_1251, MO_1329, MO_1344, TP_2043 and MO_1525 as a sensitivity check for atypical diagnoses or thoracic sites gives 82.5% for the broad list. Within both tc strata it exceeds 82%. Subsetting retains the full 52-person ranks.
5. [Stratified analysis](results/strata.csv) uses 19 donors across the six codes with both sites. Weight codes equally. The broad mean was 0.767 (0.72–0.92 leaving out one code at a time). Of 1,512 ways to reassign biopsy labels within codes preserving site counts, 115 equaled or exceeded this mean. Counts for Table 2-4, Table 2-7 and Figure 2C were 576, 169 and 276. Most codes include a single lung specimen. The allocations assume exchangeability and cannot neutralize unobserved differences.
6. [Controls](controls.py) sample distinct genes outside all trial lists, matching ten mean-expression bins crossed with ten standard deviation bins among the 52. Preserve sign counts within each bin. With seed 20261212, [3 of 5,000 panels](results/panel_controls.csv) matched or exceeded the broad result, four after excluding lung peaks, 83 for Table 2-4, eight for Table 2-7 and 266 for Figure 2C. These benchmarks do not preserve coexpression or account for the selection of the question. They are not calibrated significance tests.
7. [Organ comparisons](results/organ_controls.csv) exclude the SARC, MISC and LUNG cohorts. Compare lung against other sites within each cancer cohort. For each eligible nonlung organ, compare with other nonlung organs only. Require ten records overall for the target site and equal weight for each cohort with both groups. Broad scores favored lung in 71.2% of comparisons averaged across 11 cohorts. Skin reached 72.2% over six, bone marrow 68.5% over seven. The sets and reference sites differ.
8. For [GSE110590](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110590) retain exact expression title matches with explicit metastatic sites. Exclude nine missing site labels, 14 labeled primary including a conflicting liver title, and one ovarian title with a duplicate RNA suffix in the matrix. Rank over retained metastases using unique symbols shared with the MET500 list. The broad score includes 157 genes and two of four surfactant genes. Collapse repeat samples by participant and site with a median. Subtract the median of the other site medians from the lung value. Nine participants contribute. [Results](results/paired.csv) give 5/9 higher in lung for the vascular list, 5/9 for Figure 2C and 6/9 for the partial response list.

## Reproduction

Use Python 3.12 from this directory in a checkout of the repository. The Hofvander script also reads the [existing eligibility manifest](../../autonomy/atlas-hofvander-validation-2026-09-06/metadata-manifest.json). Install [dependencies](requirements.txt) into a clean virtual environment. Leave assertions enabled. The primary tables and figure calculations can be replayed without the subscription article or local PDF.

```bash
python -m pip install -r requirements.txt
python -B replay.py
python -B independent/independent.py
python -B independent/challenge.py
python -B cell/cell.py
python -B drug/evaluate.py --challenge --xlsx --raw
python -B dfsp/replay.py
python -B hofvander/outcomes.py | diff -u hofvander/results.txt -
python -B othersites/audit.py | diff -u othersites/results.txt -
python -B othersites/overlap.py | diff -u othersites/overlap.txt -
python -B models/cultures.py
python -B plot.py
```

The core replay checks all 29 CSVs in results, the ten-gene figure calculations and the endothelial correlations. [sources.tsv](sources.tsv) records filename, download URL and SHA-256. Use `--cache DIR` with five already downloaded non-PDF files, or allow the default temporary downloads. Optional `--pdf /path/to/supplement.pdf` also runs Poppler pdftotext with layout preservation and compares all 452 tabular gene rows. This does not automate the image transcription. For just the trial arithmetic, run `python figure/analyze.py` offline.

Other scripts have separate cache options documented alongside them. Scripts compare against saved results, print text for comparison, or regenerate local outputs as indicated. The culture analysis regenerates its three CSVs. Plotting regenerates both PNGs. Check for changes using git diff. The trial and cohort search logs include manual judgments that a numerical replay cannot verify. Raw patient expression matrices and publisher PDFs are not redistributed.
