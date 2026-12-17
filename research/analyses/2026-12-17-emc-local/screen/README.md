---
id: DOC-EMC-LOCAL-SCREEN-20261217
title: How were 123 new leads read?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Record every independent AI assignment, vote and unresolved difference.
scope: Candidate screening across all streams with no eligibility decision from votes.
audience: [external reviewers, maintainers]
---

# How were 123 new leads read?

Two AI readers per entry used [123 titles or placeholders](roster.csv) and 72 available abstracts. Six assignments covered the first 116 records. Three author-search hits, two staging and imaging references and two final leads followed. Each pair received the same inputs without each other's votes. They shared one AI workflow and could have prior topic knowledge. None was assigned a record first registered through their own file. This was not blinded human review.

[Votes](votes.csv) use P for primary, S for secondary, H for both, L for nonclinical, C for a correction, D for other and U for uncertainty. Y, ? and N indicate explicit, possible and unindicated research material. Empty hit fields in [decisions](decisions.csv) indicate no body search as part of this assignment.

**Eleven disagreements** affect routing or research material. Keep the unidentified bibliography at 5 open. Inspect spinal and extracranial histology, tracheal disease and histology-specific treatment at 14, 22, 23 and 29. Investigate comparator material across a solitary fibrous tumor report and related versions at 46, 88, 93, 98 and 104. Rank 123 is an indexed notice on a carcinoma staging reference. Verify what changed and whether it bears on the case. Other disagreements were absent. Agreement about a different disease still requires an exclusion decision. Rank 121 is a particularly useful lead for a full-text check of vulvar imaging and citation context.

Run `python -B check.py` here. Supply the raw directory to regenerate the [reader input fingerprint](sources.json). Each block is the rank followed by a period, space, title, newline, joined abstract text normalized for whitespace and one final newline, in roster order.
