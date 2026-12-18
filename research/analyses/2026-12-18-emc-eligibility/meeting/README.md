---
id: DOC-EMC-MEETING27-20261218
title: What can the three JCO meeting reports establish?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Test surgical denominators, treatment definitions and phase-specific attribution.
scope: Published abstracts e23561, 11059 and 11515 and direct study links.
audience: [external reviewers, maintainers]
---

# What can the three JCO meeting reports establish?

## Surgery and inflammatory markers

The [ASCO deposit for e23561](https://api.crossref.org/works/10.1200/jco.2026.44.16_suppl.e23561) matches the complete indexed abstract. Among 37 people treated with curative intent, the reported grades account for 34 and margins for 35. **24 of 37 had R0 resections.** Five had metastases at diagnosis. The time origin and risk set for distant metastasis-free survival need clarification before using that estimate in localized disease.

The methods define the lymphocyte-to-monocyte ratio (LMR). Results associate low LMR and low MLR with longer survival. If MLR means its reciprocal, the two rankings reverse for the same positive specimens. Even then, ties and assignment of the median to both high groups can change the comparisons. The abstract leaves MLR undefined and gives no group counts, curves or individual tests. Withhold a directional recommendation. The reported NLR tendency did not reach significance.

## Sunitinib

[11059](https://api.openalex.org/works/https://doi.org/10.1200/jco.2016.34.15_suppl.11059) updates the [ten-patient series](https://pubmed.ncbi.nlm.nih.gov/24703573/). Six partial responses among eleven treated include two at the higher dose. Failure after escalation, progression during interruptions and final stopping are different events. Three stopped for toxicity. The six expression profiles cannot independently validate selection by fusion partner. Retain [paioli-24 through 32](../../2026-12-17-emc-local/paioli/checks.csv) and [sun-04 and 05](../../2026-12-18-emc-durations/sun/checks.csv). The [pazopanib recruitment interval](https://doi.org/10.1200/JCO.2017.35.15_suppl.11062) supports the historical trial timing without identifying the patient exposed to both agents.

## IMMUNOSARC

[11515](https://api.openalex.org/works/https://doi.org/10.1200/JCO.2018.36.15_suppl.11515) reports phase I only. The [later article](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) separates one chondrosarcoma from zero EMC in phase Ib. All four EMC enrollments and the reported EMC partial response belong to phase II. Keep phase I as context. Among 14 evaluable phase I participants the response count changed from six to seven, with one more ASPS response. Toxicity counts also differ across versions. Verify dates, coding and central review before drawing conclusions about changes. Reopen on a diagnosis revision or linked EMC observation.

## Verification limits

The older DOI records have no Crossref abstract. The OpenAlex published-version records contain continuous text from abstract number through Conclusions (379 positions for 11059) or registration (360 for 11515). This verifies the indexed text only. Publisher access failed for [11059](../../2026-12-18-emc-durations/sun/sources.json), [11515](https://doi.org/10.1200/JCO.2018.36.15_suppl.11515) and [e23561](https://doi.org/10.1200/JCO.2026.44.16_suppl.e23561). Obtain the JCO supplement pages to verify rendering and any omitted material. Track posters and subsequent articles separately. Crossref update queries returned zero for all three. This cannot rule out changes. The targeted author search returned an already tracked review only. No new direct EMC lead emerged.

AI checks only. Run `python -B check.py` here. Add the response directory as an argument to verify hashes, section anchors and indexed positions. [Checks](checks.csv) · [Coverage](coverage.csv) · [Receipts](sources.json).
