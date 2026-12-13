---
id: DOC-EMC-TRABECTEDIN-OVERLAP
title: How many people do the trabectedin reports represent?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Distinguish repeat analyses of the same trial from possible overlap across observational cohorts.
scope: Aggregate evidence on extraskeletal myxoid chondrosarcoma and trabectedin.
audience: [external reviewers, maintainers]
---

# How many people do the trabectedin reports represent?

**Four Japanese reports describe the same two trial participants with extraskeletal myxoid chondrosarcoma (EMC).** In two European observational reports, six entries could represent three to six people. Counting treatment courses, people and reports separately prevents a handful of observations from looking like repeated confirmation.

## One Japanese trial with several publications

| Report | What the two EMC entries represent |
|---|---|
| [Sugita, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4828789/) | Expert pathology review retained both diagnoses. A test for rearrangement of NR4A3 by fluorescence in situ hybridization (FISH) was positive in one and negative in one. |
| [Morioka, Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) | Both received trabectedin. Both had stable disease by central review. Neither was in the supportive-care group. |
| [Takahashi, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5553952/) | The updated pooled analysis counts two in the comparative study's treatment group, zero receiving supportive care and zero in the subsequent single-arm study. |
| [Endo, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7286446/) | Two in JapicCTI-121850 and zero in JapicCTI-121853. |

All four papers cite the [same comparative trial](https://pubmed.ncbi.nlm.nih.gov/25795406/). Both pooled papers also cite the [follow-on study](https://pubmed.ncbi.nlm.nih.gov/26845175/). Trial identifiers, study flow and complete subgroup counts establish reuse at the cohort level. Adding the four rows would turn two people into eight entries. Only one has a documented positive NR4A3 FISH result here. A negative test alone does not overturn expert review or identify a different driver. The reports do not assign the individual durations to assay results.

[Japan's registry](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/) separately reports two trabectedin recipients among 29 with metastases at diagnosis. The registry spans the trial period. Its discussion cites Morioka, but the registry supplies no crosswalk or matched outcomes. Across these two populations, zero to two shared people remain possible, yielding two to four distinct people. This is a logical range.

## Why the European range remains wide

[TrObs](https://clinicaltrials.gov/study/NCT02793050) covered adult treatment in Italy during 2010–2015 and excluded trabectedin trial participation. [Chiusole](https://doi.org/10.3389/fonc.2020.00828) covered Padova and Villejuif in 1980–2018. The Istituto Oncologico Veneto in Padova appears in both records. A listed site does not tell us where the treated cases came from.

The [TrObs subgroup](https://doi.org/10.3389/fonc.2022.1042479) includes three EMC cases, two stable and one progressing. Among all 36 subgroup patients, 23 had one prior chemotherapy line and 35 had metastases. Between 22 and 23 must have both. All three EMC cases could fall inside that intersection or outside it. Chiusole describes three second-line recipients, two stable. Their dates, centers and prior treatments are not cross-tabulated. Disease stage and prior-line counts therefore do not narrow the **zero to three shared patients** already considered in the repository. First-line “other regimens” in Chiusole also mention trabectedin without a separate count. Three is the second-line count only. The parent study describes prior anthracycline treatment. Chiusole does not say which first-line recipients later received trabectedin.

The [parent TrObs supplement, Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7958606.1/cancers-13-01053-s001.pdf) lists one explicit EMC with stable disease. “Myxoid chondrosarcoma” and “extra skeletal mesenchymal chondrosarcoma” appear separately. Combining those labels could reproduce the later counts arithmetically but would conflate diagnoses without evidence. The [parent](https://pmc.ncbi.nlm.nih.gov/articles/PMC7958606/) and subgroup are one study. Using only the explicit parent label instead of the subgroup would give three to four distinct people when considered alongside Chiusole.

[Conditional scenarios](conditional.csv) show why outcome matching cannot resolve overlap. Assuming shared people represent identical courses and identical classifications, and treating each row as two stable and one other, four stable entries could represent two to four courses. Chiusole does not explicitly classify the third course in its narrative. No pooled response rate follows.

## Additional checks

* The [Filannino report, pp. 953–954](https://zenodo.org/records/14456060) resolves a previously unread citation. Third-line trabectedin began in March 2016, outside TrObs. The report describes temporary stabilization and subsequent radiotherapy. It cannot isolate a drug effect. A separate [2018 third-line course](https://pmc.ncbi.nlm.nih.gov/articles/PMC12660641/) and a [later fourth-line course](https://pmc.ncbi.nlm.nih.gov/articles/PMC9831112/) also fall outside the window. Distinct courses do not prove distinct people across reports.
* [TNT, Table 1 and Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10206273/) includes one EMC in a combination trial. The week-six graph is part of the same study. A [mixed-drug series, Table II](https://pmc.ncbi.nlm.nih.gov/articles/PMC10621442/) records four EMC cases with one partial response, without a drug assignment in that table. Neither provides a trabectedin-alone response count.

**Action.** Keep one record per trial with linked publications. Request aggregate confirmation of TrObs histology recoding, EMC treatment line, site and overlap before combining observational counts. No person-level linkage or treatment recommendation is justified. This audit is suitable as an evidence correction, without a standalone efficacy claim.

## Replay and scope

The [design](design.md) follows the earlier repository bounds. On 13 December 2026, Europe PMC searches for the full disease name with trabectedin and for TrObs or translocation-related trials led to the primary studies, supplements, registry and citation checks in [sources](sources.json). The claim concerns named cohorts only. Additional unindexed cases, mixed cohorts and uncertain diagnoses prevent a global count.

Run `python replay.py` using the Python 3 standard library. It checks [inputs](evidence.csv), recomputes [bounds](bounds.csv) and verifies the conditional scenarios. Blank fields mean no value used. Add `--fetch` to verify source checksums and selected XML and registry fields. Mutable search snapshots are excluded. PDF and image rows were read manually. Optional `--cache DIRECTORY` retains downloads. Only `--write` replaces derived CSVs.
