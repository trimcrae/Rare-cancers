---
id: DOC-EMC-CHECKPOINT-STARZER-20261217
title: Which sarcoma patients progressed during anti-PD-1 treatment?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile progression, tumor labels, survival curves and methylation results with both supplements and the public series.
scope: One mixed retrospective cohort including an explicit EMC case and a targeted check of its reuse.
audience: [external reviewers, maintainers]
---

# Which sarcoma patients progressed during anti-PD-1 treatment?

**The progressive disease count is 19 of 35.** In [Starzer et al.](https://doi.org/10.1136/jitc-2020-001458), the first bar in [Figure 1B, p. 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC7993298.1/PMC7993298.1.pdf#page=4) labels everyone without an objective response as having progressive disease. Eight of those 27 had stable disease. Retain the published response and disease control rates. Change the first red label to *no objective response* and leave the second as *progressive disease*. Reading both red areas literally inflates the apparent proportion progressing by 8/35, or 22.9 percentage points.

| Best responses in [Tables S1 and S2, pp. 9–12](https://pmc-oa-opendata.s3.amazonaws.com/PMC7993298.1/jitc-2020-001458supp001.pdf#page=9) | Complete | Partial | Stable | Progressive | Total |
|---|---:|---:|---:|---:|---:|
| Vienna, center 1 | 3 | 2 | 7 | 8 | 20 |
| Essen, center 2 | 0 | 3 | 1 | 11 | 15 |
| Both centers | 3 | 5 | 8 | 19 | 35 |

The authors counted complete or partial responses as objective response (8/35) and included stable disease for clinical benefit (16/35). This definition does not require a minimum duration of stability. These are **mixed sarcoma results**. Of 50 treated at the two centers, the flow diagram removes 15, including three without a first restaging assessment because of prior death or unavailability. The number who died in that group is unknown. No outcomes were imputed for excluded patients.

## What this adds for EMC

The earlier overview-48 check identified one explicitly labeled extraskeletal myxoid chondrosarcoma (EMC) in Table S1 p. 9. The patient had lung and soft tissue disease, took pembrolizumab and had progressive disease as best response. The prior relapse-free interval was 25.8 months. Progression-free survival from treatment start was three months. The other myxoid chondrosarcoma lacks an explicit extraskeletal designation. Neither the waterfall nor the table identifies how an individual lung lesion changed. There is no individual fusion confirmation here.

The **only** progression-free time reported as 3.0 months matches a step in the blue curve in [Figure 3B, p. 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC7993298.1/PMC7993298.1.pdf#page=7). The authors found eight responders among eleven people in that methylation cluster, MC1. Matching times suggests that **the EMC case may be one of the three who progressed in that cluster**. This depends on the same people, time origin, rounding and faithful plotting. It cannot establish a specimen identity or justify using the marker to select treatment.

### Reconstructing the comparison

- The pooled progression-free plot in Figure 1C has 27 distinct downward steps accounting for 32 events. Three censor marks correspond to 11.2, 19.7 and 32.6 months. All 35 times reconcile with Tables S1 and S2. From 18/35 just before three months, the curve falls to 17/35. Figure 1D yields 19 deaths and 16 censored observations, matching Table 1. The two pooled medians are 3 and 16.5 months. Survival from original diagnosis is a separate, unreconstructed clock.
- In Figure 3B, the blue drop near three months is centered at pixel 286.5 in the PDF's embedded 2446 by 2708 image. Zero is near 219.5 and ten months span about 224.3 pixels. This gives 2.99 months. Even shifting the measured drop two pixels either way keeps it closer to 3.0 than to 2.6 or 3.9. The other two short MC1 times, 1.0 and 1.3, also match rows with progressive disease. All eight objective responders then account for the rest of MC1. The ambiguous second myxoid entry falls outside this group under the same assumption.
- Use the Kaplan–Meier product over risk sets, retaining censored patients until their censor time and placing events first in rounded ties. Figure 1 vector steps fit within 0.0003 survival probability at every drop. For Figures 3B–C match blue drops and tick marks to the pooled times, with remaining events and censors in MC2. No individual overall survival times were linked to diagnoses.

| Endpoint from treatment | MC1 events / censored | MC2 events / censored | Median months MC1 vs MC2 | Two-sided log-rank p reconstructed | Printed |
|---|---:|---:|---:|---:|---:|
| Progression or death | 9 / 2 | 23 / 1 | 16.5 vs 1.9 | 0.000793 | 0.001 |
| Death | 4 / 7 | 15 / 9 | 34.4 vs 8.0 | 0.028502 | 0.029 |

The reconstruction supports both reported comparisons. The second p value is close to a rounding boundary. No exact dates, linked event records, risk table or independent validation set were supplied. The statistical section mentions Bonferroni correction without specifying all test families. The values above reproduce the nominal tests.

## Which patients and sites were grouped together?

**Center colors appear reversed.** In [Figure 2A, p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC7993298.1/PMC7993298.1.pdf#page=6), green is labeled center 1 but has 15 samples, three responders and four controlled cases. Pink is labeled center 2 but has 20 samples, five responders and twelve controlled cases. All six counts fit if the key is reversed. A legend problem alone could explain this. There is no evidence here that physical samples were interchanged.

**The eight osteosarcomas cannot be recovered literally.** The abstract, Table 1 and both plots agree on eight. Table S1 names four including one extraskeletal osteosarcoma. Table S2 names none. One explanation would be a broader *bone sarcoma* category. Three skeletal osteosarcomas, two generic and one dedifferentiated chondrosarcoma and two chordomas reproduce the displayed eight, including each center's objective, stable and progressive counts under the reversed key. This explanation leaves the extraskeletal osteosarcoma outside the eight. The authors' grouping and any exceptions require confirmation. Use the patient tables for literal diagnoses and withhold a subtype response rate.

Figure 2A used all 704,003 retained probes. Two-sided Fisher tests on its 20 and 15 columns reproduce the response and disease control comparisons (p = .0111 and .0442). Site, tumor group and prior therapy comparisons remain above .05. **Figure 3 uses a different split.** The 2,453 features were selected using the same patients' responses before clustering. The subsequent 8/11 versus 0/24 separation is exploratory. Exact tests using displayed categories for tumor group and six immune markers each give p above .20. Neither these grouped checks nor the small cohort establish absence of an association.

## A likely public data source, with a missing link to the patient table

Methods report deposition in ArrayExpress without an accession. The [ArrayExpress author search](https://www.ebi.ac.uk/biostudies/api/v1/arrayexpress/search?query=Starzer), broader disease queries and BioStudies PMID and DOI searches did not confirm the deposit. This does not establish its absence. The similarly titled E-MTAB-9875 is a classification project. Data availability on p. 9 mentions additional data on request.

A separate GEO search for Starzer and sarcoma identified [GSE172468](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE172468), public April 21, 2021, after the March article. The same contributors, disease setting, intervention, platform, 35 samples, eight responders, 27 nonresponders and 704,003 rows support a close match. The public file list shows 70 array files. The GEO record lacks a linked PMID. Its phenotype field gives response, with no patient histology key. Concatenating S1 then S2 produces **12 response disagreements** with GEO numeric sample order. Reversing the table order gives **eight**. This rules out both simple joins and gives no reason to assume a mislabeled specimen.

I compared the [deposited matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE172nnn/GSE172468/matrix/GSE172468_series_matrix.txt.gz) with [supplementary workbook S4–S6](https://pmc-oa-opendata.s3.amazonaws.com/PMC7993298.1/jitc-2020-001458supp002.xlsx).

- All 2,453 selected probe IDs occur. Simple mean differences between responders and nonresponders agree in direction for all of them, with Pearson correlation 0.954 against S4. Only 1,291 of these contrasts exceed 0.1 in absolute value directly. None equal the reported contrast within 0.00001.
- A follow-up sensitivity check covered all 704,003 probes. In the deposited values 19,104 have absolute group differences above 0.1. Using two-sided pooled or Welch t tests and Benjamini–Hochberg adjustment across all probes, **none** meet both that threshold and adjusted p below .1. The pooled test gives one result below the probability threshold alone. The Welch test gives zero.
- These alternative analyses are consistent with the authors' caution that adjustment matters. The deposited processing description does not identify an analysis stage precisely. Different models, normalization and adjustment could explain the gap. The study reports adjustment for center, sex and immune infiltration. Those linked inputs and the full adjusted matrix have yet to be recovered. No claim of failed replication follows.
- The workbook supports 1,360 distinct gene symbols after excluding 629 missing entries. Figure 4A uses log base 2 enrichment ratios. The text drops a leading zero from the adherens junction identifier. Use **hsa04520** as in S5. This changes the lookup, with no impact on the ranked analysis.

## How later wording changed

[Passages](passages.csv) tracks the union of 30 PubMed and 37 Europe PMC citation links, 38 unique records as returned. Thirty public XML bodies were checked at the actual references. Two grouped ranges were resolved by inspection. Eight records lacked a PMCID in the retrieved PubMed XML. Paragraph numbers start at one over all body paragraph elements, including nested captions. A citation or a shared author does not establish endorsement, a new participant or cohort overlap.

- [PMID 34979500](https://pubmed.ncbi.nlm.nih.gov/34979500/), paragraph 3, reference 15, describes 77.1% as receiving little or no clinical benefit. This matches the proportion without objective response. The term *little* is undefined. The primary authors counted stable disease as clinical benefit. The numerical match cannot establish that the misleading label caused the wording.
- [PMID 40452888](https://pubmed.ncbi.nlm.nih.gov/40452888/), paragraph 11, and [PMID 36324681](https://pubmed.ncbi.nlm.nih.gov/36324681/), paragraph 21, repeat the number eight. [PMID 36614241](https://pubmed.ncbi.nlm.nih.gov/36614241/), paragraph 46, reference 88, describes all 35 as having high-grade osteosarcoma. Even the primary summary clearly describes a mixed cohort.
- [PMID 41794698](https://pubmed.ncbi.nlm.nih.gov/41794698/), paragraph 9, reference 103, cites this human study for a sixfold increase in tumor-infiltrating T cells in preclinical nanomaterial models. That result is unsupported by the cited study. The underlying statement would require another source. Neither that issue nor the mixed-population issues count as a direct EMC contradiction.
- [PMID 36686827](https://pubmed.ncbi.nlm.nih.gov/36686827/), Table 1, includes the article among sources for pembrolizumab exposure in EMC. This is the same link already examined in the immunotherapy work.

## Verification and next step

[Comparisons](checks.csv) · [Coverage](coverage.csv) · [Plan](plan.txt) · [Source receipts](sources.json) · [Replay](check.py)

The [article record](https://pubmed.ncbi.nlm.nih.gov/33762319/), [Crossref update query](https://api.crossref.org/works?filter=updates:10.1136/jitc-2020-001458&rows=12) and PMC version inventory revealed no linked public correction. The direct journal page returned HTTP 429. PMC supplied the journal PDF, XML and both supplements. The author search returned this paper alone for Starzer, sarcoma and immunotherapy in PubMed. No separate version, prospective registry or participant overlap could be confirmed. This targeted check cannot rule out unrelated indexing, unlinked versions or later changes.

Run `python -B check.py` here for calculations and ledger checks. To replay directly, place successful items from sources.json in a private directory under their exact keys and run `python -B check.py /path/to/raw`. This verifies SHA-256 hashes, reads the supplement with pdftotext and openpyxl, checks citations with lxml, measures the journal PDF with PyMuPDF and Pillow and checks the matrix with NumPy and SciPy. The image coordinates and vector order apply to this exact PDF. The source check uses digitized blue drops and visually assigned censor marks. The calculations do not recover original event dates.

Human verification pending. Recount both red areas and remeasure the three-month step independently before using either finding in synthesis. The next useful public evidence would be an explicit published key for histology, center and the adjusted data, or an independent validation series. Keep the eight uninspected citing passages open for new full-text leads.
