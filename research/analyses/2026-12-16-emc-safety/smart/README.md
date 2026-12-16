---
id: DOC-EMC-SAFETY-SMART-20261216
title: Which matched-treatment results can be assigned to EMC?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test trial attribution, survival figures, overlap and a linked molecular signal.
scope: SAMBA-102, SAMBA-101, two GENIE v12 reports and selected downstream uses.
audience: [external reviewers, maintainers]
---

# Three EMC labels with no assignable response

[Earlier checks](../../2026-12-16-emc-tables/samba/README.md) established three patients labeled EMC among 106 ultrarare sarcomas in [SAMBA-102](https://doi.org/10.1158/1078-0432.CCR-22-2509). The 12 patients with clinical benefit on matched treatment in Table 4 plus 21 histology entries in [supplement S3, page 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC9843435.1/ccr-22-2509_supplementary_tables_s1-s4_suppts1-ts4.pdf#page=5) could account for all 33 matched patients. None explicitly says EMC. One sclerosing epithelioid entry appears blank after the diagnosis, another diagnosis wraps onto two lines and NE appears among the outcomes. Only if these are exhaustive, distinct patients with accurate labels would all three EMC cases fall in the unmatched arm. The six unmatched responses cannot be allocated by diagnosis. No EMC lung response, survival estimate or safety comparison follows.

The opening Discussion estimates of 24.2% response, 4.6 months progression-free survival and 27.3 months overall survival describe the matched group. Response was 8/33 vs 6/73. The stated chi-square approach gives P=.024 without continuity correction, Fisher's exact test .032 and Yates' correction .052. The latter two are sensitivity checks. Clinical benefit adds stable disease lasting at least six months and gives P=.279. The [trabectedin paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9780071/) describes greater clinical benefit in Discussion reference 21, which fits the numerical direction. [A case report](https://pmc.ncbi.nlm.nih.gov/articles/PMC10511123/) uses reference 31 for general profiling potential. Neither passage establishes a specific EMC effect.

## What the survival figures show

Read [SAMBA-102 Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC9843435.1/PMC9843435.1.pdf#page=5) by the headings. **B shows progression-free survival and C overall survival.** The caption interchanges them. In B the risk rows start at 73 matched and 33 unmatched, reversed relative to Table 3 and C. Exchanging entire rows also fits the plotted tails. At 60 months the blue unmatched curve has ended and the teal matched curve remains. Just before 12 months the blue estimate is approximately 0.13. For a conventional Kaplan–Meier estimate with everyone entering at zero, the fraction remaining at risk cannot exceed survival just before that time. Eleven of 73 would require at least 0.151. Eight of 73 fits. This pixel check supports the exchange without establishing exact event times.

The common-sarcoma median in A is 15.5 months versus 16.1 in the abstract and Results. In C the graph gives P=.236 versus .291 in the abstract. Neither value establishes a survival advantage. C has one person still under observation at 132 months. From January 2013, the stated enrollment start, even to the January 2023 issue date is under 121 months. A first trial before the inclusion window could explain this.

The related [SAMBA-101 report](https://doi.org/10.1158/1078-0432.CCR-22-3629) allows enrollment from May 2006 and measures survival from the first trial for repeat entrants. [Figure 3B](https://pmc-oa-opendata.s3.amazonaws.com/PMC10150251.1/PMC10150251.1.pdf#page=6) partitions by matching while SAMBA-102 Figure 2A partitions by rarity. Annual pooled numbers at risk from 0 to 120 months match at **all 11 times** if the common curve ending at 108 months contributes zero at 120.

    587  290  143  87  53  30  18  9  3  3  2

Both show one unmatched patient at 132 months in the relevant plots. Treat the studies as likely overlapping. The [phase analysis](../phase/README.md) checks the explicit EMC label in the subgroup without prior systemic therapy. Four broader extraskeletal chondrosarcoma labels in SAMBA-101 Table 1 cannot be added to that person or to the three in SAMBA-102. People receiving both types of therapy count as matched in SAMBA-101, which selects the longest progression-free interval for multiple trials. Selection and time before matching may affect the comparisons.

**A separate discrepancy within SAMBA-101** involves [Figure 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC10150251.1/PMC10150251.1.pdf#page=7) and Figure 3. Among matched patients excluding gastrointestinal stromal tumors, the numbers still at risk for progression or death differ from the sum of soft tissue and bone groups. Month 12 gives 34 versus 29 + 7 = 36. Months 36 and 42 each give 7 versus 6 + 0 = 6. All other times, the unmatched series and both overall survival series reconcile, extending ended curves with zero. Table 2 also has only 524 subtype entries across 527 participants. Missing labels could explain the gap. [Supplement S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10150251.1/ccr-22-3629_supplementary_table_s1_suppts1.docx) retains all 12 significance classifications using nearest integer counts.

## One molecular observation may appear twice

The [GENIE author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC11874058/) cites SAMBA-102. It uses GENIE version 12.0, while SAMBA-102 uses 11.0 for an external comparison. [S1](https://doi.org/10.1158/1078-0432.24558670.v1) assigns EMC to the bone ultrarare group and separately lists myxoid chondrosarcoma. [S3 row 47](https://doi.org/10.1158/1078-0432.24558664.v1) records one Level 1 NTRK3 fusion among 14 EMC labels. [S2 L8](https://doi.org/10.1158/1078-0432.24558667.v1) supports one in that entire group. The two Level 1 entries in the group include a separate mesenchymal chondrosarcoma. Use **2/182 = 1.10%** as in Table 1 for this pooled fraction. The manuscript prose gives 0.55%. Verify against the publisher version.

The [other v12 analysis](https://doi.org/10.3389/fonc.2022.1079909) lists 16 EMC **samples** in [supplementary Table 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC9890057.1/Table_1.docx) and names one EMC patient among four bone patients with NTRK fusions. The same release and grouping suggest possible reuse. Different filters, reclassification and repeated samples could explain different counts. Neither report establishes a validated diagnosis with a specific fusion partner, drug receipt or benefit. Avoid assigning a molecular annotation to a SAMBA patient.

## Verification and open work

Run `python -B check.py` for offline checks including [baseline.csv](baseline.csv). The code prints departures from ordinary rounding, including small differences compatible with truncation. [checks.csv](checks.csv) groups related observations by root. [sources.json](sources.json) gives source keys, URLs, access status and digests. With lxml, PyMuPDF, Pillow, NumPy and openpyxl, pass a directory of original files named by successful receipt keys to check digests, selected text, tables, bar counts and curve colors. Risk rows are visual transcriptions.

Europe PMC returned seven citing records for SAMBA-102, six also located through OpenCitations. Three full texts were checked here or in the linked earlier work. Four remain open, including [AcSé](https://pubmed.ncbi.nlm.nih.gov/37429302/) with a [linked erratum](https://pubmed.ncbi.nlm.nih.gov/37797643/). No Crossref updates surfaced for either SAMBA report or the linked GENIE manuscript DOI. This search does not rule out corrections. AI checks await independent human reading. First re-read both SAMBA risk tables and the blank S3 entry, then verify the GENIE denominator units and publisher version. Event-level data, model populations and specimen linkage remain unresolved.
