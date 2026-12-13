---
id: DOC-EMC-R1507-REPLAY
title: "What can be recovered for the EMC subgroup in the R1507 trial?"
level: L3
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: "Check response denominators and the week 18 survival estimates in SARC011."
scope: "One trial with overlapping reports and no untreated comparison."
audience: [maintainers, external reviewers]
---

# R1507 in extraskeletal myxoid chondrosarcoma

**Use the reported zero confirmed responses among 11 participants. Keep the stable-disease count and the exact 18-week survival interpretation unresolved.** The [September census](../../../literature/emc-census-2026-09-12/REPORT.md) already identified the US results and survival question. This audit checks the published tables, figures, earlier European results and possible arithmetic explanations. These sources describe one trial.

## What the registry actually identifies

[ClinicalTrials.gov NCT00642941](https://clinicaltrials.gov/study/NCT00642941?tab=results) names EMC explicitly in cohort 7c. Results first posted and last updated on February 3, 2021.

| Outcome | Reported result | Local group key |
|---|---|---|
| Confirmed complete or partial response under WHO criteria | 0% of 11 | OG007 |
| Progression-free survival (PFS) at 18 weeks | 62.34% among 11 analyzed | OG007 |
| Median PFS and median time to progression | Both 18.00 weeks in 11, 95% CI from 5.71 weeks, upper bound unavailable | OG008 |

[All explicitly labeled outcome rows](registry.csv) use the cohort title within each measure. The identifiers change across measures. Flow group FG008 has 11 starters, ten discontinuations for progression and one withdrawal. Those reasons need not determine PFS event coding. Overall survival has conflicting denominator information. The posted cell says 11 analyzed, all censored, while the population note says zero analyzed. The trial was nonrandomized despite references to randomized participants in the population notes.

The [EU posting](https://www.clinicaltrialsregister.eu/ctr-search/trial/2007-003940-30/results) dated April 21, 2016 confirms 11 in cohort 7c at baseline. Its PFS descriptions mention planned Kaplan–Meier estimation, but the 18-week field describes a median duration. Zero analyzed are listed for these efficacy outcomes because development ended. This is no independent confirmation of the later estimates.

## Can 62.34% and a median of 18.00 coexist?

No simple binary fraction with denominator 1–11 rounds to 62.34%, despite the registry describing a dichotomous endpoint. With ordinary Kaplan–Meier estimation from 11 initial observations and no delayed entry, [12 of 4,095 ordered sequences](paths.csv) ending at or before the landmark yield that percentage. Every match gives exactly 48/77. Truncation instead of rounding to two decimal places fits no sequence. Two end with nobody still at risk and could not subsequently cross 50%. The sequence count is a mathematical check, not a probability.

If there was at most one censoring, only three events, one censoring and one more event work. Six people remain under observation. The estimate is (8/11) × (6/7). If two of the six have events **at** week 18, the estimate falls from 62.34% just before the events to 41.56% just after them. The median then equals 18. This is an illustration only.

A standard survival curve **after** events at exactly week 18 cannot still exceed 50% if its exact median is 18. The printed values could coexist if the rate counts the time immediately before the drop, if the true median was just above 18 and rounded down to 18.00, or if the endpoints use different rules. Rounding to hundredths allows a delay under 0.005 weeks, less than one hour. Exact whole-day intervals would rule out that rounding explanation.

## What might the printed 32% mean?

In the [2014 manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC7009782/), Figure 1 starts with 186 non-Ewing participants, matching the registry total across cohorts 4–8, then excludes 22 ineligible and one untreated participant. Table 1 reports 12 in a combined EMC/myxoid liposarcoma row. The registry separates these diagnoses. Neither the 12 nor the later 11 can safely be assigned as the denominator of the paper’s 32% stable-disease statement. No integer count over any denominator up to 12 yields 32% by nearest or upward whole-percent rounding. Figures 2–4 lack an identifiable EMC-only series. Figure 4 gives 65 for pooled “Other” PFS versus 66 in Table 2 for response.

**An alternative worth checking.** Table 2 lists 22 stable cases among 66 “Other” patients. Its footnote mentions upward rounding. If the percentages instead described the composition of those 22 stable cases, an exact arithmetic match is possible.

| Histology | Prose | Hypothetical share of 22 |
|---|---:|---:|
| Alveolar soft part sarcoma | 41% | 9/22 |
| EMC | 32% | 7/22 |
| Desmoplastic small round cell tumor | 19% | 4/22 |
| Myxoid liposarcoma | 10% | 2/22 |

This interpretation conflicts with the prose’s wording about rates *within* diagnoses. The footnote applies to a table whose 4/163 is printed as 2%, inconsistent with always rounding upward. **Do not extract seven EMC cases as observed.** Stable disease as best response also differs from remaining progression-free at a specific visit.

## Decision and replay

For future synthesis, retain 0/11 with its WHO confirmation rule (consecutive assessments at least four weeks apart) and small sample caveat. Do not pool these reports as separate cohorts, infer benefit from prolonged stability, or use the registry percentage as a patient count. An aggregate breakdown by histology, time-specific risk counts and the week-18 event convention would resolve the main uncertainty.

Run `python3 check.py` for offline checks. E denotes an event and C censoring. Tied failures can be processed consecutively before censorings. [Source receipts](sources.json) include the article, all six figures, registry and alias, EU posting and PubMed/Crossref checks. To repeat extraction, download the `single` and `xml` URLs as files with those names in a scratch directory and run `python3 check.py --source /path/to/scratch`. The script checks both hashes before comparing the CSV. Live records can change.

PubMed links an [editorial comment](https://pubmed.ncbi.nlm.nih.gov/24797606/) with no abstract. No linked correction was found in the records checked. The registry alias NCT00615680 resolved to the same record. The detailed US history endpoint and sponsor page were inaccessible. The accepted manuscript XML and linked figures were available. The typeset publisher layout and individual event records remain unverified.
