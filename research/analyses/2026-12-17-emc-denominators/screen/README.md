---
id: DOC-EMC-DENOMINATORS-SCREEN-20261217
title: Independent screening of 42 additional reports
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Preserve provisional paired readings, disagreements and escalation to public sources.
scope: All new identifiers in this packet. Strong AI readers only. Human verification pending.
audience: [external reviewers, maintainers]
---

# Independent screening of 42 additional reports

Two strong readers had the same ranked title and available abstract without the other reader's vote. **Forty abstracts, two titles only.** All were retained. The [roster](roster.csv) supplies the rank, stable identifier, input file and SHA-256 of the exact ranked text. Use [votes](votes.csv) and [routing](decisions.csv) together. The separate [challenge](../challenge.csv) includes every rank, exceeding the final sample. That reader saw some metadata in earlier source checks and recorded this where relevant. Independence refers to withholding the other judgments, with no claim of human review.

The two original reader positions are astraA (models) and astraB (lesions for ranks 1–39, chondroid for the three late references, ranks 40–42). All contributors used gpt-6.3-astra. The lower-cost shortcut remains suspended following the [failed controls](../../2026-12-17-emc-intervals/screen/README.md). Ranked JSONL and the two sets of judgments remain in scratch. No judge could exclude a report from its screen.

P denotes a clinical primary report, S a synthesis, L laboratory or pathology, H hybrid, C correction, U uncertain. N indicates little apparent EMC material and ? indicates uncertainty. A routing code directs further reading. Blank body fields are unassessed at this stage.

| Disputed ranks | Disposition after challenge |
|---|---|
| 13, 14, 16, 22 | One reader saw possible relevance to the differential diagnosis, one saw little. Keep each for inspection of the specimen tables, molecular comparisons and any explicit EMC diagnosis. |
| 19 | The fusion case spans clinical and pathology content. Verify both before assigning its role. |
| 39 | No abstract. The title alone cannot resolve the original nasal tumor diagnosis or skeletal origin. Retrieve the report. |
| 42, agreement but no abstract | Inspect the full biomarker correction against the earlier central test table. |

Forty-one remain pending and rank 9 now has a [partial comparison](../imaging/README.md). An original paper can have a claim checked through a review without the cited paper itself qualifying for completion. Run `python -B check.py` in this folder. With the external raw directory, the check rebuilds the inputs including the two preprints and the right column of the review PDF. Refresh full evidence for these candidates before any exclusion.
