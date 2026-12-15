---
id: DOC-EMC-GEORGE-20261215
title: What counted as disease control in the George sunitinib trial?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Verify the one EMC case, the counts at 24 weeks and a historical comparator cited in IMMUNOSARC.
scope: One mixed sarcoma trial, an interim report, registry results, survival curves and related citations.
audience: [external reviewers, maintainers]
---

# What counted as disease control in the George sunitinib trial?

**The 24-week total does not add up.** [George et al., printed p. 3156, Tables 2 and 3](https://europepmc.org/articles/PMC2716937?pdf=render#page=3) report on 48 people assessable for response. Group B includes the only identified EMC participant. This discrepancy concerns the entire study. The individual's best result remains unresolved.

| Stable disease by scan | A | B | C | Sum | Printed total | Combined stable and partial response in prose |
|---|---:|---:|---:|---:|---:|---:|
| Week 16 | 2 | 4 | 4 | 10 | 10 | 11 |
| Week 24 | 2 | 3 | 2 | **7** | **6** | 7 |

A patient with a different diagnosis had a partial response and was on study 56 weeks. Adding that one to six yields the combined count in the text. Adding one to seven gives eight.

Table 3 lists ten patients with best response stable. Seven spent **at least** 24 weeks on study and six spent **more than** 24. One with hemangiopericytoma left to pursue surgery at exactly 24 weeks. Time counted in rounded weeks may differ from meeting the scan endpoint. The authors counted a synovial sarcoma patient at exactly 16 weeks toward the week 16 result, so strict exclusion of boundary cases cannot simply be assumed. No individual EMC entry appears in Table 3. Two AI readers checked the PDF, the second aware of the first finding. Human verification remains open.

## Why the six-month comparison matters

[IMMUNOSARC, Discussion, reference 24](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) describes the earlier sunitinib trial as 50 patients and 22% progression-free at six months. The original article reports 53 enrolled, 52 treated, 51 eligible and 48 assessable. Its 22% in Results refers to **11 people with stable disease or a partial response at 16 weeks**. This does not establish where the later 22% came from. The historical comparison has no bearing on the individual EMC response reported for the combination.

| Source quoting the earlier trial | What needs checking |
|---|---|
| [Martin-Broto et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7669707/) | 39% at three and 22% at six months, with 50 listed. The three-month value agrees closely with the graph. The six-month value is about two percentage points lower. Graph reading or different analysis conventions remain possible. |
| [Cren et al., Table 2 and text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7732617/) and [Long et al., Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC8010174/) | Both give 14.5% under the six-month heading. Cren explicitly gives 7/48. The count is consistent with the 24-week combined total in the original text. |
| [Wilding et al., Table 2 and text](https://pmc.ncbi.nlm.nih.gov/articles/PMC6882314/) and [Kyriazoglou et al., sunitinib section](https://pmc.ncbi.nlm.nih.gov/articles/PMC9073578/) | Both describe 11 stable at 12 weeks and seven at 24. The primary report uses week 16 and includes a partial response in both combined counts. Wilding's three percentages labeled 12 weeks match the original week 16 column. [Do](https://pmc.ncbi.nlm.nih.gov/articles/PMC7442297/) and [Rajendra](https://pmc.ncbi.nlm.nih.gov/articles/PMC3604972/) also describe 11 as stable. |
| [Ribeiro et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5914121/) and [Albarrán et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9697271/) | The first associates 20% and 12% with nine chordomas. Those percentages match the printed pooled stable-disease row. The second describes partial responses in four chordomas and one giant cell tumor. Table 3 labels all five stable. |

The primary [Figure 1A, p. 3157](https://europepmc.org/articles/PMC2716937?pdf=render#page=4) reads approximately **39% at three months and 24% at six months**. A survival curve adjusts for people whose follow-up ends before the event. A simple count divided by all 48 answers a different question. The six-month landmark and 24 weeks fall on the same flat segment here. Changing weeks to calendar months alone cannot explain the gap. Avoid treating any of these mixed-group figures as EMC-specific or comparing drugs across studies.

## How the curve was checked

The [PDF coordinates](plot.json) retain the horizontal axis ticks, vertical scale, step levels and marks. Assume standard Kaplan–Meier estimation starting at one, everybody entering at time zero, each visible mark a single censoring, and events before censoring at shared times. At each drop, choose the integer number of events that best reproduces the new height using the number still at risk. Exclude paths missing the plotted height by more than 0.4, 0.6 or 0.8 percentage points in separate runs.

- With 48 people, the pooled path gives 39.4% at three months (17 still under observation without progression) and 24.1% at six (six still under observation without progression).
- Testing group sizes 1–48 constrained to sum to 48 gives one matching triple at each tolerance, **21, 21 and 6**. The merged event and censor positions agree with the pooled plot to within 0.08 month. This fits the original allocation in Results. The response tables use 18, 21 and 9 after moving three chordomas from A to C. Group B remains 21 under either convention.
- These are conditional checks. Hidden ties, different time conventions or a different estimator could change inferred counts. The visual plateau near 24% can be checked without reconstructing individuals. The underlying data and analysis code were unavailable.

## How close do we get to the EMC result?

The [2008 Keohan interim abstract](https://doi.org/10.1200/jco.2008.26.15_suppl.10533), retrieved via [OpenAlex](https://api.openalex.org/works/https://doi.org/10.1200/jco.2008.26.15_suppl.10533), names all six diagnoses with best response stable among **19 of 21** arm B participants with results. None was EMC. The single partial response was in desmoplastic small round cell tumor. Even if membership and diagnoses were unchanged, the EMC participant might have been one of the two without results. The [companion PET report](https://doi.org/10.1200/jco.2008.26.15_suppl.10529) concerns metabolic changes. Its 21 cases cannot be equated with arm B.

The [registry](https://clinicaltrials.gov/study/NCT00474994?tab=results) gives one partial response, 21 stable and 26 progressions across 48, without a duration requirement for the stable category. Assume the earlier 39 results persisted, the registry used best response, and the original arm B was unchanged. There were 11 stable in A and six in B, leaving four additional stable results among nine outstanding. The two unresolved B participants could contribute zero, one or two. The rest fit in the other seven. Even under those assumptions, stability and progression remain possible. The interim age range ends at 86 and the final baseline table at 79, so perfect nesting is uncertain too.

**Decision.** Keep the [prior limited classification](../../2026-12-13-emc-trials/unclear/README.md). No lung measurement or individual progression time is recoverable here. Seek the final patient-level arm B disposition and the rule for the exact week 24 departure. Check the dated risk table and the arm assignment used for Figure 1 before proposing corrections. Keep this mixed-trial issue separate from the existing letter.

## Scope and replay

[Plan](plan.txt) and [dated sources](sources.json) cover trial identifiers, author searches, abstracts, linked records, Crossref, DataCite and PMC. PubMed returned 141 citing articles, 120 with PMC identifiers. Adding the registry identifier, meeting and trial-arm searches (pmc0, pmc2 and pmc3) yielded [133 distinct texts](screen.csv). Automated screening flagged 55 for nearby terms. Selected passages and tables were checked against originals, including the two reports quoting the 12-week value. Some texts were cached from the earlier run. This is a targeted check, with no claim of exhaustive citation review, transmission between authors or independent human adjudication. Reports outside PMC, image-only tables, meeting slides and unindexed supplements could add evidence. Crossref returned no linked update for George or the six reports in the first three rows through Kyriazoglou. The primary US registry links the journal article but supplied no participant table.

Run `python -B check.py` offline. Add `../raw` with receipt-keyed public inputs to check hashes, figure extraction, [source excerpts](snippets.json), trial counts and the screen using PyMuPDF, lxml and pdftotext.
