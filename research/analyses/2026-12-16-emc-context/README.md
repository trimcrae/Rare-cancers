---
id: DOC-EMC-CONTEXT-20261216
title: What the cabozantinib study says about safety and prolonged chest improvement
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Identify which clinical numbers need clarification and what the available evidence establishes for EMC.
scope: Single-agent cabozantinib, its citing literature and separate follow-up of the two IMMUNOSARC cohorts.
audience: [external reviewers, maintainers]
---

# One safety result appears three ways

**In a 54-person sarcoma trial, severe high blood pressure appears as 7.4% in the abstract, 11.1% in the Results and 16.7% when calculated from the table.** Grade 3–4 low neutrophil counts appear as 16.7% in the abstract and 7.4% in the table. Those two abstract percentages appear reversed. These figures cover several types of sarcoma. They cannot estimate the risk for people with extraskeletal myxoid chondrosarcoma (EMC) specifically.

## The strongest case for clarification

Compare [O’Sullivan Coyne et al., abstract](https://pubmed.ncbi.nlm.nih.gov/34716194/) with [p. 284, Table 3 and the paragraph to its left](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.2/PMC8776602.2.pdf#page=6). The authors count nine and four patients among 54. Neither row has grade 4 cases. The text also reports hand–foot syndrome in 14 patients as 29.5%. The fraction is 25.9%. [All 30 rows](core/README.md) agree across both XML versions and the printed table. No alternative denominator within the 55 enrolled reconciles the two problematic count/percentage pairs.

**Why prioritize it?** A [2023 report, p. 111](https://www.medicinauniversitaria.org/files/es/rmu_23_25_3_109-114.pdf#page=3) already describes 11.1% as the severe hypertension rate for this trial. [Citation tracing](safetycite/README.md) confirms one instance of reuse. Ten of 34 candidate records were unavailable or incomplete. No effect on care is established. [PubMed and Crossref](cabotrail/README.md) both reproduce the abstract. They are copies of the same evidence.

**Proposed clarification for human review.** Do the abstract and Results use the same population, attribution rule and grading as Table 3? If so, reconcile hypertension and neutropenia in the abstract with the counts on p. 284, and check hypertension and hand–foot percentages in the Results. Check linked corrections and abstract metadata again before considering any contact. No raw clinical records were available to decide which values were intended.

## What changed for the patient whose chest scans improved?

[The second supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC8776602.2/ccr-21-2480_supps2.pdf) marks that participant as having grade 2 or higher hypertension. The exact grade is unknown. Thirty of 54 bars carry that label, matching Table 3 across grades. The supplement cannot identify who had severe hypertension. This extends the [previous treatment-history finding](../2026-12-16-emc-sequence/switches/README.md).

The case still supports a confirmed overall partial response after ten cycles and sustained improvement on chest images. Both [supplemental charts](core/README.md) show about 98 cycles, matching the follow-up image caption. The text reports 99 and treatment ongoing. The [archived registry](history/README.md) already contained the 86-month window while the trial was active. All 11 reported numerical results were unchanged at the later update. Neither record gives the exact response duration or a separate lung measurement. Two years of observation before treatment supplies no measured growth rate. Early data and a [separate Stanford report](cabotrail/README.md) cannot fill the gap.

## Follow-up from the earlier research handoff

| Question | Result and decision |
|---|---|
| Could the 16 of 23 count and 77% estimate use different rules? | [A separate trial explicitly uses two rules](landmark/README.md). If all 16 remained under observation without progression and 77% was a conventional Kaplan–Meier estimate for those 23, only 16 or 17 could remain under observation at six months. Those assumptions imply exactly five events, meaning progression or death. This is a test of a possible explanation. The actual event count remains unknown. |
| Could the EMC cases alone explain better outcomes in high biomarker score groups in the earlier mixed trial? | [No, if the reported scoring rules are fixed](correlate/README.md). Removing any three of 23 from each panel leaves a higher six-month fraction in every high-score group. Other diagnoses, requiring week 13 samples and how the scores were selected remain potential explanations. No validated EMC predictor. |
| Is patient-facing trial information reliable? | The searchable [SPAGN page](https://www.sarcoma-patients.org/immunosarc/) names ImmunoSarc drugs. Its eligibility, sponsor and three registry links describe a different disease and drug. [Both trial records](oral/README.md) were checked. Recheck this older listing before considering a request to correct or retire it. It establishes no current EMC recruitment. |

## Research decision and handoff

**Shelve a standalone efficacy or sequencing paper on these findings.** There is no new matched baseline growth series or population comparison. Keep the safety issue separate from the [review table mixing two diagnoses](../2026-12-16-emc-sequence/guidance/README.md) and the letter concerning the 2013 chemotherapy benchmark. No change to either manuscript. The [retrieval study](../2026-12-15-emc-linkage/formats/README.md) retains five known groups with assignable best responses. A grade recovered from an extra figure in an already known study is an additional field. No extra response or independent study was found. A fresh validation sample including negatives and independent human review remain necessary.

**Next.** Prioritize independent human comparison of the abstract and p. 284 before any proposed safety clarification. The [recovered 2023 US record](landmark/README.md#the-historical-us-record-is-available-after-all) confirms the written EMC thresholds. The US completion date matches the Spanish recruitment end in CTIS and predates the abstract’s final accrual month. The next discriminating source is a UK recruitment or final sponsor report for GEIS-52 identifying the last enrollment, EMC analysis cutoff and numbers still receiving each drug at six months. Look for UK research summaries under GEIS-52 and the European trial number. Keep national dates distinct. Close repeat searches of the same US snapshots unless a new version appears. For the chest case, reopen on dated assessments or a source specifying the censoring date and cohort behind the 78-month maximum.

## Verification and scope

From 794c9d53ea and the [prior handoff](../2026-12-16-emc-sequence/README.md), 16 December 2026. [Initial question and amendment](plan.txt). Seven parallel roles included coordination and original source checks, trial history, conference and citation records, the biomarker follow-up, meeting and patient-facing sources, downstream safety citations and an independent AI challenge. The two-rule example emerged during the citation search. Same inherited model and effort, usage unavailable. No human review. This is a scoped evidence check. Each section records sources and limitations.

Run `python -B replay.py` to verify the extracts. Add a cache root with a `<section>/raw` folder for each section for source comparisons including hashes, published figures and the registry versions. Inputs are described in each sources.json. Local source copies are excluded. We used Python 3.12, PyMuPDF, NumPy, SciPy, Pillow, lxml and pdftotext. Research checks do not establish clinical safety or treatment benefit.
