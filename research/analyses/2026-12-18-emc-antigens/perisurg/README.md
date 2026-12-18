---
id: DOC-EMC-ANTIGENS-PERISURG-20261218
title: Which surgical and imaging outcomes belong to people with EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Verify histology, perioperative outcomes and prognosis in mixed series and trace selected secondary claims.
scope: Twelve assigned records, including three earlier partial audits. Human review pending.
audience: [external reviewers, maintainers]
---

# Which surgical and imaging outcomes belong to people with EMC?

The clearest recoverable individual result comes from an ultrasound study. Two lesions labeled extraskeletal myxoid chondrosarcoma (EMC) reached the study's malignancy threshold by elimination. Neither a 31% wound complication rate nor a count of 60 cancer deaths can be assigned to EMC. Both describe mixed sarcoma cohorts.

## Recovering the wound protocol

[HYPORT-STS](https://pmc.ncbi.nlm.nih.gov/articles/PMC9817485/) Table 1 lists two EMC diagnoses among 120 people treated with preoperative radiation and resection. Figure 1 and Results distinguish 117 who completed the 120-day wound period, three earlier deaths without a preceding major wound event and a separate exclusion for melanoma in the local control analysis. The [follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC11695168/) belongs to this same trial. Keep the earlier [trial audit](../../2026-12-17-emc-panels/hyport/README.md) and [interval checks](../../2026-12-17-emc-intervals/radiation/README.md).

The [publisher's peer-reviewed appendix](https://ars.els-cdn.com/content/image/1-s2.0-S1470204522006386-mmc1.pdf) contains protocol 2018-0616 version 02. The cover adds one PDF page. We recovered the cited definition and statistical plan even though the PMC Word download returned HTML. File equivalence remains unverified.

* Protocol p. 25 Table 3 defines the 2 cm criterion as wound **length** when packing extends deep to the dermis. It separates prolonged dressing changes, wet graft dressings and protection of a healed graft with a dry dressing. The paper's Table 2 abbreviates these definitions. The protocol's §3.2.1 target of at least 60% without major wound complications holds even under the adverse assumption that all three early deaths count as failures. That leaves 80 of 120 against 72 required. The study had no concurrent randomized control.
* Pages 22–24 specify time to a major wound complication. Page 23 says to apply the stopping rule each month, then every two months. The latter agrees with the article and Table 2 heading. Scenario 2 has 0.039 early stopping probability at 0.322 wound risk. The article and protocol describe calibration at 0.10. A ceiling could explain this. If 0.10 were the exact probability and the 1,000 replications independent, the chance of 39 or fewer stops would be about 3.85 × 10⁻¹³. Actual implementation and timing remain unknown.
* The four exponential conversions and inverse gamma prior summaries on p. 23 check out. An earlier discrepancy in the variance of the historical beta summary does not establish what the simulator used. Page 24 plans Fisher tests for baseline comparisons. The published log-rank analysis uses times and censoring. The registry [NCT03819985](https://clinicaltrials.gov/study/NCT03819985) now lists 122 enrolled. Keep 120 for this analysis. No new EMC cases or individual events follow from that difference.

## Surgical prognosis and biomarkers

[Bordeaux study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13255587/) Tables 1–3 and [supplementary workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC13255587.1/cancers-18-01685-s001.zip) S2 and S6 include EMC under Other. Those 39 observations span many diagnoses. The report identifies no EMC-specific event.

* The first Results paragraph describes 86 deaths as due to disease. Table 1 and S2 assign **60 to the cancer, 19 to other causes and seven to unknown causes**. Even all seven unknowns would leave the disease total below 86. Figure 3A and B separately show overall and cause-specific survival.
* The 32 local recurrences include 24 first events. Adding nine isolated regional nodal progressions to those 24 explains the 33 locoregional events. Figure 3D compares fully mature tertiary lymphoid structure (fmTLS) status over five years. Table 3's adjusted hazard ratio of 2.68 compares high density with lower density or absence.
* The reported 76.0% and 60.2% give the fraction with complex genetics **within** the positive and negative groups. For fmTLS prevalence within complex and simple tumors, Table 1 gives 73/147 and 23/72. The association points in the same direction. Separately, 166/183 confirmed aggregates-positive cases gives 90.7% against 90.1% in Results.

[Jeonbuk study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12512546/) includes one surgical EMC observation in Table I. Retain the [earlier review of marker totals](../../2026-12-16-emc-tables/stains/README.md). Two cores per case, a death-derived threshold and pooled single-positive categories constrain interpretation. Figures 1–3 and Tables IV–VI provide no individual prognosis. The adjusted hazard ratios agree with their printed confidence bounds to rounding precision on a log scale. That internal agreement cannot settle the conflicting group sizes.

[PD-L1 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5505649/) Figure 1 labels two EMC positions. Table 2 gives one, Table 3 two. Across the 21 histologies Table 2 gives 49 in the size column but allocates 48 for each marker against 49 in the headers. Leiomyosarcoma alone has four entries with three classified. Omitting one EMC from testing cannot explain the whole discrepancy. A positive macrophage result in one EMC appears as 100% despite two infiltrated specimens. A separately evaluable subset is possible. The two tumor-negative results agree with the other positive histologies. Table 5 pools three chondrosarcomas with one death. Keep the subtype of that death open.

The [publisher supplement](https://ars.els-cdn.com/content/image/1-s2.0-S0046817714004572-mmc1.docx) addresses gastrointestinal stromal tumors. The second PMC Word file remains unavailable after publisher, PMC and Europe PMC checks. [Ogata's discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC9527174/) reference 6 was previously audited in [morphology-48](../../2026-12-17-emc-guidance/morphology/checks.csv). It supplies no linkage between Figure 1 labels and assay rows.

## Cases, imaging and treatment reviews

* [Ultrasound](https://pmc.ncbi.nlm.nih.gov/articles/PMC7905527/) Table I counts two EMC entries. Results following the ROC analysis identify the only three malignant lesions below 2.5 as myxofibrosarcoma, carcinoma metastasis and lymphoma. Thus both EMC entries must be among the 44 above or at threshold if the list is complete. Figures 3–4 give no exact individual score. [Table SI](https://pmc-oa-opendata.s3.amazonaws.com/PMC7905527.1/Supplementary_Data.pdf) requires at least three lesions per type. Report two lesions because 167 lesions came from 164 cases.
* [MRI](https://pmc.ncbi.nlm.nih.gov/articles/PMC11717864/) Table 2 has two EMC among 111 malignant single tumors. Table 4 identifies 104 of 111 by time to enhancement. Seven misses remain unassigned. Figures 1–3 show other diagnoses.
* [Shoulder surgery](https://pmc.ncbi.nlm.nih.gov/articles/PMC5577945/) Case 1 and Figure 1 identify a biopsy-supported EMC eroding adjacent bone. Distant staging was negative. The planned wide resection and posterior pedicled flap fit Figures 6–13. Figure 14 shows healing after four months without a case number. Figure 15 and sling rehabilitation belong to Case 2. Videos 1–9 were screened at one frame per second with title cards and a silence check. These clips illustrate surgery, including anterior rotation in captions 7–9. No further EMC outcome was apparent. The [earlier 33-person series](https://pubmed.ncbi.nlm.nih.gov/17294076/) does not identify this case in its abstract.
* [Novel Therapeutics](https://pmc.ncbi.nlm.nih.gov/articles/PMC11718850/) Table 1 gives an estimated June 2025 completion. [Registry NCT03277924](https://clinicaltrials.gov/study/NCT03277924) lists EMC in cohort 2 and actual completion in June 2024. The authors' historical view is unavailable. Table 2 reference 106 reproduces the [central six-month progression-free survival estimate](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) and both confidence limits. This downstream occurrence belongs with [kinase-39](../../2026-12-17-emc-outcomes/kinase/checks.csv). The pooled interval remains questionable. Preserve [response-10](../../2026-12-16-emc-tables/response/checks.csv) separately for response and median survival.

## Scope and remaining work

[SEER myxosarcoma study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8110404/) Methods give codes 9180–9249. Table 1 contains 115 bone and joint primaries among 356. Its Heart label compresses the Methods category corresponding to [SEER Soft Tissue including Heart](https://seer.cancer.gov/siterecode/icdo3_dwhoheme/index.html). Neither cardiac origin nor metastatic destination is resolved. Radiation totals fall short by 80 and chemotherapy totals by 36. [Figure 2a artwork](https://pmc-oa-opendata.s3.amazonaws.com/PMC8110404.1/OMCL2021-9999529.002.jpg) says under 50, the caption over 50. The caption's P below 0.008 disagrees with both age rows in Table 2. Hold clinical interpretation pending the exact selection, coding, analysis output and remaining citation evidence.

[Bone registry series](https://pmc.ncbi.nlm.nih.gov/articles/PMC6584356/) excludes extraskeletal sites. Its 24 myxoid cases have no explicit EMC identity. [Rare primary bone presentations](https://pubmed.ncbi.nlm.nih.gov/28249774/) caution against relying on anatomy alone. [Cutaneous review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10217064/) Table 1 is incidental taxonomy. [Young adult review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4803597/) Table 1 has molecular content, with TFC12 where the [original report](https://pubmed.ncbi.nlm.nih.gov/11156374/) names TCF12. Refer this spelling issue for nonclinical review.

Full public coverage proposed for HYPORT, Bordeaux, Jeonbuk, both imaging studies, shoulder surgery and Novel Therapeutics. PD-L1 and SEER myxosarcomas remain partial. The remaining three are scope decisions. Human review is pending throughout. Priority checks are the cause-of-death crosswalk and protocol calibration and actual monitoring schedule.

## Replay

See [plan](plan.txt), [checks](checks.csv), [coverage](coverage.csv), [linked passages](passages.csv) and [source receipts](sources.json). Run `python -B check.py` for arithmetic and ledger checks. Pass the receipt-keyed raw directory for SHA-256 checks and extraction from XML, JSON, spreadsheets, Word and PDF using Python 3.11+ and Poppler's pdftotext. Visual interpretation requires separate review. HTTP success includes some HTML download placeholders. Crossref update fields, Europe PMC correction links and citing titles revealed no linked correction to these findings. This screen does not establish that none exists or exhaust downstream reuse.
