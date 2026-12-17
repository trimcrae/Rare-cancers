---
id: DOC-EMC-INTERVALS-SCREEN-20261217
title: Paired screening and a failed shortcut
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Preserve and replace a failed provisional screening batch before using any dispositions.
scope: Thirty-nine candidate reports. AI screening only. No human assessment.
audience: [external reviewers, maintainers]
---

# Paired screening and a failed shortcut

Two fresh gpt-6-luna readers received the same first 36 public title and abstract inputs. [Their votes](superseded.csv) failed a basic control. One called every record other, disagreeing on type on 35 of 36. Both marked every record unlikely, including the explicitly mixed lung surgery series at ranks 33–36. We suspended this use of cheaper readers, discarded all proposed routes, and commissioned two fresh gpt-6.3-astra readings for **every** input. No exclusion, merger, scientific extraction or completion depended on the superseded pass. The three late leads went directly to those two strong readers. Original inputs were byte-checked before appending ranks. Use strong paired review going forward. Do not resume the shortcut without separate validation.

[Strong votes](votes.csv) agree on type, with ten paired possible signals and one split signal at rank 18. We retained the latter for examination. The title and abstract discuss ALK-selected sarcomatous malignancies. Histology and the cited combination trial still require distinguishing disease entities. Screening cannot decide inclusion. P denotes primary clinical, S secondary, H hybrid, L research or diagnostic, D other, C potential correction and U uncertain. Y indicates explicit disease, ? possible, N unlikely. Empty body fields mean that these votes used metadata only. See [routes](decisions.csv), [roster](roster.csv), [receipts](sources.json) and [plan](plan.txt).

Run `python -B check.py` with the optional raw source folder to recover the digest of each title and abstract. Next prioritize possible cohorts and reference transfers. The independent challenge covers the entire failed batch and the late leads.
