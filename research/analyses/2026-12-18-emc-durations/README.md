---
id: DOC-EMC-DURATIONS-20261218
title: EMC treatment duration, precision and clinical attribution
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Identify what can be inferred about response, lung disease and exposure from the published evidence.
scope: Dated systematic review packet 25 under amendment 3. Human verification pending.
audience: [external reviewers, maintainers]
---

# Which treatment claims hold up?

The [pazopanib trial](https://pubmed.ncbi.nlm.nih.gov/31331701/) reports four responses among 22 people assessed. That 18% checks out. **The precision of the estimate needs clarification.** The registered plan calls for exact confidence intervals. A standard exact calculation gives 5.19% to 40.28%, compared with 1% to 36% in print. A different, approximate calculation can reproduce the printed rounding. We have no basis to replace the published limits or change the trial conclusion. See the [assumptions and falsification test](protocols/README.md), [numerical comparisons](protocols/intervals.csv) and [linked correction record](https://pubmed.ncbi.nlm.nih.gov/31579002/). Its text remains unavailable.

A [subsequent review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) quotes the same interval correctly. A [different case report](https://pubmed.ncbi.nlm.nih.gov/38599736/) cites a [Meckel diverticulum malignancy study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6068795/) for pazopanib. That study provides no EMC treatment evidence. Use the phase II trial for the response count. No comparative advantage or patient-specific benefit follows.

[Review questions](priorities.csv) · [Claim comparisons](evidence.csv) · [Report links](reports.csv) · [Changes](transitions.csv) · [Challenge ledger](challenge.csv) · [Next steps](handoff.txt)

## Clinical and molecular findings

| Question | Best supported reading | What to check next |
|---|---|---|
| [How long did sunitinib responses last?](sun/README.md) | Assuming final, mutually exclusive reasons for stopping, three to five of six responders could still have been taking treatment in the 2016 update. The later review's nearly two years pertains to different tumors. | Obtain responder-level dates and distinguish treatment time, restarts and duration of response. |
| [Can we isolate lung response?](protocols/README.md) | At least 23 of 37 with measured tumors confined to lung received combinations if Table S6 and Table 1 group the same patients. The main totals alone imply at least 19. | Reconcile the regimen counts. Unmeasured disease elsewhere is possible. No individual EMC exposure or lung outcome is identifiable. |
| [Do the trial clocks agree?](schedule/README.md) | Two nonrandomized records refer to randomization for survival. The ImmunoSarc abstract's last accrual month is later than registered completion. Three protocol versions cap age at 80, while the abstract reports up to 83. | Verify actual time origins, final visits and when age was measured. Age is conditional here. No eligibility violation established. |
| [Can a pooled EMC observation be assigned to a drug?](pool/README.md) | Seven registry checks do not identify the parent trial. A mortality timing discrepancy in one mixed cohort stays in context. | Obtain a histology-by-study breakdown and verify the adverse event reporting window before estimating mortality. |
| [Which cases document metastatic disease?](presentation/README.md) | The ileal report describes forearm spread. A primary-bed recurrence and its timing need separate evidence. A mixed nodal study lacks a usable subtype crosswalk. | Recover the five incomplete clinical articles and clinical histories. Check variant fusions against the original assays. |
| [What did studies count after surgery?](revisit/README.md) | One EMC patient contributed two postoperative imaging findings. The [wound trial](https://pubmed.ncbi.nlm.nih.gov/12103287/) measured wound complications broadly. Its 35% and 17% cannot be assigned specifically to wound opening. | Verify image provenance, endpoint definitions and actual margins. Two nonspecific cartilage tumor labels remain unassigned. |
| [Do patient, tumor and assay counts match?](markers/README.md) | Two patients in the older diagnostic study had lung metastases. In a separate series, ten tumors came from nine people. Five had local recurrence, five had metastasis and three had both, leaving seven distinct patients with either. | Confirm the CS6 assay status, chromosome bands, exon label and specimen keys. Case 8 overlaps the earlier TCF12 report. Avoid double counting. |
| [Who could enter the comparator trials?](criteria/README.md) | Six national entries support the prior-treatment requirement. The GeDDiS day-eight dose for the reclassified patient is unresolved. | Obtain the dated amendment trail and individual dosing evidence. Keep pooled treatment-order discrepancies outside EMC-specific counts. |

## What changed in the inventory?

The [live tracker](../../emc-review-progress/README.md) uses current assignments. This checkpoint is fixed relative to a7bf146d9a. [Amendment 3](../2026-12-16-emc-systematic/protocol.md) preserves the 15 December 2026 cutoff and the separate later-work stream. All rates below measure source coverage. Eligibility and the total number of identifiable EMC reports remain open.

| Priority | Fully audited by AI | Change in full / assigned | Flagged records | Of those, fully audited |
|---|---:|---:|---:|---:|
| Tier 1 | 259/577 (44.89%) | +14 / +3 | 145 (+8) | 132 (+7) |
| Tier 2 | 12/112 (10.71%) | 0 / −2 | 6 (0) | 4 (0) |
| Tiers 1 + 2 | 271/689 (39.33%) | +14 / +1 | 151 (+8) | 136 (+7) |
| Tier 3 | 116/5,620 (2.06%) | 0 / +19 | 32 (0) | 30 (0) |
| All candidates | 387/6,674 (5.80%) | +14 / +19 | 183 (+8) | 166 (+7) |

Six articles and eight public registry snapshots reached full AI coverage. Three of the six articles had partial checks. Two diagnostic articles moved from Tier 2 to Tier 1 because their tables show actual metastases or outcomes. A postoperative imaging study moved from unassigned to Tier 1. These are three of the 14 completions. Tier 3 targeted-or-full coverage rose from 116/5,601 (2.07%) to 124/5,620 (2.21%). Eight targeted reviews retain pending eligibility. There are 298 unassigned (−1) and 67 excluded (unchanged). The status totals are 5,909 pending, 309 partial, 387 full, two inaccessible and 67 excluded.

**Provisional problem groups** rose from 459 to 479. There are 443 in at least one full audit (+19) and 36 only in partial reviews (+1). Of the 20 newly counted groups, 18 arose from new comparisons on seven records. Two previously recorded groups on [the surgical report](../2026-12-16-emc-safety/bleed/checks.csv) now count because eligibility was established. Across 183 flagged records, 17 remain partial. Each eligible canonical record counts once even when it has multiple flags.

Of 211 checks on 41 records, 60 agreed, 93 were conditional, 35 unresolved and 23 showed a conflict as printed. Four of the 23 concern mixed context. Two of the other 19 reflect the same CS6 testing gap. The tally includes only active primary or secondary conflicts attributed to eligible records. Neither accurate downstream repetition nor uncertain methods, public correction links or mixed comparisons add a problem group. Independent human checks remain pending. These figures cannot estimate error prevalence.

## Reproduction and limitations

- [Discovery](additions/discovery.csv) and the [source metadata](additions/pubmed.json) document 30 routes, 11 already linked and 19 new contextual leads. No newly focused paper entered the citation pool. The ranked snapshot still has 492 of 554 focused records covered and 59 of the top 100 assigned to Tier 1. Preserve the original searches and refresh at synthesis. The targeted comparisons here do not exhaust citations.
- [Roster](screen/roster.csv), [paired readings](screen/votes.csv) and [screen decisions](screen/decisions.csv) preserve all 19. Eight had titles only. Both readers identified the correction at rank 10 and disagreed on its relevance. The corrected passage still needs verification. Keep the two similarly titled doublet records distinct. No exclusion, merger or inference of actual participation from eligibility.
- Separate strong AI readers handled disjoint source sets and independent challenges. Lower-cost screening stayed suspended. All 178 routed tasks and 36 supplemental challenges are in the ledger, including all 19 screens, six sampled clean checks and independent coverage checks on all 14 completions. A sampled comparison exposed a second question about seven versus nine tumors. We retested the gain sets across both methods, checked the threshold sensitivity and retained the abstract scope as conditional. We grouped CS6 once, separated a bibliographic conflict after source verification and held the age comparison open. No human reviewer is represented here.
- Run `python -B replay.py` here with SciPy. Append an external cache root with one raw directory per section for hash and original-source assertions. Use `python -B discovery.py CACHE NEW.jsonl` to rebuild screened text from those versions. Keep that file outside the repository. Run `python -B workbook.py OUTPUT.xlsx` with openpyxl and xlsxwriter for the reviewer workbook. Section manifests preserve source URLs, including attempted routes that returned no usable article. Compare the tracker with the base using the [documented commands](../../emc-review-progress/README.md). [Pilot log](run.csv) records work and elapsed time. No usage or cost information is available.
