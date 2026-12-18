---
id: DOC-EMC-ANTIGENS-THERAPY18-20261218
title: Which treatment outcomes can be linked to EMC in four mixed studies?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Trace diagnosis, receipt and response through trial flow diagrams, figures and supplementary files.
scope: Four mixed clinical reports with an extraskeletal myxoid chondrosarcoma entry.
audience: [external reviewers, maintainers]
---

# A small target decrease and two bounded response assessments

These four reports each mention one extraskeletal myxoid chondrosarcoma (EMC). Only one shows a target measurement labeled by histology. No report gives a patient-specific fusion result. Study participation could overlap. Keep the reports separate and avoid pooling them into a response rate. AI review, human verification Pending.

## TNT shows about a 4% fall at week six

[Table 1 and efficacy results](https://pmc.ncbi.nlm.nih.gov/articles/PMC10206273/) identify one EMC in 50. The [original Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10206273.1/fonc-13-1116937-g001.jpg) places “Extra myx chondro” between nonuterine leiomyosarcoma and Ewing. In the 798 × 462 image the bar near x = 654 extends about 14 pixels below zero. The 20 percentage point interval spans 69 pixels. Read this as a rough change in the sum of target diameters. Figure 2 has no histology key. The authors call week six best for everyone except three partial responders, all with other diagnoses. New lesions or other progression can coexist with a falling target sum. **Stable versus progressive disease remains unresolved.**

The 39 evaluable participants completed a first cycle of trabectedin, nivolumab and talimogene laherparepvec with follow-up imaging. Every Table 3 row has positive counts for all three. Its row order has no stated link to the waterfall. Methods describe trabectedin 1.2 mg/m² every three weeks and nivolumab 3 mg/kg every two weeks. The article title names the [TNT registry](https://clinicaltrials.gov/study/NCT03886311) which describes 240 mg nivolumab and permits untreated participants. The published sample required prior therapy. The registry snapshot cannot establish the version used or actual individual quantities.

Table 2.0 lists 29 stable cases with a surgical footnote. Including the resected rhabdomyosarcoma as stable can reconcile this with 30 in Results and 84.6% disease control. Neither the surgical remission nor pooled survival can be assigned to EMC. Compare the abstract’s severe anemia and alanine aminotransferase percentages with Table 4 and DataSheet 1 Appendix A. Counts differ even when restricted to trabectedin. Check event versus participant units before using either series.

## Selumetinib plus pembrolizumab narrows the possible outcomes

[Table 1, footnote c](https://pmc.ncbi.nlm.nih.gov/articles/PMC11164811/) places EMC among 14 people in the 125 mg group. The regimen used oral selumetinib twice daily on days 1–14 of each 21-day cycle with pembrolizumab 200 mg every three weeks. [Registry flow](https://clinicaltrials.gov/study/NCT03833427?tab=results) and the arm’s minimum one cycle and one pembrolizumab dose support exposure. Individual reductions and duration are unknown.

- Table 2 records a treatment-related adverse event in 14 of 14 and none fatal. That includes EMC by deduction. Neither event type nor severity can be assigned.
- Table 4 covers all 14. The single partial response was anaplastic thyroid carcinoma. Seven were stable and six progressed. The three target reductions of at least 30% in this arm occurred in thyroid, pancreatic and cervical cancers. **EMC therefore had stable or progressive disease as best response** if the arm membership and labels hold. [Online Resource 4A–C](https://pmc-oa-opendata.s3.amazonaws.com/PMC11164811.1/10637_2024_1428_MOESM1_ESM.pdf#page=8) supplies no diagnosis key for an exact change, duration or biomarker link.

## Axi-STS supports treatment initiation after accounting for exclusions

[Results and Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10628187/) show one angiosarcoma entry reclassified by local review including molecular histology. The other excluded entry had undersized nodal disease. [Registry eligibility](https://www.isrctn.com/pdf/ISRCTN60791336) lists chondrosarcoma among exclusions. The revision explains why this case appears in trial flow.

The abstract gives 38 angiosarcoma and 37 leiomyosarcoma recruits. Table 1, Results and the diagram give 39 and 36. [Supplementary appendix 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10628187.1/41416_2023_2416_MOESM1_ESM.pdf#page=48) gives 38, 35, 34 and 31 starters. Only one of 39 in the first stratum failed to start and Figure 1 separates that person from the two exclusions. Starting axitinib is strongly supported by subtraction. The planned 5 mg twice daily does not establish actual dose. The safety paragraph uses “started” for 136 after exclusions. Removing 15 early stops gives 121 assessed at week 12. Neither analysis supports an EMC outcome.

The Figure 2 caption reverses partial response and progression thresholds. Check protocol Appendix 3, printed p. 42, against the dotted lines. Target response requires at least 30% decrease from baseline. Target progression by growth requires at least 20% above nadir and at least 5 mm absolute increase. This caption problem alone does not show that investigators misclassified a response.

## Pooled checkpoint analysis establishes receipt only

[Methods and Table 1 note a](https://pmc.ncbi.nlm.nih.gov/articles/PMC13283910/) require at least one checkpoint inhibitor dose. The seven histology rows sum to 321. Within the ultra-rare row the named counts total 23 plus ten singletons, including one EMC, leaving one of 34 unexplained. Preserve the explicit case count.

[Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13283910.1/CAM4-15-e72066-s001.docx) lists 84, 20, 30, 32, 28, 13 and 44 participants. Their sum of 251 could reflect earlier study snapshots. For example [NCT03069378](https://clinicaltrials.gov/study/NCT03069378) now gives 41 versus 20 there. The description of seven phase II studies also conflicts with reference 12 and [NCT04242238](https://clinicaltrials.gov/study/NCT04242238), both calling the study phase 1b. Neither the registries nor major histology analyses in Tables S6 and S8 identify the EMC regimen, concomitant drugs or outcome. Keep parent-study linkage open and avoid duplicate counting. Constituent publications have not all been independently audited here.

## Replay and review

Run `python -B check.py` here for packet checks. Add the path to the courses18 raw cache for source replay with Pillow and Poppler pdftotext. [Shared receipts](../courses18/sources.json) cover the four reports, figures, supplements, PubMed and Crossref metadata and trial snapshots. No correction link surfaced in the captured metadata. See [coverage](coverage.csv) for remaining uncertainties and [checks](checks.csv) for contextual conflicts. Review the TNT label and the Axi-STS exclusion flow independently before using either inference. Seek matched trial denominators for the pooled series.
