---
id: DOC-EMC-CHECKPOINT-PERIFOSINE-20261217
title: What do the tazemetostat and perifosine studies actually show about EMC?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Recover diagnosis-specific outcomes and compare the mixed trial with its analysis plan and registry.
scope: One adult phase II paper and linked evidence, including separate pediatric and perifosine trials.
audience: [external reviewers, maintainers]
---

# Two EMC entries in a published treatment figure

[Figure 1C on page 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC13396634.1/PMC13396634.1.pdf#page=4) of [Gounder et al.](https://doi.org/10.1038/s41467-026-69708-2) identifies two people treated with tazemetostat as having extraskeletal myxoid chondrosarcoma (EMC). **Both have stable disease as their best overall result.** This resolves an earlier question about enrollment. The trial accepted several tumor types. Its eligibility list alone could never establish who actually took part.

Count bars from the left. The long EMC labels at 15 and 23 align with orange diamonds and the lower INI1 deficiency row. The nearby progression circle belongs to 14, reversing an initial concern at low resolution. Three other labels say only chondrosarcoma. The two EMC bars show small changes in opposite directions in the sum of target lesion diameters. A separate AI reading agreed on both labels, markers and INI1 cells. Human review is pending.

| What can be checked | Consequence |
|---|---|
| Of 32 people in cohort 3, 29 are plotted. Ten progression circles, 15 stable diamonds and three partial response squares account for 28. One bar has no visible symbol. | Four unevaluable in Table 2 can coexist with three missing from the plot. The total EMC denominator is unknown. |
| The efficacy paragraph identifies all three partial responses as other diagnoses. Figure 2C lacks an equivalent histology key. | Keep the reported 3/32 response rate and six week-32 disease controls at the level of the mixed cohort. Duration of stability in EMC is unknown. |
| Table 1 gives 28/32 with prior progression, with a footnote about measurability. Neither entry has an individual growth history, lesion site or linked NR4A3 assay. | We cannot conclude that treatment slowed either person's cancer, that a lung lesion responded, or that these tumors represent typical molecularly confirmed EMC. |

The introduction records a March 2026 withdrawal announcement after secondary blood cancers in a different trial of combination therapy for lymphoma. The [FDA notice](https://www.govinfo.gov/content/pkg/FR-2026-06-22/html/2026-12367.htm) specifies US approval withdrawal effective June 22, 2026. Read the supplement's US approval statement as historical. This evidence supplies neither a current treatment recommendation nor a risk estimate in EMC.

## What needs clarification in the adult trial

[ClinicalTrials.gov results](https://clinicaltrials.gov/study/NCT02601950?tab=results) cover eight cohorts and 267 people. Matching the five reported cohorts gives 129. These records describe the same trial. The paper's December 2022 cutoff precedes the registry's 2024 completion. The registry's overall survival estimates match the paper through the displayed numerical limits, but the mortality counts diverge.

| Cohort | Treated | Table 2 overall survival deaths | Registry all-cause deaths | Median overall survival in both, weeks |
|---|---:|---:|---:|---:|
| 1 | 32 | 23 | 9 | 22.1 |
| 2 | 33 | 28 | 2 | 43.4 |
| 3 including EMC | 32 | 22 | 5 | 37.9 |
| 4 | 14 | 12 | 3 | 24.6 |
| 7 | 18 | 10 | 2 | 77.7 |

The registry explicitly describes all-cause deaths through up to 5.75 years separately from adverse events through 30 days after treatment. The serious event counts agree in all five cohorts. Earlier extraction or a narrower effective window could explain different death counts despite the registry wording. The published overall survival counts belong with those survival analyses. Neither column identifies deaths caused by treatment or deaths in EMC. Resolving the discrepancy requires the actual export rules and cutoffs.

A second ambiguity concerns people continuing treatment after progression. The last survival sentence in Methods says they were censored at progression. [Analysis plan Table 5](https://cdn.clinicaltrials.gov/large-docs/50/NCT02601950/SAP_001.pdf#page=35) counts documented progression as an event under ordinary follow-up and specifies exceptions, including surgery before progression and prolonged missing assessments. [Protocol page 63](https://cdn.clinicaltrials.gov/large-docs/50/NCT02601950/Prot_000.pdf#page=63) distinguishes equivocal findings, dating progression back if later confirmed. It remains unclear which endpoint the sentence describes or whether anyone was affected. There is no support for changing the 15.7-week cohort 3 median progression-free survival.

### Two-stage decision rules

[Supplementary Figure 2 and Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC13396634.1/41467_2026_69708_MOESM1_ESM.docx), [analysis plan pages 16–18](https://cdn.clinicaltrials.gov/large-docs/50/NCT02601950/SAP_001.pdf#page=16) and [protocol pages 95–97](https://cdn.clinicaltrials.gov/large-docs/50/NCT02601950/Prot_000.pdf#page=95) separate the rates considered promising from the integer rules for continuing. In cohort 3 one responder among 15 permits continuation. Exceeding 20% would require four. Two successes among 15 in cohort 2 meet the continuation count despite falling below the 15% rate used in the article's futility wording. The [peer review response to lines 316–322](https://pmc-oa-opendata.s3.amazonaws.com/PMC13396634.1/41467_2026_69708_MOESM2_ESM.pdf) says stage 1 counts were unavailable in the study report.

The plan gives a one-sided type I error target of 5% and a type II error target of 20%, implying 80% power. At the specified rates we enumerated all pairs of independent binomial counts in groups of 15. Success requires meeting both thresholds. The row for cohort 2 is a check using its different endpoint. The separate sample calculation for cohort 6 on page 19 concerns a different study group.

| Endpoint | Continue and succeed | Null and alternative rates | Early stop probabilities | Success under null | Power at alternative | Power ignoring interim stop |
|---|---|---|---|---:|---:|---:|
| Confirmed response including cohort 3 | ≥1 then ≥5 total | 5%, 20% | 0.463, 0.035 | 1.54% | 73.90% | 74.48% |
| Cohort 2 week-16 disease control | ≥2 then ≥9 total | 15%, 35% | 0.319, 0.014 | 2.76% | 77.38% | 77.53% |

All four stopping probabilities reproduce the plan. The calculated chance of success falls short of 80% at the design boundaries. This is conditional. Table S2 uses a strict greater-than sign for the 20% alternative, the plan includes equality, enrollment could continue during review, and the protocol allows different rules beyond 30. Actual enrollment was 32 and 33 in these two cohorts. Request the design assumptions and overrun rules before inferring how the analysis was implemented.

[The comparison table](checks.csv) also records conflicting biomarker percentages, a prior-treatment range, a dose interruption exception and an incorrect cohort reference. In particular, Methods reference 29 describes the [pediatric trial](https://doi.org/10.1200/jco.2022.40.16_suppl.10040). Reference 30 identifies [adult cohort 6](https://doi.org/10.1200/jco.2020.38.15_suppl.11564). These are linked findings in one mixed report. No proportion of papers with errors follows.

## Where the evidence still stops at eligibility

- [SARC007](https://sarctrials.org/clinical-trials/sarc007/) and [the registry](https://clinicaltrials.gov/study/NCT00401388) give completed accrual and 72 pooled. The alias NCT00411502 resolves to the same record. Group C permits EMC. No posted arm counts or outcomes were recovered. A favorable outcome could include six months of stable disease under Choi criteria. The [2007 abstract](https://doi.org/10.1200/jco.2007.25.18_suppl.10059) includes patients enrolled before September 2006, earlier than this trial's November start. The [SARC inventory](https://sarctrials.org/research/clinical-data-repository/) lists this dataset without public arm values.
- [Pediatric tazemetostat](https://clinicaltrials.gov/study/NCT02601937?tab=results) has 46 participants in escalation and 63 in expansion. [Protocol PDF pages 55–56](https://cdn.clinicaltrials.gov/large-docs/37/NCT02601937/Prot_000.pdf#page=55) include EMC under INI1-negative tumors and distinguish expansion cohorts. The pediatric results located give no EMC-specific outcome. Do not combine these with the two adult-figure entries.

## Verification and next step

The dated [plan](plan.txt), [coverage](coverage.csv), [passages](passages.csv) and [source receipts](sources.json) distinguish public evidence from unavailable material. The paper explicitly withholds source data. The archived supplement has two Note 3 headings and stops at Note 4 despite references to Note 5. Registry copies enabled review of the protocol and analysis plan. Crossref's updates filter returned zero and no linked correction appeared in the PubMed record. Seven of eight PubMed citing records had inspectable passages, none repeating the EMC result there. The remaining citation stays unclassified. These are bounded searches.

[Discovery records](intake.csv) preserve overlaps and new leads. Europe PMC queries ep0, ep1, eptaz and jped returned 17, 58, 164 and nine hits, respectively. Exact query URLs are in the receipts. Trial identifiers, earlier abstracts and citation searches supplemented these. Intake is a list of candidates across diseases and publication types. Status refers to prior inventory linkage only. Preserve the December 15 cutoff when screening.

Run `python -B check.py` here. Add a directory of source files named by receipt key to check hashes and replay source comparisons with PyMuPDF. The figure check samples the two bar fills, orange markers and INI1 cells at fivefold scale. Symbol shapes and reading order still require visual adjudication. The percentage screen flags gaps over one percentage point and the two-stage calculation uses exact binomial enumeration.

Next, independently align the labels with the legend and check the mortality windows against any revised public registry files. Seek a labeled duration plot or the complete [2018 report](https://doi.org/10.1093/annonc/mdy299.010) for other information on these participants. The shared trial number creates a presumption of overlap. No human verification or publisher correction is claimed.
