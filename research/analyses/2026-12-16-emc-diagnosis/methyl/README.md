---
id: DOC-EMC-DIAGNOSIS-METHYL-20261216
title: Which methylation records belong to EMC?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Resolve comparator reuse and test disease names, case labels and archive links before pooling evidence.
scope: Koelsche 2019 and linked diagnostic studies, with targeted forward and backward checks.
audience: [external reviewers, maintainers]
---

# Which methylation records belong to EMC?

**One study's published link takes readers to 363 salivary gland tumors.** Its author manuscript points to the matching 30 specimens. One of those 30 has molecular evidence of extraskeletal myxoid chondrosarcoma (EMC). A separate lung or pleura biopsy resembles EMC by one comparison but remains unresolved. The report supplies no EMC treatment response.

## How to verify the case

Start with [Malik and colleagues](https://doi.org/10.1007/s00428-024-03977-4). Compare [Table 1](https://link.springer.com/article/10.1007/s00428-024-03977-4/tables/1) with [File 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11949712.2/428_2024_3977_MOESM1_ESM.docx), [File 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11949712.2/428_2024_3977_MOESM2_ESM.xlsx) and [File 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC11949712.2/428_2024_3977_MOESM3_ESM.docx). Publisher and archive copies of each supplement matched byte for byte.

1. Read the abbreviation key on p 577 beside Results, Figure 1 and S2. The key substitutes mesenchymal for myxoid. These are different diagnoses. The fusion in case 21 supports the myxoid reading.
2. Compare the first Results paragraph in File 1 with [the case extract](malik.csv). File 1 gives 16 and 17 for two confirmed diagnoses. The table, File 2 and S2 place EMC at 21 and synovial sarcoma at 22. S3 supports unresolved epithelioid sarcoma predictions at 16 and 17. Other case and panel discrepancies in [checks 11–15](checks.csv) rule out a single numbering offset. An earlier case order is possible. No evidence here establishes a specimen swap.
3. In File 2 use worksheet 1, row = case number + 2, columns S–U. Clustering groups 19, 21 and 30 with EMC. The second map (t-SNE) and RNA testing support 21 alone. A negative RNA result can miss a fusion. The study's 7/22 refers to tumors that grouped elsewhere despite meeting strict pathology criteria. Five of the seven remained unresolved.
4. Compare Data availability in the [author manuscript XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC11949712.1/PMC11949712.1.xml) and [journal version](https://pmc.ncbi.nlm.nih.gov/articles/PMC11949712/). The journal gives [GSE243075](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE243075), linked to [another study](https://pubmed.ncbi.nlm.nih.gov/39332710/). The author version explicitly names [GSE279837](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE279837). Its title, 30 case numbers, unique array positions and paired file names strengthen the [earlier provisional link](../../../autonomy/fresh-discovery-2026-10-05-round8/methylation/COVERAGE.json). Treat [GSM8581809](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8581809) as the record labeled 21. The archive lacks independent fusion confirmation. The version difference alone establishes neither correction history nor who introduced the mismatch.

## Why the ten earlier EMC profiles count once

The starting question was the [2019 report](https://doi.org/10.1007/s00432-019-02895-2), prior survival screen rank 36. Match [Table S1](https://static-content.springer.com/esm/art%3A10.1007%2Fs00432-019-02895-2/MediaObjects/432_2019_2895_MOESM1_ESM.xlsx) column H against [2021 classifier](https://doi.org/10.1038/s41467-020-20603-4) Supplementary Data 1 column J and Data 3 column O. Join the entire slide and position to both file names via the reference or validation number in [GSE140686](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE140686). [All ten](arrays.csv) recur in the reference set. None recurs by that key in validation or the 30 Malik positions. Different keys cannot establish independent people.

This recovers ages for ten EMC profiles and 24 of the 62 previously specified comparison profiles, all 24 from myxoid liposarcoma. The [earlier decision](../../../autonomy/fresh-discovery-2026-10-05-round8/methylation/DECISION.json) to shelve the clock analysis still makes sense. Missing matched controls, other technical differences and lack of clinical endpoints persist. The repeated position in 2019 occurs in a different disease. Preserve the EMC controls.

## What later authors used

[Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/30895378/citations?format=json&pageSize=1000) returned [61 records](citing.csv). In 34 linked PMC texts the reference was located. Ten contained the phrase extraskeletal myxoid in searched body text. Blank fields mean unchecked, and explicit links count visible reference anchors, which miss compressed ranges. The phrase search only prioritizes reading. Malik cites the 2019 study for NFATC2 context (ref 24) and uses the classifier reference dataset (ref 11). [Yoshida](https://doi.org/10.1097/PAS.0000000000001441) gives separate staining data.

Of seven [Europe PMC records citing Malik](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/39636306/citations?format=json), [Michal](https://doi.org/10.1158/1078-0432.CCR-25-2426) explicitly reuses files. Its salivary comparison correctly uses GSE243075. Its [own deposit](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE300102) cannot be equated to all 52 analytic cases by count alone. See checks 16–17 and 35. Other citations remain open. Crossref updates queries returned zero for these five reports. This limited check cannot exclude notices.

## Recheck

AI source review only. [Plan](plan.txt) preceded table extraction. Run `python check.py` for local checks or `python check.py RAW_DIRECTORY` for hash-bound checks using openpyxl, lxml, Pillow and NumPy. Save responses by key in [sources.json](sources.json). Live pages and indexes can change. The archive check reads workbook values without saving. It verifies selected source facts, counts and joins. No assay signals were analyzed and no diagnosis was independently made.

Next, have a human compare the two accession statements, original panel labels, worksheet rows and case numbers before using the provisional mappings. Then reconcile the later paper's sample list against its supplements. Keep the linked numbering discrepancies together pending resolution. The check rows measure neither error frequency nor patient harm.
