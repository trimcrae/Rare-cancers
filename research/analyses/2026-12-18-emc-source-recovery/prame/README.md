---
id: DOC-EMC-PRAME36-20261218
title: How many EMC specimens tested negative for PRAME?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile the publisher workbook with the abstract and the subsequent computational study.
scope: Secondary file recovery and partial AI review of the primary report. Independent verification pending.
audience: [external reviewers, maintainers]
---

# Both readers scored five EMC tumors negative

The [original workbook](https://media.springernature.com/original/springer-static/esm/art%3A10.1007%2Fs00428-023-03606-6/MediaObjects/428_2023_3606_MOESM1_ESM.xlsx) resolves the denominator missing from the [abstract](https://pubmed.ncbi.nlm.nih.gov/37477762/) and [antigen-12](../../2026-12-18-emc-antigens/antigen/checks.csv). Check Feuil1, rows 128–132. Both reader columns record negative staining for each tumor. Percentages are blank. Four rows record molecular support. One gives no ancillary result. This small comparison cannot rule out expression in other EMC tumors or identify treatment benefit. The [later analysis](../fixed/README.md) uses the same five observations.

## Can the aggregate results be reproduced?

The workbook has 350 numbered observations. The readers called 115 and 110 positive respectively. They agreed on 107 positive calls. Of 11 binary disagreements, the explicit consensus column resolves eight, including four positives. This leaves **111 to 114** possible positives assuming the concordant and resolved cases stand. Reading two displaced negatives as final and taking the negative reading on row 244 gives the printed 111. No such assumptions are needed for the five EMC cases.

| Where to look | Observation and action |
|---|---|
| K72–L73 and K244–M244 | Two negative labels appear in the percentage column. The discordant myxofibrosarcoma has no final entry. Seek adjudications before treating the reconstructed total as a patient-level reference. |
| B89–B93 vs abstract | Five fibrosarcomatous dermatofibrosarcoma protuberans entries, two positive. The abstract gives two of four. Establish whether one was excluded. |
| B126 vs G126 | Ewing case 9 appears as 8 in the second block. Keep the row numbers when joining. There is no evidence of specimen substitution. |
| Row 276 | A positive below 1% falls between stated bands. Confirm rounding and score definitions. |

Using the three negative assumptions in [check.py](check.py) reconciles all 22 positive counts and diffuse counts. This groups the BCOR spellings together and includes dedifferentiated melanoma with melanoma. The separate denominator question remains. These cross-diagnosis issues stay outside the clinical flag count. The Crossref update query returned no linked correction. Assess full methods, results, tables, images and any further files before closure. Human review remains pending.
