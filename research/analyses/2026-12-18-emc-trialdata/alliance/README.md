---
id: DOC-EMC-ALL33-20261218
title: Which Alliance registry results can be attributed to EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check NCT02500797 against its protocol, allocation labels and linked results.
scope: Tier 1 AI registry review. Historical reconstruction and human verification pending.
audience: [external reviewers, maintainers]
---

# Which Alliance registry results can be attributed to EMC?

The [registry](https://clinicaltrials.gov/study/NCT02500797?tab=results) gives no EMC breakdown. The [first report](https://pmc.ncbi.nlm.nih.gov/articles/PMC6126546/) names one centrally reviewed EMC in each arm in Table 1, Bone/Other notes. All combination patients started treatment and the paper reports an adverse event for every treated patient. This implies some event in the combination patient if both statements hold. Severity and causation remain unknown. The single-agent assignment might have withdrawn before treatment. Neither patient's response, progression, survival nor molecular status can be recovered. The [expansion](https://pmc.ncbi.nlm.nih.gov/articles/PMC11440204/) contributes no further identified EMC case and reuses original material in correlative analyses.

## Which readings change?

- **Progression.** Outcomes 3–7 repeat a 50% increase criterion. The [posted protocol](https://cdn.clinicaltrials.gov/large-docs/97/NCT02500797/Prot_SAP_000.pdf) §11.4.3.2 and [RECIST 1.1](https://recist.eortc.org/wp-content/uploads/sites/4/2015/03/RECISTGuidelines.pdf) §4.3.1 require a target sum increase of at least 20% and at least 5 mm from the minimum. With no other progression, a hypothetical rise from 50 to 65 mm meets that criterion and misses 50%. The registry wording could delay recognition of progression. No scan-level evidence shows which rule analysts used.
- **Adverse events.** Correct the [earlier extraction](../../2026-12-18-emc-horizons/alliance/checks.csv) al29-13. The outcome heading covers grades 3 and above, but 19 and 25 refer to grade 3 rows. Maximum severity per patient and adverse event classification in §13.4 still allows overlap across classifications. The distinct counts could be 19–27 and 25–35 of 42.
- **Age.** Baseline totals give a minimum of 27 years. The single-agent initial arm includes age 21, corroborated by the original Table 1. Across groups the range is 21–85 years.

These are mixed-cohort findings. They cannot establish an EMC treatment effect. Retain the existing six-month benefit uncertainty and use the initial paper's Results for pooled progression-free survival. The registry corroborates 1.7 months on single therapy.

## What remains open?

The October 2023 posting includes one protocol with statistical plan dated May 2019. It distinguishes enrollment before and after Update 06. Two requests for registry history returned 403. The [prior review](../../2026-12-18-emc-horizons/alliance/README.md) supplies figure, supplement and notice checks. Original manuscript appendices remain open. Seek contemporaneous protocol versions, a public assessment and censoring table, maximum grades across event types and an explicit histology key before revising attribution or analysis counts.

See [15 checks](checks.csv), [coverage](coverage.csv), [plan](plan.txt) and [receipts](sources.json). Run `python check.py` offline or add the raw directory to verify cached originals and registry rows.
