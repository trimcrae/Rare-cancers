---
id: DOC-EMC-RT-ATTRIBUTION
title: Two citations for the same account of a pulmonary response to radiation
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test the lung treatment claim in a review against the named original studies.
scope: Two passages in one EMC review, their linked case reports and the Takagawa supplement.
audience: [external reviewers, maintainers]
---

# Two citations for one lung response story

**A 2025 review repeats a lung response account with a different author and year. One of the two cited papers documents local control at three sites, all outside the lungs.** A reader extracting cases by citation could count the same result twice. Keep one unconfirmed secondary account of a lung response. No independently confirmed lung response can be entered from either of these citations on the evidence available here.

## How to check it

1. In [Remiszewski et al., Radiotherapy](https://link.springer.com/article/10.1007/s00432-025-06316-5), search for “adductor magnus” or compare **pages 11 and 12** of the [journal PDF](https://link.springer.com/content/pdf/10.1007/s00432-025-06316-5.pdf). Both passages describe a right thigh primary, repeated radiation, a partial radiographic response in the lungs and a decade of care. They make the same comparison to [17.8 months of expected survival](../clock/README.md). The first names Qiu 2014, the second Takagawa 2022.
2. Check the links in the [article XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC12504171.1/PMC12504171.1.xml). The first points to CR96, the second to CR118. Both continue with the same pelvic case attributed to Honda (CR56). The second then **cites Takagawa again**, this time for treatment at three other sites. This later account matches the original study's treatment sites.
3. Starting at the beginning of each paragraph, compare through the end of the Honda discussion. Ignoring punctuation and case, [506 of 508 words and numbers](matches.csv) agree in sequence. In the opening 337, through the first clinical account, the only differences are the surname and year, at positions 28 and 31. The publisher's HTML and PMC XML agree. The publisher and PMC PDF files have identical SHA-256 hashes. These are versions of the same review.

## What the case reports support

[Qiu, Hare and Chen, 2014](https://doi.org/10.1017/S1460396914000284) describe a ten-year history of metastatic EMC, surgery and ten courses of radiation. The abstract gives no lung measurement or response. This history is compatible with the review. The assignment of a pulmonary response to Qiu remains unresolved. See the [original report search](../qiu/README.md).

[Takagawa et al., 2022, pp. 198–201](https://pmc-oa-opendata.s3.amazonaws.com/PMC9044308.1/PMC9044308.1.pdf) describe one woman with a right **ankle** primary and a documented NR4A3 rearrangement. CT showed a single lung metastasis at diagnosis. She underwent amputation three months later. At 16 months after surgery, CT showed multiple asymptomatic lung metastases and a large groin node. The **12 cm** in this account measures that node. No nodule-by-nodule sizes or growth rate can be recovered.

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9044308/#T1) and Figures 1–6 document local radiation delivered from a source placed inside tissue (brachytherapy).

| Treated site | Reported local control | Months of follow-up |
|---|---|---:|
| Right groin lymph node | Yes | 41 |
| Right breast | Yes | 36 |
| Behind the right knee | Yes | 36 |

The [four supplementary figures](https://pmc-oa-opendata.s3.amazonaws.com/PMC9044308.1/JCB-14-46791-s001.pdf) concern the ankle primary. No lung-directed radiation or response is documented in this case. Control in the treated sites says nothing about whether the untreated lung disease subsequently shrank, stabilized or progressed.

## Decision and reproducibility

Flag the citation and repetition for human verification. They could arise from an editing or reference-linking problem. We cannot determine the cause. Check which primary report supports the lung statement before proposing a correction. This example does not show whether radiation prolongs survival or how often citation discrepancies occur.

An additional [update check](challenge.json) on 14 December 2026 found the review marked current on Crossmark and no matching linked correction in the checked PubMed, Europe PMC or Crossref records. This does not rule out unpublished or unlinked corrections. Review of the clinical sources and the separate replication were both AI-assisted.

Run `python -B check.py` on the [two rows](matches.csv), [site data](sites.csv) and [source log](sources.json). Add a directory of saved responses named by source key for the actual comparison, with lxml and PyMuPDF. It tokenizes contiguous word characters, checks citation targets, PDF pages, clinical text, all three local outcomes and supplement headings. The extra check is `python -B challenge.py`, optionally followed by its own saved response directory and the path to the review XML. Only short evidence descriptions and measurements are included here.
