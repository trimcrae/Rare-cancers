---
id: DOC-EMC-IMMUNOSARC-LINKS
title: A phase II citation that opens a phase I abstract
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Establish which source supports one partial response in EMC.
scope: Sunitinib plus nivolumab in the first IMMUNOSARC trial and two secondary reports.
audience: [external reviewers, maintainers]
---

# A phase II citation that opens a phase I abstract

**The patient with EMC who had a partial response is documented in the full phase II results. The link in an influential earlier summary leads to a different part of the trial.**

[Stacchiotti et al.](https://www.mdpi.com/2072-6694/12/9/2703) report one partial response by RECIST and two by Choi criteria among four people with EMC, citing reference 62. These are different methods of reading scans and may describe the same people. The reference names the 2019 phase II soft tissue sarcoma cohort. Its CrossRef link in the publisher HTML and [PDF, page 13](https://pmc-oa-opendata.s3.amazonaws.com/PMC7563993.1/PMC7563993.1.pdf#page=13) and the DOI in [PMC XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC7563993.1/PMC7563993.1.xml) point to the [2018 phase I abstract](https://doi.org/10.1200/JCO.2018.36.15_suppl.11515). It describes 16 participants and 14 evaluable, with no explicit EMC result. The later study's Table 1 puts zero EMC cases in phase Ib and four in phase II. The review's deposited Crossref metadata give the 2019 citation without a DOI on this entry. We cannot tell how the mismatch arose.

The matching meeting record is [2019 abstract 1669O, v684](https://doi.org/10.1093/annonc/mdz283.002). Its [indexed text](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1093/annonc/mdz283.002?fields=title,abstract) uses ECM for this diagnosis and confirms four participants, but does not assign RECIST or Choi responses by subtype. The proceedings presentation could contain more. For the one RECIST response, cite the [full report, PDF p. 4](https://europepmc.org/articles/PMC7674086?pdf=render). Neither the overall response nor the enrollment count specifies lung change.

## One treatment row combines numbers that need different explanations

[Husain et al., Table 2 and references 56 and 64](https://pmc.ncbi.nlm.nih.gov/articles/PMC10166169/) refer twice to abstract 1669O. The prose about sunitinib and nivolumab matches its interim survival rates. The table lists a 9.3% response rate, median progression-free survival of 5.9 months and partial responses in four diagnoses, including EMC.

| Published phase II assessment | 2019 meeting abstract | 2020 full report |
|---|---:|---:|
| Central RECIST assessments | 43 | 46 |
| Complete plus partial responses | 1 + 3 | 1 + 5 |
| Overall response rate | 4/43 = 9.3% | 6/46 = 13.0% |
| Six months without progression by local review, estimated | 50% | 51% |
| Median progression-free survival | 5.9 months | 5.6 central, 6.0 local |

Three partial responses cannot by themselves cover four distinct diagnoses. The interim Choi assessment instead had 19 partial responses among 31, without the needed subtype breakdown in the retrieved abstract. In the final central RECIST analysis five partial responses occurred in exactly those four diagnoses, including one in EMC. The overall 9.3% fits the earlier data. These records can be reconciled by separating data cuts and assessment methods. This is different from the [complete-response discrepancy](../companion/README.md) for doxorubicin and pembrolizumab.

**Research decision.** Keep one confirmed source of a phase II RECIST category for EMC. Preserve the two Choi responses as a secondary report until the meeting presentation or a subtype-specific primary analysis is available. Do not add the two abstracts as extra cohorts. Retrieve the presentation before attributing a method or date to the four subtypes in the review. This was a single-arm study with no randomized comparator.

[Question and timing](plan.txt) · [Sources](sources.json). The 2018 abstract used [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1200/JCO.2018.36.15_suppl.11515). The 2019 text came from a previously archived Semantic Scholar response. The conference website was inaccessible. Run `python -B check.py` to check counts or add `../raw` with the public snapshots to verify the actual PDF link destination, HTML, XML and source passages. Human review is pending.
