---
id: DOC-EMC-DENOMINATORS-20261217
title: EMC treatment, cardiac monitoring and diagnostic evidence
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check clinical and diagnostic results, challenge apparent discrepancies and document the resulting decisions.
scope: Twenty-third dated packet. Public evidence through the original cutoff. AI review only.
audience: [external reviewers, maintainers]
---

# EMC treatment, cardiac monitoring and diagnostic evidence

**The European regulator gave a schedule for repeat heart scans before a paper said it gave none.** In a series that included a patient with extraskeletal myxoid chondrosarcoma (EMC), the discussion says the European Medicines Agency specifies no interval for repeat imaging during trabectedin therapy. The [dated regulatory decision](https://www.ema.europa.eu/en/documents/procedural-steps-after/yondelis-epar-procedural-steps-taken-scientific-information-after-authorisation_en.pdf) specifies testing before treatment and every two to three months until the drug is discontinued. See the [timeline, original sources and limits](burden/README.md). The exact 2021 copy cited by the authors remains to be checked. This is a proposed correction to a description of European guidance. No conclusion about individual care or causation follows.

## Findings to verify first

| Claim and source | Best-supported interpretation | What remains uncertain and why it matters |
|---|---|---|
| [Randomized trial](targets/README.md), Supplementary Table 1 and Figures 3 and 5 | One phase II EMC per arm. Monotherapy shows about +5% and 18 weeks in both places. The combination EMC label appears beside about +26% and six weeks in Figure 3B but −1% and 18 weeks in Figure 5D. | Treatment time and time on study could differ. The direction of target change also differs. Verify label assignment and scan dates. Do not infer an individual overall or lung response. |
| [NY-ESO-1 review](chondroid/README.md), reference 55 | The review ascribes positive staining in EMC to Endo et al. The [original Table 1](https://www.nature.com/articles/modpathol2014155/tables/1) lists zero positives in five EMC specimens. Other categories in the citation check agree. | Remove that attribution for EMC. Five negatives cannot rule out expression elsewhere or establish treatment benefit. |
| [Surgery and recurrence](burden/README.md), Tables 2 and 4 | The seven EMC observations support two local, one regional and two distant recurrences. The numbers can overlap. In the entire 242-person high-risk group all three reported mean and median time pairs violate bounds for ordinary summaries of the same observations. | Ask for estimator, risk set and time origin. Keep the verified counts. The mixed-group problem cannot supply replacement EMC recurrence times or a margin recommendation. |
| [Lung radiation](burden/README.md), Tables 2–4 | Five patients have EMC. Response categories span 271 nodules in a mixed series with 276 treated nodules and three unevaluable patients. | One person may contribute several lesions. Seek the mapping before calculating rates. No EMC-specific response follows. |
| [Drug combinations](regimens/README.md), primary tables | The only EMC in one docetaxel series had progressive disease with cyclophosphamide. A separate olaratumab series lists three EMC cases among 172 evaluable patients. Histology counts sum to 162 and response counts to 173. | Neither a missing histology nor a response can be assigned to EMC from the gap. Preserve the original discrepancy. |
| [Trabectedin follow-up](imaging/README.md), matched classifications and supplement | In Rome, identical totals conceal four classification changes among 37 people. In YON-SAR, stable disease differs by one between the main table and supplement. The objective response total agrees. | Histology keys and overlap with TrObs remain open. These data cannot resolve the earlier TrObs survival plot question. |
| [Molecular diagnosis](profiles/README.md), [staining](stains/README.md), [diagnostic series](lesions/README.md) and [prediction models](models/README.md) | Initial diagnoses can change on review. Assay interpretation, aliases and reference populations affect what qualifies. Rounding inputs to four decimals reproduces two initially discrepant model AUCs. | Preserve that counterexample. Request the precision and analysis units before calling a calculation error. Images from one person cannot be counted as independent patients. |

[Evidence table](evidence.csv) gives each original claim, source and location, comparison, status, practical reading and root identifier. [Reports](reports.csv) links earlier and current tests. [32 human verification questions](priorities.csv) are ordered for review before opening the comparisons. No independent human review is recorded. Correct, conflicting and uncertain results all remain visible.

Two rows refer to actual public notices. The [ethics correction](https://pubmed.ncbi.nlm.nih.gov/32656080/) expands institutional attribution. The [biomarker notice](https://pubmed.ncbi.nlm.nih.gov/32611736/) flags a table field, with the full replacement still needed. Neither confirms the new proposed clinical corrections. The 78% complete response claim in the paragraph before reference 56 of a review led back to [links-01 through links-04](../2026-12-16-emc-recurrence/evidence.csv). The cited nonrandomized study reported seven confirmed partial responses among 37. The repeat check adds no independent error.

## Audit accounting

[Protocol](../2026-12-16-emc-systematic/protocol.md) and dated amendments apply. Retain the 15 December 2026 cutoff and separate newer work. [Discovery](additions/README.md) linked 27 of 69 occurrences and added 42 candidates. [Paired screening](screen/README.md) addressed every addition. This was a targeted follow-up across streams. The multilingual inventory and search refresh remain open.

| Public reports examined here | Full AI audit | Partial | Excluded |
|---|---:|---:|---:|
| Cardiac, lung, surgery and diagnostic boundaries | 16 | 0 | 0 |
| Chondrosarcoma classifications and citations | 5 | 8 | 0 |
| Trabectedin imaging and related reports | 0 | 5 | 2 |
| Lesions and differential diagnosis | 4 | 9 | 0 |
| Models and related series | 9 | 3 | 0 |
| Molecular profiles | 11 | 1 | 0 |
| Treatment regimens | 9 | 2 | 0 |
| Additional staining reports | 6 | 2 | 0 |
| Additional trials and biomarkers | 5 | 2 | 1 |
| **Total** | **65** | **32** | **3** |

The [changes](transitions.csv) include 47 pending and 18 partial reports brought to full AI coverage, no previously complete report removed, three exclusions and 42 new candidates. Two exclusions cover only other diagnoses. The third is a biomarker paper whose eligibility list mentions EMC without documenting any EMC specimen, participant or attributable result. Reopen if linked evidence changes this. Full coverage means all six required areas were addressed for the available version. It allows documented unresolved interpretations. Missing applicable materials keep a report open.

[Tracker](../../emc-review-progress/README.md) compared with main at `0a0ead4fed`. Full 262 → 327, excluded 54 → 57, partial 267 → 272, inaccessible 2 → 2. Open 6,032 → 6,006. Of the 6,390 known candidates including contextual records, 384 have an AI disposition of fully audited or excluded (6.01%, previously 316/6,348 or 4.98%). The total number of eligible papers remains unknown.

The 386 checks across 100 reports comprise 98 primary, 146 secondary, seven downstream and 135 mixed-context checks. They include 160 compatible, 99 conditional, 67 unresolved, 58 conflicting as printed and two with public corrections. Several can test one root issue. The cumulative 6,442 checks on 621 records cannot estimate the frequency of errors.

## Independent challenge and pilot

[Run log](run.csv) records the second pilot run through challenge, before release verification. The lower-cost screen remains suspended. Two strong screen readers, three parallel audit assignments and a separate challenger used six worker positions. Two additional disjoint report batches followed. Strong readers challenged other assignments using public sources with judgments withheld. Existing published material and prior context can reveal clues. This is AI cross-checking. It does not substitute for independent human review.

The final blind routing file contained 283 tasks. [Challenge readings and adjudications](challenge.csv) preserve all 295 distinct tasks actually reviewed, including all 42 screens, all 226 comparisons outside the compatible class, 17 compatible comparisons (16 final sample and one earlier), seven completion checks and all three exclusions. Challenges to two reports prompted four extra checks on nodule counts, survivor descriptions, tumor grade denominator and the Ewing exclusion rule. We rechecked the tables and retained those findings with their limits. No report disposition changed on challenge.

The previous pilot checkpoint added 41 full audits. This run added 65. The pre-change five-checkpoint mean was 27.2. Different papers, two observations, suspension of the cheaper approach and no cost or usage measurements preclude attributing a gain or claiming savings. Compare five actual run logs, including missed runs, with the tracker history. Keep only demonstrated improvements.

## Reproduction

From the repository root, run the commands below. See each section for the source receipts, tests and limits. The optional second argument to `replay.py` is a local cache root with one `section/raw` directory per section. Public URLs may change. Where a redistributable public copy is unavailable, use the dated receipts to identify the version. The archive excludes raw papers and participant data. Manual figure readings still require independent verification.

```sh
python -B research/analyses/2026-12-17-emc-denominators/replay.py
python -B research/analyses/2026-12-17-emc-denominators/workbook.py /tmp/EMC-denominators.xlsx
python -B research/emc-review-progress/track.py
python -B research/emc-review-progress/verify.py
python -B research/emc-review-progress/batch.py --history 5
```

Continue from the [handoff](handoff.txt). Keep unpublished information outside the research record.
