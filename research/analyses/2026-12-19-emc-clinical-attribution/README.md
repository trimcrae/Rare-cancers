---
id: DOC-EMC-CLINICAL-ATTRIBUTION-20261219
title: Which cemiplimab dose did the fatal EMC case receive?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Compare the exposure accounts, separate safety and efficacy endpoints and record the limits on interpreting one fatal event.
scope: Packet 58. Five existing Tier 1 reports and two linked reassessments. Literature through 15 December 2026.
audience: [maintainers, external reviewers]
---

# Which cemiplimab dose did the fatal EMC case receive?

**The published accounts disagree.** The escalation paper assigns a fatal neurologic event to **10 mg/kg every two weeks**. It explicitly identifies the earlier case report, which says the patient began **3 mg/kg every two weeks**. The individual infusion history is unknown. This matters because the trial recommended 3 mg/kg or equivalent for further evaluation. These publications cannot establish whether the event occurred at that dose.

[Side-by-side evidence](corrections.csv) · [All checks](evidence.csv) · [Independent challenges](challenge.csv) · [Decisions](decisions.csv) · [Coverage](coverage.csv) · [Tracker](../../emc-review-progress/README.md)

## One event, two published doses

| Original source | What the source establishes | What remains uncertain |
|---|---|---|
| [Case report, p118 across the two columns, pp119–120](https://pmc.ncbi.nlm.nih.gov/articles/PMC5759826/) | REGN2810 (cemiplimab) began at 3 mg/kg every two weeks in NCT02383212. Symptoms developed around infusions four and five. | No public infusion log. The case alone cannot establish dose at every visit. |
| [Archived trial](https://web.archive.org/web/20261124031116/https://aacrjournals.org/clincancerres/article/26/5/1025/83084/First-In-Human-Study-of-Cemiplimab-Alone-or-In), Results, first and final paragraphs under Treatment-emergent adverse events, reference 9 | A discontinuation at 10 mg/kg and a fatal anti-HuD event after five doses in an explicitly identified EMC patient. The authors refer directly to the earlier report. | No explanation for the dose difference and no explicit correction of the earlier account. |
| [Trial](https://doi.org/10.1158/1078-0432.CCR-19-2609), Methods after Table 1 and [appendix](https://ndownloader.figshare.com/files/39928454), Tables 1–3 | No escalation within a patient was permitted. The documented first-dose deviation involved 1 instead of 10 mg/kg. The study records one fatal event at 10 and zero at 3. | Assignment and administration can differ. The unnamed deviation does not explain 3 mg/kg. Age, sex and prior treatment fit either group. |
| [FDA review, printed pp95–96 and 121](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2018/761097Orig1s000MultidisciplineR.pdf) | A matching five-dose EMC history, grade 3 illness on day 59, deterioration, permanent discontinuation and death. The narrative relates bronchopneumonia to underlying limbic encephalitis. | No individual dose. Baseline anti-HuD supports a possible underlying paraneoplastic illness. The drug could have contributed. |

**Adjudication.** One Major finding, `cemiplimab-emc-dose`, supported by two publications. The FDA narrative corroborates the history without settling exposure. Keep the trial's published assignment when reproducing its tables. Do not move the event to another group or infer a dose relationship, causation or an EMC event rate. The [earlier assessments](../2026-12-19-emc-available/README.md) lacked the main trial passage. The direct citation resolves the linkage question in av41-21-03 and av41-53-01 and the missing-event concern in lg31-13 and lg31-15. It leaves the actual dose unresolved.

## What else the trial supports

- **Safety.** The day 59 event falls outside the 28-day dose-limiting toxicity window. The September 2017 cutoff allows the later fatal course. Follow-up for adverse events and survival can differ. Preserve the distinction between treatment-emergent events, immune events and causality. The [EMA review, p122](https://www.ema.europa.eu/en/documents/assessment-report/libtayo-epar-public-assessment-report_en.pdf) supplies pooled context.
- **Percentage disagreement.** In Supplementary Table 2, the grade ≥3 fatal cell at 10 mg/kg gives 1.67% for one of six. The count implies 16.7%, as shown alongside and in the text. The lower percentage fits one of 60 pooled. The challenger judged the tenfold difference material to extracting that cell. The lead and primary reader retained safe30-18 as a mixed-cohort arithmetic correction, graded Not major for EMC. Both the count and the main analysis agree, and neither percentage quantifies risk in EMC.
- **Activity.** Tables 1–4 and Supplementary Tables 4–5 account for 60 participants and nine responders. The Figure 2 legend explains the eight absent from the waterfall plot. All ten exact 95% intervals in Table 4 reproduce for response and durable control. The case reports an 18% reduction and RECIST stable disease. The one early stable assessment in Supplementary Figure 4 is consistent with this, but lacks a unique identifier. The responding sarcoma in row D was myxofibrosarcoma.
- **Timing.** Supplementary Figure 5 shows patients at risk beyond the 84.3-week maximum reported in the safety section. The [registry](https://clinicaltrials.gov/study/NCT02383212) permits longer survival follow-up. The PFS schedule and ascertainment are incompletely reconciled. The figures do not supply individual EMC survival.
- **Coverage.** The primary reader checked the archived article from abstract and translational relevance through discussion, disclosures, funding, contributions, acknowledgments and references 1–14, all four main tables, both captions and the 15-page appendix. Figure 1 concerns pharmacokinetics and Figure 2 response. Both public large-image links returned 404 and the archived PDF returned a loading page. The supplement includes study design, dosing, disposition, safety, response by cancer and radiation site, longitudinal plots and survival. No patient-specific dose follows from the pharmacokinetic data. Keep all three reports partial through available evidence. Reopen for a public dosing record, correction, restored displays or material new use.

## Four other attribution checks

| Report | What changed |
|---|---|
| [Perioperative treatment](https://pubmed.ncbi.nlm.nih.gov/30384013/) | [ESMO p1351 and references 25–27](https://hdl.handle.net/1887/3274148) separate a histology ranking from a 36 Gy example for myxoid liposarcoma. Withhold an EMC-specific comparative effect and dose inference. |
| [Pazopanib correction](https://pubmed.ncbi.nlm.nih.gov/31579002/) | The publisher links distinguish the correction from a [commentary](https://pubmed.ncbi.nlm.nih.gov/31331698/). Neither the correction dates nor the appendix identifies the change. OpenAIRE labels a publisher copy open. No notice body recovered. Leave access open. |
| [RNA sequencing](https://doi.org/10.1038/s41591-025-03848-8) | The workbooks support the rounded 87% utility result (1,809/2,078). Samples 2186 and 2179 are molecular-only entries with different findings. Neither documents an EMC diagnosis change or treatment. |
| [Pulmonary mimic](https://pubmed.ncbi.nlm.nih.gov/23252871/) | [P12-07](https://www.jstage.jst.go.jp/article/jacsurg/22/3/22_KJ00004976313/_pdf) and two later tables share a lobe. [Miao](https://pmc.ncbi.nlm.nih.gov/articles/PMC10904531/), [Hanawa](https://pmc.ncbi.nlm.nih.gov/articles/PMC11999799/) and [Chen](https://pmc.ncbi.nlm.nih.gov/articles/PMC7008573/) cite a single report. Neither merge the meeting patient nor transfer follow-up to EMC. |

## Reproduction and handoff

Run `python -B research/analyses/2026-12-19-emc-clinical-attribution/replay.py`. Append the local scratch root to verify [42 earlier files](versions.csv), [23 new routes](sources.json) and the source comparisons with pdftotext and openpyxl. This is an AI-only review. Five readers worked independently on five reports. The lead integrated them with two reopened records. An independent reader challenged each set of findings. A second blinded review replaced an inadvertently unblinded initial reading of the correction. Both withheld access closure. No new screen was required. The first file verification missed the nested cache. Registering a hard link to the identical hashed object in the standard cache resolved it.

The [run log](run.csv) records one newly verified main text, three access closures, one additional review through available evidence and zero new full audits. The two rechecked stopping decisions remain in place. The five prior tracker changes yielded zero net full audits. Their case mix differs from the historical 27.2 baseline. No attributable usage data were available.

Next check the [clinicopathologic series](https://doi.org/10.1007/s11670-008-0230-x) and [metastasis report](https://doi.org/10.1302/3114-210192) for separable outcomes, original denominators and overlap. Reuse prior routes and look for verified journal issue or meeting versions.
