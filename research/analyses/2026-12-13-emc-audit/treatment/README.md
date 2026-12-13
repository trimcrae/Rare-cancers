---
id: DOC-EMC-RESPONSE-DENOMINATOR-AUDIT
title: What six responses and 42 cases of disease control actually count
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Test published response counts against the eight rows in the historical systemic therapy synthesis.
scope: Public aggregate arithmetic and checks for omitted cohorts. No treatment comparisons or recommendations.
audience: [external reviewers, maintainers]
---

# What the scans showed

**Keep the individual studies. Retire the headline as an estimate of what patients can expect.** The original arithmetic works. The more important problem is what the words imply. Two checks on the [pazopanib supplement, Figure 1](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf) show why.

- **Shrinkage.** Panel B shows some shrinkage in 12 of 22 cases. Only four met the formal imaging criteria for partial response in panel A. If the two panels describe the same 22, at least eight experienced shrinkage without meeting that threshold. A change in a measurement alone does not show patient benefit.
- **Duration.** Sixteen had stable disease as their best result. By the 10-month mark, 13 remained at risk and none were marked as censored. The graph implies three events of progression or death in this group. In [Morioka, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/), both EMC cases were stable by the response criteria. Both eventually progressed, with progression-free intervals of 7.4 and 13 months.

The historical “42” combines six responses with **36 stable cases**. Stability can matter, particularly after documented growth. This count alone cannot tell us how long it lasted, whether treatment caused it or whether symptoms improved. Comparing subsequent outcomes by best response also selects people using information collected after treatment started.

## How the same six and 42 change with the denominator

The [historical A1 and A4 calculations](https://github.com/trimcrae/Rare-cancers/blob/2f63fffdde69d3e0fed466cb2067ebf01dcb3427/research/manuscripts/endpoint/emc-systemic-therapy-pooling.json) added three different treatment cohorts. Each row below credits only documented results. The columns give counts in the order pazopanib, sunitinib plus nivolumab, trabectedin.

| Denominator choice | Records | Response | Response or stable |
|---|---:|---:|---:|
| Historical | 22 + 23 + 2 | 6/47 (12.8%) | 42/47 (89.4%) |
| Listed response categories | 22 + 22 + 2 | 6/46 (13.0%) | 42/46 (91.3%) |
| Wider study analysis groups | 23 + 23 + 2 | 6/48 (12.5%) | 42/48 (87.5%) |
| Entered or assigned | 26 + 24 + 2 | 6/52 (11.5%) | 42/52 (80.8%) |

These are arithmetic checks. The 52 include entries outside the confirmed analysis group. The different totals represent neither statistical bounds nor verified unique patients. Unclassified outcomes stay unknown. Even identical percentages across rows would leave the endpoint problem intact.

1. [Stacchiotti 2019](https://pubmed.ncbi.nlm.nih.gov/31331701/) reports 26 started, 23 met the modified analysis criteria and 22 were evaluable after one death before analysis. Objective response was primary. The supplement labels the other two records “refractory.”
2. [Hindi 2025, abstract 11513](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) reports 24 accrued and 23 evaluable in the discussion of six-month progression-free survival, its primary endpoint. The best-response entries add to 22. Two partial responses, 18 stable and two progressive yield the printed 9%, 82% and 9% using 22. Using 23 gives 9%, 78% and 9%. The historical A1 already tested 22. Neither rounding nor the abstract explains the unmatched record. Confirm the response denominator before interpreting a rate.
3. Morioka included two EMC cases on trabectedin and none on supportive care. The single response and all controls belonged to a different cancer, mesenchymal chondrosarcoma. The repository's dose label also confuses the higher comparison dose with the lower starting dose used in Japan.

## Checks on the other five records

| Report | What the primary evidence supports |
|---|---|
| [Stacchiotti 2014](https://pubmed.ncbi.nlm.nih.gov/24703573/) | Six partial responses, two stable and two progressive among ten named-use sunitinib cases. The 8.5 months described follow-up. The [earlier two cases](https://pmc.ncbi.nlm.nih.gov/articles/PMC3534218/) share the July 2011 start and may recur in this series. |
| [Stacchiotti 2013, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) | Four responses, three stable and three progressive. One early stop for toxicity makes this 4/10 evaluable or 4/11 treated. |
| [Drilon 2008, Table 4 and results](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) | No observed responses in 32 evaluable courses from 21 people, out of 39 courses. Despite “patients” in the narrative, eight stable for at least six months, 13 stable for less and 11 progressive sum to 32 courses. We cannot assign these counts to 21 people. |
| [Xie 2020, efficacy results](https://pmc.ncbi.nlm.nih.gov/articles/PMC7237692/) | **Conflicting sources.** The article reports one partial response and two stable cases. The appendix has two partial responses and one stable. [Withhold the split and the reported duration](../../2026-12-13-emc-trials/apatinib/README.md). Seven of 40 across histologies were lost, so the original EMC count before losses is unclear. |
| [IMMUNOSARC I, Table 1 and phase II results](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) | The text reports **one EMC partial response** among four enrolled in phase II. Of 52 across diagnoses, 46 were evaluable by standard imaging criteria. The EMC-specific evaluable count is unclear. The waterfall omits subtype labels. The mixed six-month rate cannot be assigned to EMC. The later stage used the same registration with different recruitment years. |

Historical A2 reproduces 4/33, or 4/34 counting the early stop. A3 reproduces 13/58, or 13/57 using listed categories, only under the apatinib main-text assumption in records.csv. Substituting the appendix gives 14/58 and omitting that study gives 12/55 under the historical counting rule. This does not affect A1 or A4. Prior therapies, different entry criteria, possible reuse across reports and mixed drug combinations preclude a credible comparison. Six of 23 in the later combination study had prior treatment targeting blood vessels. That does not establish a specific overlap.

## The eight entries do not exhaust the evidence

Additional primary checks illustrate the risk of missing small subgroups in larger reports. Each stays separate.

- [O’Sullivan Coyne, Table 1 and results](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/) reports one confirmed partial response with three EMC cases enrolled. [The evaluable denominator is uncertain](../screen/README.md). The overall six-month result covers several diagnoses.
- [Palmerini 2022, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9780071/) reports two stable and one progressive on trabectedin. This retrospective Italian subgroup could overlap other series.
- [Nakata 2025, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12320126/) reports one partial response and two stable on pazopanib in a selected Japanese genomic profiling cohort.
- [Patel 1995](https://pubmed.ncbi.nlm.nih.gov/7900708/) reports no objective responses among ten receiving chemotherapy, before modern molecular confirmation. [Narayanan 2019, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6881752/) reports progression in the sole EMC case in a mixed series.

## Reproduce and limits

Run `python3 audit.py` offline with Python 3.9 or newer. It checks the aggregate inputs in [records.csv](records.csv) and [contrasts.csv](contrasts.csv), reproduces all four historical totals and Wilson intervals in [baseline.csv](baseline.csv), and compares [scenarios.csv](scenarios.csv) against fresh calculations. Use `--write` to regenerate it. Historical intervals are arithmetic checks only. Blank cells mean unresolved or inapplicable. “Entered” includes assigned or treated records, “analysis” follows each source's group and “classified” requires a complete response breakdown. The two Drilon rows describe the same experience.

[Sources](sources.json) lists exact URLs, access or inspection dates, locations and SHA-256 digests. Optional `--repo PATH` checks the original repository snapshot and `--cache PATH` verifies raw files named by source ID. The script verifies arithmetic, not the manual reading of papers. The 2019 supplement was inspected from a local copy after a direct download failed. The 2025 combination results rely on a conference abstract.

The search challenged completeness using two Europe PMC queries, ClinicalTrials.gov and a limited Crossref search. The saved query URLs describe discovery, not a complete screening log. Abstract-only sources, mixed diagnoses unmentioned in abstracts, older case series, possible duplicate patients and unreported outcomes remain gaps. Standalone case reports do not enter these calculations. Finding omitted positive and negative outcomes already defeats the completeness claim. A systematic review would require full screening, independent extraction and clarification of overlaps before any broader synthesis.

**Version check.** [PubMed](https://pubmed.ncbi.nlm.nih.gov/31579002/) and [Crossref](../identifiers.json) link a 2019 correction to the pazopanib article. The notice text could not be verified here. The scan comparisons refer specifically to the supplementary figure inspected. Recheck the notice and supplement version before using them in a manuscript.
