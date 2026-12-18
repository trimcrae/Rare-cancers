---
id: DOC-EMC-TRIALDATA-PDR-20261218
title: What can the spartalizumab registry add to the illustrated EMC course?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check the posted trial populations, exposure, response, survival and harms against both linked reports.
scope: NCT02404441, AI review only. Mixed-population findings remain separate.
audience: [external reviewers, maintainers]
---

# What can the spartalizumab registry add to the illustrated EMC course?

[Naing and colleagues, Figure 2B](https://pmc.ncbi.nlm.nih.gov/articles/PMC7073791/#F2) show one person labelled EMC with best stable disease followed by progression at 5 mg/kg every four weeks. The [posted results](https://clinicaltrials.gov/study/NCT02404441?tab=results) add context for those ten participants. None had an objective response. Two met disease control criteria by RECIST and three by immune criteria. The registry gives no individual immune assessment, organ response, adverse-event term or survival time. Count the illustrated course once. Keep the 261 expansion participants separate from the 58 in escalation.

**Qualify [reg32-10](../../2026-12-18-emc-followup/registry/checks.csv).** The registry calls all four progression-free survival medians percentages. It reports 1.8 under both criteria for the ten-person group. Months are plausible but require confirmation. [Capdevila and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC7476256/) report matching values in months for the thyroid expansion group. Two other escalation groups have conflicting denominators. One table implies 63 people in a phase with 58. Do not transpose medians by assumption.

All 56 response and disease-control percentages and exact 90% limits reconcile. The response-duration tables raise separate questions about a 61-day window containing a 261-day duration and limits described as both full range and confidence bounds. These are mixed trial issues. They do not overturn the EMC observation or establish a therapeutic effect. Preserve the original [article audit](../../2026-12-18-emc-antigens/phaseone/checks.csv) separately.

The [checks](checks.csv) number results O1–27 by order in the [public record](https://clinicaltrials.gov/api/v2/studies/NCT02404441). See the [protocol](https://cdn.clinicaltrials.gov/large-docs/41/NCT02404441/Prot_000.pdf), [analysis plan](https://cdn.clinicaltrials.gov/large-docs/41/NCT02404441/SAP_001.pdf), [coverage](coverage.csv) and [receipts](sources.json). Run `python check.py` offline or append a directory of originals named by receipt key for source checks including exact binomial inversion and event reconciliation. The [tracker](../../../emc-review-progress/README.md) distinguishes report completion from human verification. Reopen on revised endpoint labels, source tables clarifying analysis sets or linked participant data. No standalone efficacy claim follows.

The [attachment audit](protocol.txt) covers both revised plans. Preserve the dose ratios separately from percentage increases. Clarify the discrepant immune response timing in the duration entries against the analysis plan before using them. The actual implementation remains unknown. The previously inferred time unit in reg32-10 requires the qualification above.
