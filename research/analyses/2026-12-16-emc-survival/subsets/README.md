---
id: DOC-EMC-SURVIVAL-SUBSETS-20261216
title: Can surgical margin results be assigned to the EMC case?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Verify three reports with hidden EMC enrollment and audit the surgical series.
scope: Mixed populations, two recurrence endpoints and the limits of individual attribution.
audience: [external reviewers, maintainers]
---

# Which estimate describes distant recurrence?

**[Chen et al.](https://doi.org/10.1186/s12957-024-03380-y) include one person with EMC. Their individual outcome is unknown.** The 52 patients had localized extremity sarcomas, limb-sparing surgery and postoperative radiotherapy at Chang Gung in 2004–2015. [Table 2, last row](https://pmc.ncbi.nlm.nih.gov/articles/PMC11046795/#Tab2) puts the EMC case in grade I and R1. The study defines R1 as within 1 mm of the inked edge and R0 as at least 1 mm clearance. The exact gap and whether tumor touched ink remain unknown. These findings cannot guide a margin choice for EMC.

## Human verification targets

Read the paragraph split across [PDF pp. 3 and 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC11046795.1/PMC11046795.1.pdf#page=5) continuously. The distant recurrence analysis switches to the word “local” after the page break, then repeats the adjusted estimate from the earlier local analysis even though it specifies the distant model's adjustment for both location and grade.

| First event from surgery | R1 vs R0 crude counts | Unadjusted hazard ratio | Best supported adjusted hazard ratio, 95% interval | Sources |
|---|---|---|---|---|
| Local recurrence | 4/35 vs 6/17 | 0.39 | 0.59 (0.15–2.30), p = 0.444 | Tables 1 and 3, Figure 1A |
| Distant recurrence | 14/35 vs 7/17 | 1.07 | 2.07 (0.75–5.74), p = 0.161 | Tables 1 and 4, Figure 1B |

**Proposed repair.** In the distant recurrence paragraph, use “distant” and report the Table 4 estimates above. This moves the point estimate across 1. Both adjusted intervals allow lower or higher hazards. No formal noninferiority margin is specified. The records and fitted models would be needed to check the underlying analysis. Local and distant events can overlap. Distant includes all other sites, with no site-specific breakdown.

**Rejected suspicion.** Although the abstract names R0 first in the Results, both pairs of percentages match Table 1 in R1 then R0 order. Fisher's exact p = 0.062 and Pearson's p = 0.935 reproduce. The smaller local p under Pearson's test would use a different method from the footnote. Separately, Table 1 gives 20.6% for grade I. All histology cells in Table 2 support 13 + 2 = 15 of 52, or **28.8%**.

## What the curves can show

[Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11046795.1/12957_2024_3380_Fig1_HTML.jpg) is labeled Kaplan–Meier. Seven distinct post-baseline survival levels are visible in **each** color in panel A. Four first events in R1 and six in R0 permit at most four and six drops respectively in ordinary separate Kaplan–Meier curves. Ties can reduce this bound. Censoring cannot raise it.

A possible explanation is a plot from adjusted proportional hazards models. At shared times the ratio of log survival in R1 to log survival in R0 would then approximate the corresponding hazard ratio if other covariates are fixed. Reading six pairs of plateaus in A and five in B gives 0.577–0.587 and 2.061–2.107, close to the annotated estimates. The two p-values also match the adjusted rows. The plot method needs confirmation. Do not use the displayed probabilities as raw group survival or the p-values as independently verified log-rank tests. No event dates or risk counts permit full replication.

## Sources and follow-through

The 26 April 2024 article, publisher HTML and PMC PDF agree on the conflicting sentence. No supplement surfaced for Chen or Longhi in the XML, and no linked Chen correction surfaced in PubMed XML, Europe PMC or Crossref updates. Among six indexed citing records returned by Europe PMC, three full texts were checked. [Mendez-Guerra, ref 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC13406708/), [Ene, ref 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12147584/) and [Cai, ref 46](https://pmc.ncbi.nlm.nih.gov/articles/PMC13305618/) cite general surgical, clinical or radiation claims. None of those passages repeats the conflicting estimate. Leave the other three open.

[Screening](screening.csv) also confirms two previously located reports without adding new cases to their earlier counts.

- [Longhi Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11544818/#cancers-16-03593-t002) separates five EMC among 51 soft tissue patients from five bone chondrosarcomas. [Earlier analysis](../../2026-12-15-emc-lung-rt/italy/README.md) addresses the comparison table.
- [Woll p. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10628187/) documents an angiosarcoma recruit reclassified to EMC and excluded from primary efficacy evaluation. The [supplement p. 48](https://pmc-oa-opendata.s3.amazonaws.com/PMC10628187.1/41416_2023_2416_MOESM1_ESM.pdf#page=48) and [EU record](https://www.clinicaltrialsregister.eu/ctr-search/trial/2008-006007-23/results) support initiation counts. [Earlier analysis](../../2026-12-15-emc-criteria/paired/README.md) distinguishes likely exposure from outcomes.

AI review after prior screening. Have a human independently transcribe the split paragraph, tables and curves before adjudication. Run `python -B check.py` with SciPy. Adding a raw archive path and Pillow checks [source hashes](sources.json), color coordinates, XML cells and feasibility of all 21 numeric hazard rows under rounded two-sided log-Wald inference. See [checks](checks.csv) for remaining uncertainties.
