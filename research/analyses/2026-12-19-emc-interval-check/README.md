---
id: DOC-EMC-INTERVAL-CHECK-20261219
title: What did the surgical comparator actually measure?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Check the surgery comparison and pediatric timelines against the original reports.
scope: Packet 39 under amendment 3. Publications through 15 December 2026. AI review only.
audience: [external reviewers, maintainers]
---

# What did the surgical comparator actually measure?

Two Tier 1 partial reports were each assigned to a separate Astra 6.3 reader. Public sources only. The [nine checks](evidence.csv) carry the original reading, reconstruction, uncertainty and next action. [Source receipts](sources.csv) identify the exact originals, linked files and single-paper handoffs. Independent AI challenge is separate from pending human adjudication. The December 15 cutoff and December 18 protocol amendment stand.

## Comparator for metastatic disease

[Arifin and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC13158947/) cite a retrospective series as evidence about surgery alone. Compare the last sentence citing reference 7 in the Discussion with [Ferguson and colleagues](https://pubmed.ncbi.nlm.nih.gov/20830769/), pp 373–375. All 112 patients had surgery to the primary. Table 1 also counts 69 who received radiation. The authors recorded eight local recurrences, or 7.14% across the mixed series. They did not supply a recurrence rate for surgery alone. The quoted five-year overall survival of 17% checks out. The other 8% in the paper describes survival for patients with pulmonary disease. The origin of the discrepancy is unknown.

Keep the two discrepancies in that one comparator together. Neither study establishes an EMC-specific treatment advantage. For independent verification check the local recurrence paragraph by Table 1, the overall and pulmonary curves and Table 2's unspecified extraskeletal chondrosarcoma.

The [meeting abstract](https://doi.org/10.1016/j.ijrobp.2024.07.952), poster 2948 from e426 right through e427 left, likely overlaps the journal series. The poster's 7.6 cm and 14 patients receiving immediate systemic treatment recur in the journal abstract. The journal body reports 7.3 cm and 13 treated perioperatively. Compare [the prior checks](../2026-12-17-emc-treatment/evidence.csv) before counting differences. The two-year progression-free percentages differ by seven points. Exact membership, analysis cutoffs, definitions and censoring remain unknown. The two EMC observations cannot supply a subtype estimate. Keep the [model appraisal](../2026-12-18-emc-precision/radiation/coverage.csv) open for Appendices 1–2, coding and histology estimates.

## Childhood cases

[Hachitanda and colleagues](https://pubmed.ncbi.nlm.nih.gov/2835146/), p 2526 Table 1, report two earlier girls. Compare the scan of [Kauffman and Stout](https://pubmed.ncbi.nlm.nih.gov/14031358/) p 432 Table 1 cases 3 and 5 with pp 434–435 and p 437 Follow-Up. Case 3 is age three despite faulty text extraction. Case 5 links the two-year and ten-year episodes in one child. The authors describe the early excisions as lymphangiomas and think the subsequent tumor was distinct. Reverse the patient-identity uncertainty in [link38-11-02](../2026-12-18-emc-linked/evidence.csv) only. The four-month upper bound was shortened to a point value. The source itself uses different time origins. Preserve historical terminology, no exact survival or modern diagnosis.

Next use this shared reading for the Hara comparison on p 402, keeping the timeline distinct from time to death after treatment. For the 1988 report still obtain Enzinger and Shiraki, Dehner's seminar, the Jessurun scalp report and Bras. Check ages, attribution and follow-up before closing.

## Test run

Manual test from 45a55c3068 on December 19 UTC, approximately 00:24–00:28 through review. The [combined retrieval pass](../../emc-review-progress/recover.py) covered 351 priorities and 674 distinct article routes. There were 58 verified local originals and 293 unconfirmed. An index rate limit was followed by alternate checks across 293. No new public or archive leads. Reused five verified files. No new screens. Two papers had new supporting evidence and neither had all outstanding sources. Forecast zero closures for this pair. No new audits, reopenings, additions, exclusions or moves. Backlog unchanged. The shortfall against 25 was at source readiness. Do not reassign these two without new evidence. Attributable usage unavailable. Prior five actual runs averaged 7.4 versus the earlier all-tier 27.2. Including this manual zero in place of the oldest gives 8, 5, 22, 1, 0 (7.2). This short test does not estimate sustained throughput.

The independent challenger reconstructed all nine comparisons before reading the reviewers' results. Seven masked tasks included one sampled agreement. See [reconciliation](challenge.csv). No material challenge miss. No public correction inferred. Run `python -B replay.py /workspace/scratch/emc-source-pool` here to verify the files and arithmetic.
