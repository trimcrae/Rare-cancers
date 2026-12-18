---
id: DOC-EMC-DIAG30-20261218
title: What led to diagnosis in the iliopsoas case?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Complete the Japanese case review and resolve a second identifier for the falx report.
scope: Two Tier 1 reports with earlier partial checks.
audience: [maintainers, external reviewers]
---

# What led to diagnosis in the iliopsoas case?

[Murota et al.](https://hdl.handle.net/2433/71789) describe an unexpected finding during care for another reason. On p771, a visit for fecal occult blood testing led to palpation of a mass and then directed CT. The English word “incidentally” can describe the discovery overall but obscures the sequence. Left leg symptoms predated surgery. The next morning the patient had anterior thigh sensory and quadriceps deficits. Walking with a brace at discharge leaves functional recovery and long-term control open.

This AI review of all four Japanese pages, the English summary and actual images completes the [earlier checks](../../2026-12-16-emc-diagnosis/language/README.md) for the report. Retain the reference 12 volume discrepancy and the uncertainty over Saleh’s average follow-up. No new clinical contradiction established. The 60% lower ten-year survival limit is possible if the fourth death in [Saleh](https://pubmed.ncbi.nlm.nih.gov/1451062/) is included at year ten. This requires comparable dates and complete observation through that point. It does not validate the entire range. Verify exact event dates before reuse.

The [checks](checks.csv) use PubMed abstracts in refs for references 1, 2, 4, 5, 8 and 10–13 and the [Oliveira table review](../../2026-12-18-emc-horizons/geis/README.md) for spread. The lower-leg title is tracked as NDL:R100000136-I1573950399720842368. For refs 6 and 7 use the earlier original-language review plus ref6 and j01 records here. Ref 9 is catalogue evidence only. The [AFIP volume](https://archive.org/details/tumorsofsofttiss00rich) needs a separate reading of pp400–405. No linked notice in PubMed or repository record, no DOI identified there and no indexed citing work in the two searches. This cannot rule out later use or corrections.

## One falx report

[OpenAlex](https://openalex.org/W2074861718) explicitly joins both DOI locations with [PMID 1513440](https://pubmed.ncbi.nlm.nih.gov/1513440/). Both Crossref records identify the same article. No Crossref updates returned for either after retry. Neither PubMed record contains a linked notice. The Oxford PDF route returned a challenge and Ovid and LWW returned HTTP 402. Keep the [falx review](../../2026-12-17-emc-reconciliation/falx/README.md) partial pending original pages. Identity does not resolve the recurrence date.

[Coverage](coverage.csv) distinguishes reviewed uncertainties from missing sections. Human review including Japanese verification remains pending. Run `python check.py` offline or add the raw directory to verify [receipts](sources.json).
