---
id: DOC-EMC-IMMUNOSARC-OTHER-COHORTS-20261216
title: Who counts in the other ImmunoSarc II cohorts?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate recruitment, survival and scan denominators and check the shared eligibility rules.
scope: GEIS-52 Stage 2 sunitinib and nivolumab cohorts outside EMC.
audience: [external reviewers, maintainers]
---

# Who counts in the other ImmunoSarc II cohorts?

**Two primary reports support at least 50 study entries** across two separate diagnoses, assuming mutually exclusive disease cohorts. Both cite [NCT03277924](https://clinicaltrials.gov/study/NCT03277924) and identify the expansion phase and treatment. They document 46 people in primary analyses and 40 with response assessments. These are three ways of counting the same cohorts. Do not add the counts together or pool their outcomes. No participant crosswalk was available.

| Primary source | Recruitment evidence | Six-month progression-free survival (PFS) | Tumor response |
|---|---|---|---|
| [Dedifferentiated chondrosarcoma (DDCS), ASCO 2024, 11506](https://doi.org/10.1200/JCO.2024.42.16_suppl.11506), Methods and Results | 24 enrolled Dec 2019 to Oct 2023 across seven centers. Two ongoing, 21 off for progression and one for toxicity. | 23 evaluable. Local assessment. Reported 10 of 23 and 46%. Prespecified threshold of at least 14 of 23 missed. Estimator unspecified in the abstract. | 19 assessed, five partial responses, ten stable, four progressive. |
| [Clear cell sarcoma (CCS), full report](https://pmc.ncbi.nlm.nih.gov/articles/PMC12981246/), pp. 3–6 | 31 screened Dec 2019 to June 2024, 26 in safety population. Five excluded at eligibility, including one who started treatment. Use only 26. | 23 evaluable. Discussion gives 11 progression-free and 50.1%. Methods specify Kaplan–Meier and a separate Simon design requiring at least ten of 23. | Two rapid clinical progressions count toward PFS despite lacking adequate scans. Among 21 centrally assessed, ten had shrinkage, three had partial responses, 14 stable disease and four progression. |

CCS excluded three safety participants from efficacy for interruptions or incorrect dosing despite continued treatment. On **March 3, 2025**, three of 26 were still on therapy, three had stopped for toxicity and 20 for progression. Figure 2 marks three ongoing and three toxicity stops among 11 green bars exceeding six months. [Supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC12981246.1/cancomm.0015.f1.zip) Figure S1A shows 23 at risk initially and 11 at six months. The paper starts the clock at treatment initiation. The registry names enrollment. The gap between those dates and the handling of individual treatment stops remain unknown. A count can coexist with a survival estimate different from the raw fraction. This does not establish how investigators estimated EMC outcomes. The later treatment date warrants checking what the US completion date covers, including possible continued access outside the trial.

## An EMC rule in the CCS supplement

The supplementary Word file under “Inclusion and exclusion criteria” names all six diagnoses, including **extraskeletal myxoid chondrosarcoma (EMC)**. It specifies recent progression by RECIST 1.1 within six months and allows recent metastatic diagnoses if unsuitable for anthracyclines. A separate prior-treatment provision allows untreated EMC patients. These rules cannot establish how many enrolled EMC patients had documented growth or measurable lung progression before treatment. Previous PD-1 treatment was excluded, reducing potential repeat enrollment from earlier nivolumab cohorts. Actual exceptions and duplicate records cannot be ruled out.

## Other leads and overlap

- [ESMO 2024, 1725MO](https://doi.org/10.1016/j.annonc.2024.08.1817) covers the same CCS trial, drugs and investigators. A [review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12468834/) describes 20 evaluable at that analysis. Treat as an earlier report with possible overlap and add none.
- [ESMO 2025, 2685O](https://doi.org/10.1016/j.annonc.2025.08.3296) covers alveolar soft-part sarcoma. A [review citing it at reference 105](https://pmc.ncbi.nlm.nih.gov/articles/PMC13367083/) reports nine responses among 17. Accepting this secondary denominator would raise the floor to 67. Enrollment and 12-month PFS remain unverified.
- [ESMO 2023, 1922P](https://doi.org/10.1016/j.annonc.2023.09.1151) covers vascular sarcomas. A [review citing it at reference 86](https://pmc.ncbi.nlm.nih.gov/articles/PMC12133756/) gives a 33% partial response rate for angiosarcoma. No cohort size can be recovered from that percentage.
- No separate solitary fibrous tumor expansion count surfaced. [Seven patients in an earlier review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8230482/) belong to IMMUNOSARC I. Leave the expansion count unknown.

## Verification and next step

The [plan](plan.txt) and [source manifest](sources.json) record searches, identifiers, failed requests and hashes. OpenAlex title search returned nine records, supplemented by Crossref, nine distinct PubMed hits, PMC text and citation checks. Publisher access to the three ESMO reports failed. This targeted search and AI figure inspection await human verification. No EMC estimate or manuscript change follows.

Run `python -B check.py` for identity and arithmetic checks. Pass a directory of snapshots named by manifest key to verify hashes and selected text. Dynamic search results may change. Inspect the main PDF Figure 2 and the supplementary Word file Figure S1A separately. Next obtain 2685O and 1922P Results panels with explicit dates, enrollment and analysis populations before adding any entries to the primary floor.
