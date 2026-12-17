---
id: DOC-EMC-RECONCILIATION-SCREEN-20261217
title: Independent routing before retrieval
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Preserve uncertainty, disagreement and the reason for each retrieval route.
scope: New records since the comparisons packet.
audience: [external reviewers, maintainers]
---

# Independent routing before retrieval

Two AI agents other than the contributor read each record by rank, title and available abstract. Each produced a separate vote, with no exposure to the other vote requested. They share model and task context. No independent human review. Of 419 additions, 391 had abstract text and 28 were shown with title only. Metadata includes English, German, Korean, Russian, Japanese and undetermined codes. Publication language does not necessarily match that of the abstract. File keys and digests reconstruct all four batches.

P means primary clinical, S secondary, H both, L laboratory, molecular, diagnostic or computational, U uncertain, C possible correction, D other. Y, N and ? indicate explicit material, unlikely or uncertain. There were 36 differences in type and 42 in possible material. Even concordant negatives need checking. No vote identified an unambiguous EMC case in the text shown. A record can still be relevant in the full text, including trial comparisons. Preserve the original votes in votes.csv. decisions.csv gives the retrieval route, with unresolved content type or histology kept open. See the live tracker for report-level decisions.

Test the paired pulmonary growth studies at ranks 264 and 267 for a shared group of 52. Verify exact diagnostic subtypes at 302 and 332. Distinguish eligibility from actual enrollment for the records at 327 and 328. Run check.py against the raw screen folder to verify every input.
