---
id: DOC-EMC-TREATMENT-20261217
title: Can we reconstruct the reported treatment outcomes in EMC?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Identify defensible treatment, safety and diagnostic interpretations and prioritize independent source checks.
scope: Public clinical and research reports, linked claims and mixed comparators under the dated EMC review.
audience: [external reviewers, maintainers]
---

# Can we reconstruct the reported treatment outcomes in EMC?

**Five people are described as having stable disease after starting second-line treatment in the 2020 two-center series.** Fourteen started. The report gives 46.1% disease control among assessable patients. Neither the reported outcomes nor simply excluding one person reconstructs that figure. This affects a number a reader might use to judge what a later line of therapy can achieve. Stable disease means no qualifying change in tumor burden during assessment. It does not mean the tumors shrank or establish how much the treatment helped.

## What can be quoted?

The proposed readings below require independent verification. Only the linked mixed-sarcoma graph has a demonstrated public correction in this set of new checks. [All 265 comparisons](evidence.csv) include locators, original claims, challenges, guidance and issue links. [The report list](reports.csv) distinguishes new comparisons from earlier work. Neither a repeated discrepancy nor a corrected figure in a contextual source creates another EMC error.

| Published result or interpretation | What the source supports | What still matters |
|---|---|---|
| [Chiusole, pp 3–4](padua/README.md), 46.1% second-line disease control | The groups contribute 0, 2, 2 and 1 documented controls among 3, 3, 7 and 1 starters. Five of 14 is 35.7% using everyone who started. Five of 13 would be 38.5%. Only 6/13 truncated to one decimal gives 46.1% with at most 14. | One trabectedin outcome remains unspecified. The extra control and omitted assessment needed for 6/13 are unexplained. Withhold a corrected response percentage. |
| Same report, 50% first-line control and 60% with first-line anthracyclines | Nine of 18 fits the reconstructed evaluable group. The anthracycline subset has six of ten, one partial response and five stable. [A review carries this distinction forward](reuse/passages.csv). | Twenty started first-line therapy, 11 with anthracyclines. Preserve the smaller evaluable denominators. No lung-specific response rate. |
| Same report, prognosis with solitary lung metastases | Figure 4 groups by location. There could be more than one nodule in lung-only disease. Text gives 22 lungs and Table 1 gives 23 among 26 with spread. The curve favors 22 under assumptions. | No independent survival advantage for a single nodule follows. A suspected statistical conflict was withdrawn. Allowing event ordering within plotted years can reproduce P=.137. |
| [Remiszewski review](trials/README.md), approximately 10–20% chemotherapy response | Its cited surgical case supplies no response percentage. The four first-line references checked also cannot establish how often doxorubicin plus ifosfamide was used together up front. | A support problem leaves the true rate open. One complete responder in the underlying McGrory report was disease-free at six years. A partial responder later relapsed and died, a distinction lost in Han's discussion. |
| [Menezes, Table 2](reuse/README.md), limited chemotherapy response in young patients | No measured chemotherapy response in this case. The exact cited pages match a different tumor. The closest EMC study enrolled adults aged 38–69 at treatment. | Seek the intended reference before quoting a pediatric conclusion. The clinical report and Figure 3A both give negative synaptophysin despite later ambiguous language. |
| [Prolonged lung course](reuse/checks.csv), nearly ten years from spread | The dates imply about eight and a half years from lung detection. Stable scans occur on treatment and during palliation. The cited 25% concerns courses in Drilon, with no separate patient fraction demonstrated. | No paired diameters to verify growth between specific scans. The 17.6 and 7.9 month pazopanib medians belong to conventional chondrosarcoma in a trial excluding EMC. |
| [HYPORT](compare/README.md), age-specific 120-day wound risks of 38% and 35% | The two age strata require at least 43 events under the stated censoring and rounding assumptions. The trial reports 37. Thirteen other table comparisons pass the necessary bounds individually. | Verify final version and dates of censoring. These are mixed sarcoma safety data. Only two participants had EMC. |
| [Japanese database](tokyo/README.md), four EMC diagnoses and a pooled trabectedin outcome | At most three of the residual treatment entries could be EMC under the shared grouping assumptions. Zero is possible. The source code uses DBSCAN in a branch described as hierarchical clustering. | Verify patient membership and code version. No EMC treatment rate. Keep the second cohort's panel discrepancy in a different histology separate from its six EMC labels. |
| [Aigner Table 2](matrix/README.md), aggrecan absent in ten of 14 | Ten is reproducible outside cartilage. Including the split cartilage area changes the count to nine. Cells without staining and tumors with no staining are different units. | State the area scored. Check downstream S100 thresholds. [Two contextual studies](fusion/README.md) provide no separable EMC evidence despite linked methods. |
| [NETSARC figure correction](notice/README.md), published erratum with the parent title | The notice confirms the original overall-survival panel duplicated a local-relapse panel. The current panels differ. Chiusole cites the study in a discussion of surgical margins. | No evidence the EMC authors relied on that duplicated survival curve. Keep parent and notice linked as exclusions. This notice says nothing about the separate 2013 EMC analysis. |

## Progress since the local treatment packet

| Measure | [Previous](../2026-12-17-emc-local/README.md) | Current |
|---|---:|---:|
| Known records with paired AI readings | 3,675 | 3,835 |
| Pending | 3,316 | 3,463 |
| Partial | 300 | 299 |
| Fully audited by AI | 45 | 53 |
| Inaccessible | 2 | 2 |
| Excluded | 12 | 18 |
| Records with checks | 354 | 365 |
| Claim checks | 3,157 | 3,422 |
| Reports with independent human verification | 0 | 0 |

**Eight audits finished.** Four were partial (Chiusole, Han, Aigner and the earlier C-CAT report). Four were previously pending (Bacchetti, Carnio, Menezes and Motsatsa Mosolino). One partial report moved to excluded. Four pending records moved to partial. [Screening](screen/README.md) covers all 160 additions, including 28 [Japanese leads](compare/japan.csv). Four additions and one other previously pending record were excluded. Two of the six exclusions were resolved from full source comparisons without separate claim rows.

The [live tracker](../../emc-review-progress/README.md) counts **71 of 3,835 known records resolved by AI (1.85%)**, comprising 53 full audits and 18 exclusions. The 3,764 still open include undetermined and inaccessible records. This measures resolution of the current list. The number of eligible EMC papers is unknown. Do not infer the fraction of eligible literature audited, an error rate or a time to completion. The manuscript remains in evidence collection.

## Verification and next step

[Plan](plan.txt) and [protocol](../2026-12-16-emc-systematic/protocol.md) retain both 16 December amendments, the 15 December 2026 cutoff and 2,930 frozen candidates. [Discovery](additions/README.md) tracks searches and versions. Linked references and mixed sources are assessed for their bearing on the claims. Unread sections and missing applicable supplements keep a paper open. A complete audit can still identify questions the public report cannot settle. No independent human review is implied.

Reproduce this packet from its directory with Python 3.12 and dependencies including lxml, Pillow, Poppler, openpyxl and XlsxWriter. Run `python -B replay.py` for the recorded evidence and `python -B replay.py /archive` to add checks against the corresponding original files under each section's raw directory by receipt key. Receipts include public URLs and hashes. Public content can change. Full texts stay outside the repository. Build the cumulative workbook with `python -B workbook.py /tmp/EMC-treatment.xlsx`. Keep [the 19 new questions](priorities.csv) separate from completed verification.

Next finish the later Japanese panel study and the mixed trial safety analysis, then check the remaining review claims against original treatment denominators. The [handoff](handoff.txt) lists specific sources and reversal tests.
