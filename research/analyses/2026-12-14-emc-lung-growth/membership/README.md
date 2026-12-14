---
id: DOC-EMC-IMMUNOSARC-MEMBERSHIP
title: Do the four original IMMUNOSARC cases overlap the later cohort?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test whether the two enrollment periods can be treated as separate and which related reports supply direct information.
scope: Public GEIS-52 records for extraskeletal myxoid chondrosarcoma.
audience: [external reviewers, maintainers]
---

# Do the four original IMMUNOSARC cases overlap the later cohort?

**Treat the two recruitment periods as separate.** Both use [NCT03277924](https://clinicaltrials.gov/study/NCT03277924). The later trial explicitly followed a signal in the earlier group. Its rules would exclude everyone in the earlier progression-free survival chart. The public records cannot establish actual participant identity.

| Check | Evidence |
|---|---|
| Initial recruitment | [2020 report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/), abstract, Results p. 3 and Table 1. Accrual ran from May 2017 through April 2019. The phase II cutoff was February 27, 2020. Four EMC cases were in phase II and none in phase Ib. |
| Actual drug exposure | The Figure 3 caption identifies the 49 phase II efficacy patients. Statistical analysis on p. 2 requires induction with sunitinib and at least one dose of nivolumab for this population. This distinction matters because three of 52 eligible patients were outside it. |
| Subsequent recruitment | [2025 ASCO abstract 11513](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513), Background and Results. IMMUNOSARC II accrued 24 people with EMC from May 2020 to July 2024. The abstract reports 23 evaluable, a six-month PFS estimate of 77% and a separate count of 16/23. It does not explain how these measures relate. |
| Eligibility | [Version 8 protocol](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download), pp. 20–21, 26–27 and 32. Stage 2 allowed previous antiangiogenic drugs. Section 4.2.2 item 2 excluded previous antibodies against PD-1, including nivolumab. The [version 12 synopsis](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/b6420143-b15d-4e30-9970-f3d38a0d3f91/download), p. 10, retains the exclusion. Six later evaluable patients having previously taken antiangiogenic drugs does not show prior nivolumab. |

The July 3, 2020 protocol postdates initial recruitment to the second group. Its amendment history on p. 5 lists changes to the statistical section for version 8. The operative text at every site and date has not been verified. Dates alone establish different enrollment periods. The additional exclusion supports non-overlap if applied. Keep the results separate since the initial signal helped select the later cohort. Do not add a chart reading to the later numerator or use it to adjudicate trial success.

## A linked case without a cohort key

[Case 1, sections 2.1 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC10855420/), describes a participant in NCT03277924 with the authors' diagnosis of EMC and an unusual EWSR1–NR4A2 fusion. They describe treatment stopping after one year for severe neurotoxicity and clinical and radiological stability for 16 months. The subsequent metastasis was in the chest wall. No matched lung change is given.

There is a reason to resist assigning the case to the initial group. The 2020 article lists three toxicity discontinuations at cutoff, none for neurotoxicity. Five participants were still receiving treatment, so later discontinuation remains possible. Neither a shared registration nor the case report's phase I–II wording identifies a plotted bar. Do not count the case as an additional patient, assign a trial six-month endpoint, or assume the four cases had canonical NR4A3 fusions.

## Was the six-month count already stated?

**No explicit four-of-four statement was verified in the material inspected.** The [2020 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) gives one RECIST and two Choi partial responses among four. These use different criteria. [Later reviews](https://pmc.ncbi.nlm.nih.gov/articles/PMC10046205/) also [list EMC among responders](https://pmc.ncbi.nlm.nih.gov/articles/PMC12416487/). Their 48% six-month result describes the mixed cohort. The [correlative report](https://doi.org/10.1158/1078-0432.CCR-24-1782) has four supplementary tables about biomarkers. Their text and the five figure descriptions did not give an EMC-specific count.

[Source records](sources.json) include the earlier protocol checks, fresh queries and retrieved files. The 14 December search screened [46 Europe PMC records](discovery.csv) combining the disease, trial and drug names for relevant passages, with separate trial searches, 157 Europe PMC citing records and 187 OpenAlex citing records screened at title or abstract level. Counts overlap. The passage screen counts terms and their closest character distance in stripped text. Short distances point to sections to inspect. A missing match cannot rule out a relevant observation. For cached XML the locator is the article landing page. Four key article files were fetched again and matched cached digests. The [2018 phase I abstract](https://doi.org/10.1200/JCO.2018.36.15_suppl.11515) concerns the earlier phase. The [2019 phase II abstract](https://doi.org/10.1093/annonc/mdz283.002) was verified in metadata only. Publisher access failed. Full citing texts, meeting slides and posters remain incompletely checked. No novelty claim follows.

Keep the chart result as a descriptive extraction. Reopen with an explicit original subtype table, an author-provided cohort mapping or a trial report describing the applicable endpoint and review method for all four.
