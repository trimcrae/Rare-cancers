---
id: DOC-EMC-ERIBULIN-REUSE-20261217
title: Does time on treatment tell us when cancer progressed?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Trace an endpoint change and its limits in a linked review.
scope: One mixed surveillance study and a contextual review. Partial checks of other trials.
audience: [external reviewers, maintainers]
---

# Does time on treatment tell us when cancer progressed?

**The time until someone stops a drug and the time until their disease progresses answer different questions.** The [2023 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10450752/) gives the following medians under progression-free survival. All four match time to treatment failure in the [source study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9092704/) Table 3. This is one repeated labeling problem within a review. The review does not break out the individual EMC case. Retain the comparison outside the count of errors about EMC.

| Review table | Group | Months to treatment failure | People in time analysis | Objective responses in those assessed |
|---|---|---:|---:|---:|
| 7 | All | 2.5 | 252 | 19/235 |
| 8 | Leiomyosarcoma | 2.8 | 73 | 5/71 |
| 9 | Liposarcoma | 3.2 | 69 | 3/64 |
| 10 | Synovial sarcoma | 3.7 | 13 | 3/13 |

The footnotes define the printed endpoint explicitly. The [original study](../late/README.md) defines discontinuation from any cause, with censoring for surviving participants still taking the drug. Nobody can reconstruct a different endpoint by relabeling these medians. The response percentages in the review do work. The PDF and XML agree on the four rows. No Crossref update appeared in the [query results](sources.json).

**Forward check.** Among 34 PubMed citing records, 31 XML articles were retrieved. Thirty have explicit cross-references in paragraphs or rows. Only the [anlotinib article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10830764/) mentions eribulin in a linked paragraph, in a drug list. No second transmission of the four medians was established by this test. Manual inspection of unlinked citation ranges, images and the three missing texts remains open. The [passage ledger](passages.csv) records the scope of this focused check. It does not cover every statement in those papers.

**Two people with EMC identified separately.** A [metastatic sarcoma report](https://pmc.ncbi.nlm.nih.gov/articles/PMC13158947/) identifies two patients with EMC. Its overall count of ten people with lung involvement cannot show which of the two had lung disease. The combined treatment addressed primary tumors. Seek the missing appendix and complete the figure, outcome and study-overlap review. The [meta-analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC12578506/) also encountered through this route already has a [separate outcome check](../../2026-12-16-emc-tables/pool/README.md). Do not count the same trials twice.

[Seven comparisons](checks.csv) · [Scope](coverage.csv). Run `python -B check.py` here with an optional source directory. Keep the clinical study open. No pooled results in this packet support treatment recommendations.
