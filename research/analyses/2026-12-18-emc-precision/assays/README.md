---
id: DOC-EMC-ASSAY26-20261218
title: How many TCF12 cases did the 2001 abstracts describe?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Trace the TCF12 observation and test two diagnostic marker claims.
scope: Two complete AI reviews of meeting records and three partial journal reviews.
audience: [external reviewers, maintainers]
---

# Three printed entries probably describe one TCF12 case

[Page 87 of the Nature Genetics supplement](https://www.nature.com/articles/ng0401supp_87a.pdf) prints the same five-author abstract twice, numbered 31 and 32. The last two lines of 32 appear at the top right. [Page 89](https://www.nature.com/articles/ng0401supp_89a.pdf) prints a two-author version as 38. Both indexed titles describe one extraskeletal myxoid chondrosarcoma (EMC), the same unusual translocation and the same 108-residue boundary. Keep the two DOI records separate and link both to the [December 2000 report](https://pubmed.ncbi.nlm.nih.gov/11156374/) as probable reuse. Check the meeting program before assigning any separate dissemination event to 32.

[The authors’ deposited transcript](https://www.ncbi.nlm.nih.gov/nuccore/AF289510.1) joins material mapped to 15q21 and 9q22. The partial sequence starts within the coding region and ends before its completion. It cannot independently establish the complete protein or equivalent transforming ability. [The later series](https://pmc.ncbi.nlm.nih.gov/articles/PMC1868116/) includes the earlier case in its molecular and clinical tables. Keep those outcomes with the later report.

## A stable ranking despite uncertainty about the analysis

[Dulken and colleagues](https://pubmed.ncbi.nlm.nih.gov/38447752/) reported a 96-fold CHRNA6 signal. The [September preprint, page 2](https://doi.org/10.21203/rs.3.rs-10959636/v1) identifies [GSE24369](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE24369) as the discovery dataset. The journal bibliography includes the corresponding Möller study. Confirm the accession and model in the original methods.

I compared mean log₂ signals in the six EMC arrays against each comparator set and exponentiated each difference. Across 28,459 processed features, CHRNA6 alone exceeded 50-fold.

| Comparator | CHRNA6 | Second highest |
|---|---:|---:|
| 34 other tumors | 100.93 | 43.40 |
| Same tumors plus two muscle pools | 100.62 | 44.46 |

For the tumor comparison, allowing unequal variances changes the nominal two-sided P value from 1.76 × 10⁻²⁷ to 4.97 × 10⁻⁶. Both are exploratory reconstructions. Neither establishes an error in the published 8.2 × 10⁻²⁶. Do not count reuse of these arrays as independent validation.

## SIX3 may have different effects in different assays

[Hisaoka’s putative coactivator](https://pubmed.ncbi.nlm.nih.gov/15262426/) deserves that qualification. [Laflamme](https://pubmed.ncbi.nlm.nih.gov/12543801/) reports stimulation of native NOR1 and inhibition of its EWS fusion. [Ohkura](https://pubmed.ncbi.nlm.nih.gov/11173923/) reports inhibition of native NOR1 through the NBRE response element. Binding is supported. The direction in patient tissue remains open. Laflamme also detected both transcripts in fusion-positive tumors, whereas Hisaoka describes absent native proteins in fourteen. Compare paired tissue, transcripts and antibody targets before interpreting this difference.

## Review decisions

Both meeting DOI records are eligible Tier 2 with complete AI audits of the abstracts as published. The three journal reports remain eligible Tier 2 partials. No new direct conflict established. Independent human verification, including case linkage and review of both printed pages, remains pending.

[Checks](checks.csv) · [Coverage](coverage.csv) · [Receipts](sources.json) · [Search and open routes](plan.txt). Run `python -B check.py` with an optional raw directory for digest and array verification.
