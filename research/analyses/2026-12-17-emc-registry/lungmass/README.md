---
id: DOC-EMC-REGISTRY-LUNGMASS-20261217
title: Can a negative S100 stain distinguish two lung tumors?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check the evidence for excluding EMC in a pulmonary tumor and verify outcomes in the same comparison.
scope: A historical pulmonary EMC diagnosis, a full report on a mimic with substantive EMC claims and selected later comparisons.
audience: [external reviewers, maintainers]
---

# Can a negative S100 stain distinguish two lung tumors?

**Some genetically supported EMCs test negative for S100.** This matters because a lung tumor can resemble another rare cancer, primary pulmonary myxoid sarcoma (PPMS). The stain alone cannot settle that distinction. Nothing here establishes a mistaken diagnosis in an individual patient.

## What the sources actually support

[Chen and colleagues](https://doi.org/10.1186/s13000-020-00930-2) say on p4 that EMC expresses S100 at least focally. Table 3 on p9 lists a positive stain as a distinguishing feature. The strongest charitable reading is a typical pattern. A requirement for some staining fails against these observations.

- [Flucke, Tables 3 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3371325/) give matching case numbers. Both 13 and 15 lack S100 staining and have an NR4A3 rearrangement. Case 14 has a failed molecular assessment and does not enter this pair.
- [Agaram, immunohistochemical results](https://pmc.ncbi.nlm.nih.gov/articles/PMC4015728/) give eight negative, five focal and one diffuse result among the 14 with staining in a series of 26. [Oliveira, Table 3](https://www.nature.com/articles/3880161.pdf) also reports just three positives among 18 tested. The studies used different selections and assessments. Keep them separate.
- Chen Table 2 includes one focal positive in 26 PPMS rows. That tumor lacks the specified fusion result supporting PPMS. Among 18 rows labeled fusion positive, 17 are negative for S100 and one lacks a result. This supports a usual pattern on the PPMS side. These reports cannot give a diagnostic accuracy estimate.
- [Hanawa, p4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11999799/) later invokes both a negative stain and no previous soft tissue tumor to exclude EMC. Those reasons leave uncertainty. The report also describes morphology and molecular assessment. Its own row on p5 gives an EWSR1 rearrangement without direct fusion testing. The text cites a different source near the differential and includes Chen elsewhere. Shared reasoning does not establish borrowing.

## Check the disease before counting the outcomes

This chain started with [Zhou](https://doi.org/10.1186/1746-1596-7-112), an account of severe anemia without hemoptysis. [Prior work](../../2026-12-16-emc-landmarks/anemia/README.md) traced the symptom chronology. Figure 7 shows focal staining. [Agaimy, Table I on p265](https://www.polishjournalofpathology.com/pdf-76574-136935?filename=EWSR1-fusion-negative--SM.pdf) includes that historical EMC label among pulmonary myxoid tumors without a new molecular result. Keep one patient with uncertain classification and primary site. The original virtual slide remains inaccessible. Both exact archive captures are redirects, to an error page in 2014 and a general landing page in 2023. The report stays partially audited.

Chen's own pulmonary case had surgery and 38 months without reported recurrence. Two other **PPMS** outcomes in Chen Table 2 differ materially from their sources. Keep these comparisons outside EMC outcome estimates and any count of errors in EMC results.

| Table 2 row | Printed interpretation | Comparison with the original |
|---|---|---|
| 22 | No evidence of disease at 36 months | [Prieto-Granada abstract](https://pubmed.ncbi.nlm.nih.gov/28449608/) gives persistent disease at 36 months and hospice discharge. The matching source is reference 3. The cited reference 4 predates this case. |
| 25 | Surgery and no evidence of disease at 23 months | [Agaimy p262](https://www.polishjournalofpathology.com/pdf-76574-136935?filename=EWSR1-fusion-negative--SM.pdf) describes bronchoscopic biopsies, palliative drugs and radiation, suspected cerebellar spread and survival with disease at 23 months. Counting a biopsy as surgery would leave the status discrepancy. |

Correcting only those labels reduces 16 entries beginning with no evidence of disease to 14. Seven lack follow-up. Three describe metastasis, including one with a later disease-free assessment. [Jeon](https://pubmed.ncbi.nlm.nih.gov/25134518/) verifies contralateral lung metastasis after seven months. The separate 72 months in Chen starts after metastasis removal. Cases may recur across source papers. These counts cannot produce a survival probability.

[Miao Table 2 row 39](https://pmc.ncbi.nlm.nih.gov/articles/PMC10904531/) repeats the favorable three-year label. [Xu Table 1 row 24](https://pmc.ncbi.nlm.nih.gov/articles/PMC12711458/) has a likely match without individual attribution. Hanawa's rows 19 and 22 preserve disease present for both cases. Neither a citation nor similarity establishes who used whose extraction. Review of those three later reports remains partial.

## Coverage and reproduction

The 15 December 2026 cutoff is unchanged. This AI review covers every section, result, table, figure and available supplementary listing for Chen. Independent human review is pending. [Coverage](coverage.csv) records uncertainty even where the entire article was examined. Crossref update lookups for Chen, Zhou and the [incidental anemia citation](https://pmc.ncbi.nlm.nih.gov/articles/PMC4426778/) yielded no linked corrections. That last study examines iron administration and contains no attributable EMC observation, substantive EMC claim or research material under either scope amendment. Its general anemia statement on p3 cites Zhou.

[Checks](checks.csv) and [row extraction](rows.csv) retain both discrepancies and agreements. [Reference comparisons](passages.csv) distinguish title, abstract and full report evidence. [Incoming citations](forward.csv) retain 32 OpenAlex links and one additional Semantic Scholar lead, including topic mismatches and inaccessible contexts. [Receipts](sources.json) preserve exact requests, hashes when captured, failed attempts and prior cache dates. No formal correction is claimed.

Run `python -B check.py` here. With the archived public inputs, lxml and PyMuPDF, run `python -B check.py /path/to/archive/lungmass/raw` to verify hashes, re-extract all 26 rows and test the key source comparisons. The next priority is independent review of the matched stain and rearrangement columns, then the two source outcomes and overlapping rows in [Thway](https://pubmed.ncbi.nlm.nih.gov/21997693/) and [Nicholson](https://pubmed.ncbi.nlm.nih.gov/10564385/). Retry Zhou's virtual slide if an alternate archive or accession surfaces.
