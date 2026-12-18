---
id: DOC-EMC-PRIOR-MINAMI-20261218
title: How many patients with invasion already had metastatic disease?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Test the chronology of spread, survival by site and conflicting tables in the Minami cohort.
scope: One surgical series, cited comparisons and targeted transmission checks. AI review only.
audience: [external reviewers, maintainers]
---

# How many patients with invasion already had metastatic disease?

**Two of ten had distant metastases at their first visit.** [Minami and colleagues](https://ar.iiarjournals.org/content/40/2/1035) classified all ten patients with barrier invasion as having distant metastases after surgery. Their [Table III](https://ar.iiarjournals.org/content/anticanres/40/2/1035/T3.medium.gif) therefore supports eight positive postoperative observations among the eight initially classified M0. Seven of 25 without invasion also had postoperative metastases. Six of those 25 were M1 at first visit, so one to seven of the remaining 19 were positive after surgery.

The association persists across those bounds. The report does not distinguish first spread after surgery from disease already present by surgery, persistence or further spread. Treatment varied with stage and follow-up ranged from 0.2 to 20 years. The data cannot establish that invasion caused metastasis or determine a monitoring schedule.

## Three discrepancies in the journal PDF and online tables

Compare [pp 1036 and 1038](https://ar.iiarjournals.org/content/anticanres/40/2/1035.full.pdf#page=2) with the publisher images.

* [Table I](https://ar.iiarjournals.org/content/anticanres/40/2/1035/T1.medium.gif) reports 9.3% local recurrence and [Table II](https://ar.iiarjournals.org/content/anticanres/40/2/1035/T2.medium.gif) gives 8.5%. Both give three patients among 35, or 8.6% to one decimal place. This is a crude proportion.
* Table III gives eight higher-grade patients without invasion alongside 51.4%. The grade and invasion totals independently imply 18 if the other cells stand. That count reproduces the percentage and approximately reproduces the reported test.
* **Withhold the site-specific survival estimates.** Table II gives 89.2% at five years for seven trunk patients. Under the stated Kaplan–Meier approach, the first death leaves at most 85.7% survival in seven. With no deaths the estimate stays at 100%. Transposing the limb and trunk survival pairs passes separate numerical checks with allowance for truncation. Only the original output could establish the correct labels.

[Figure 2](https://ar.iiarjournals.org/content/anticanres/40/2/1035/F2.large.jpg) supports the reported overall and initial-stage landmarks at plot resolution. The curves cross late. The stage comparison gave p = 0.07. The [earlier 23-patient series](https://pubmed.ncbi.nlm.nih.gov/22678528/) supports the cited overall estimates. Its abstract cannot confirm stage-specific overall survival. [Tateishi’s imaging table](https://link.springer.com/article/10.1007/s00256-005-0021-0/tables/1) distinguishes local extension, bone and vessels. Their counts may overlap.

## Scope and replay

The [checks](checks.csv) and [coverage](coverage.csv) cover the February 2020 original, including both figures and three tables. No linked correction surfaced on the article, [PubMed](https://pubmed.ncbi.nlm.nih.gov/32014950/), Europe PMC or Crossref. These are AI findings awaiting human review. No official correction is implied. The [receipts](sources.json) include one Europe PMC record per distinct cited source keyed by ep plus PMID. The two references to Meis-Kindblom count once. Citation checks use abstracts where indicated. Four of six identified incoming passages remain unavailable. The [case report](https://doi.org/10.36347/sjmcr.2024.v12i08.031) and [biomarker paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374579/) do not repeat these conflicting rates in the passages checked. No wider transmission inference follows.

Run `python -B check.py` offline or add the raw directory as the argument to check receipt hashes and printed PDF cells with pdftotext. The script enumerates decreasing integer risk sets at deaths for each row, with gaps allowing censoring and consecutive risks allowing tied deaths. It permits up to eight deaths, testing five and ten years together within each row. Tolerances of 0.05 and 0.1 percentage point test precision sensitivity. Neither separate feasibility nor a possible transposition reconstructs individual records.

**Next step.** Independently check the three table conflicts and recover original survival output and dates relative to surgery. Revisit the four unavailable citation passages and prior stage estimates before any claim of transmission or replication. The numerical corrections and timing distinction merit verification. No clinical recommendation or literature-wide rate follows from this one cohort.
