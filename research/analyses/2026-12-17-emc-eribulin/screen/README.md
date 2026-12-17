---
id: DOC-EMC-ERIBULIN-SCREEN-20261217
title: How were the new candidates read?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile two AI readings for each new candidate.
scope: Separate metadata screening, paper decisions and human verification.
audience: [external reviewers, maintainers]
---

# How were the new candidates read?

The [roster](roster.csv) adds 61 candidates, including 52 with abstract text. Each received two [AI readings](votes.csv) without access to the other vote. These were independent assignments within a common AI workflow. Some readers knew sources from earlier tasks, including one reader of rank 20. Treat these as paired machine readings. They do not constitute blinded human review.

The first 51 records went in rotating pairs. Two smaller rounds added a guideline, a diagnostic review, three differential sources and five citing reports. For rank 52 the abstract feed appends a terminal period to the article title. The identifier matches. The [source ledger](sources.json) records the combined metadata hash. Clinical codes P, S, H, C, L, D and U route to primary, secondary, hybrid, correction, nonclinical, other and uncertain work respectively. Y, ? and N signal explicit, possible and unindicated research material. Blank text-hit fields reflect a metadata assignment only. Subsequent source work is recorded separately.

**Three pairs differ.** At rank 16 the lung case received one uncertain and one primary reading and different material codes. [Full source work](../foot/README.md) confirms the treatment episode and leaves the diagnosis open. For ranks 31 and 52 both readers were uncertain about clinical inclusion and differed on material. The guideline's follow-up reference to extraskeletal chondrosarcoma and the full mixed-sarcoma literature need subtype checks. Neither agreement on a different disease nor a mention is an exclusion decision. See [all routing reasons](decisions.csv).

Run `python -B check.py` with the optional archived metadata directory. Next retrieve the remaining mixed reports, particularly ranks 13–16 and 48–51. Preserve alternate labels.
