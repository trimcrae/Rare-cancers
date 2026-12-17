---
id: DOC-EMC-ERIBULIN-MARKER-20261217
title: Which tumors stained for INSM1?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Verify a diagnostic series, reconstruct staining denominators and test later use of its results.
scope: One pathology report, its sources and selected claims in citing papers. AI review with independent human verification pending.
audience: [external reviewers, maintainers]
---

# Which tumors stained for INSM1?

[Comparisons](checks.csv) · [Article coverage](coverage.csv) · [42 cited references](references.csv) · [27 citing reports](passages.csv) · [Source receipts](sources.json)

[Yoshida and colleagues](https://www.nature.com/articles/modpathol2017189.pdf) looked for a marker called INSM1 in tumor tissue. Their Table 1 on p. 747 supports the central result. **28 of 31 molecularly confirmed EMCs stained positive. So did 11 of 187 selected tumors that can resemble EMC.** The [previous check](../../2026-12-17-emc-registry/edges/checks.csv) established these fractions. This review covers the full article, figures and remaining counts. It identifies two places where a later reader could get a different answer.

| Later report | What to retain or change | Limit |
|---|---|---|
| [Head and neck classification update](https://pmc.ncbi.nlm.nih.gov/articles/PMC9018918/), tumors of uncertain differentiation, EMC paragraph, ref 99 | It says 80%. The cited series reports 28/31, or **90%**. Both readings describe frequent staining. | No alternative threshold or subgroup is specified there. This comparison concerns one review article and its source. |
| [PITX1 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12060168/), [printed p. 13](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2025.1477649/pdf), Table 4, refs 58 and 68 | The table places high INSM1 and CHRNA6 under OC, defined as osteochondroma. Ref 58 has no osteochondroma group and all 20 skeletal chondrosarcomas tested negative. The positive population relevant to each row is **EMC**. | The Discussion refers to chondrosarcoma, making a caption slip plausible. Neither wording establishes the intended disease. [Ref 68](https://pubmed.ncbi.nlm.nih.gov/38447752/) reports 25 positive EMCs and no overexpression among 685 mimics. Their exact composition remains open here. |

Treat the two Table 4 rows as one possible disease attribution issue. This finding does not adjudicate the PITX1 study's own measurements. Both citing papers remain partial. The [2025 clinical review](https://pubmed.ncbi.nlm.nih.gov/41055792/) retains the approximately 90% figure in its protein summary. Its narrative cites other work that needs separate checking. The inspected passages do not establish that anyone altered treatment.

## What happens when the threshold changes?

The authors counted at least moderate nuclear staining in at least 5% of tumor cells. Adding the four Table 1 columns in different combinations gives these counts. Each row uses the same tumors.

| Fraction of cells stained | EMC positive out of 31 | Other tumors positive out of 187 |
|---|---:|---:|
| At least 5% | 28 | 11 |
| Over 25% | 19 | 2 |
| Over 50% | 17 | 1 |
| Over 75% | 12 | 0 |

The specimen with diffuse labeling among the other tumors was a BCOR-CCNB3 sarcoma. Three EMC specimens were negative. The authors discuss a repeat biopsy with focal staining in one case and prior processing in another. The repeat lacks a quantified score and cannot change the original table. Figures 1–4 show examples. The publication supplies no whole-slide counts, outcome timelines or test details for the survival claim.

Other series reinforce the need to specify the scoring rule. [A 17-case series](https://pubmed.ncbi.nlm.nih.gov/36563884/) reports staining in 13 of the 16 tested with any intensity in at least 5% of cells, including five weak cases. It gives 31% at moderate or strong intensity in over 25% of cells. [Another 31-case study](https://pubmed.ncbi.nlm.nih.gov/36376703/) reports 38.7% positivity. Its public supplement identifies the marker but lacks case scores. Differences in method and case selection remain possible. Neither the same sample size nor a different percentage establishes overlap or contradiction. Keep these series and the [earlier conference reports](../../2026-12-17-emc-transfer/wang/checks.csv) separate pending study linkage.

## What was the denominator in earlier studies?

On p. 745 the authors summarize prior S100 positivity as 13–50%. [Oliveira et al.](https://www.nature.com/articles/3880161.pdf) enrolled 23 patients but their Table 3 on p. 903 lists only 18 with stains. S100 was positive in **3/18, or 17%**, as their abstract says. Chromogranin was positive in **1/18, or 5.6%**. Dividing both by 23 instead yields 13% and 4%, the endpoints printed on p. 745. That coincidence does not establish how those endpoints were chosen. The cited table labels chromogranin without a subtype, whereas Yoshida specifies chromogranin A. Other cited series and their assays still matter. Use the tested numbers for Oliveira and keep the proposed explanation conditional.

A more consequential caution appears on p. 750. The authors contrast desmin expression in another tumor type with an apparently incompatible EMC phenotype. They had desmin results for 14 of 31 EMCs and saw no positives. Oliveira reports two focal positives among 18. Even allowing for historical diagnostic uncertainty, a [later molecularly supported case](https://pmc.ncbi.nlm.nih.gov/articles/PMC9052449/) reports focal desmin near Figure 3 and a fusion near Figure 4. The evidence argues against excluding EMC on focal desmin alone. No independent slide diagnosis was made here.

## One check on how the authors counted genes

Page 750 refers to 317 upregulated genes in [ref 40](https://link.springer.com/article/10.1007/s13277-012-0415-2). In supplementary Table II, filtering the published fold change above two and P below 0.05 returns **317 probe rows**. Different probes can measure the same gene. These rows have 290 distinct accession values and 272 distinct nonempty printed symbols, with four blanks. The thresholds were reconstructed after seeing the reported total. The number of distinct biological genes remains uncertain. The important negative finding holds. The INSM1 entry in row 43503 is below a fold change of one, and the entry in Table III row 45031 is also below one. These measurements come from a model and have no direct clinical outcome.

## Reproduction and remaining questions

Run `python -B check.py` in this directory. Add a source directory argument to check the archived hashes, re-extract the printed tables and source passages, and repeat the spreadsheet test with pdftotext, lxml and xlrd 2.0.1. The two-sided exact calculation compares binary positivity by EWSR1 status, a different question from the correlation with staining extent. The script cannot recreate pathology readings or individual survival.

The index checks used the publisher, Crossref, PubMed references, cited-in links and a supplementary marker and notice search. Europe PMC citations returned a service error. The 27 links are a PubMed snapshot. The manifest distinguishes failed or mismatched downloads from usable sources. No linked supplement or correction was identified for Yoshida. Earlier citation texts, especially ref 30, patient-level tests and inaccessible citing passages remain limited as logged. Reference checks do not complete audits of those sources. Next verify the original staining denominators and special subgroups in refs 14, 16 and 17, and the full comparator list for the CHRNA6 paper. Seek independent pathology review of both transfers, the desmin exception and thresholds before synthesis.
