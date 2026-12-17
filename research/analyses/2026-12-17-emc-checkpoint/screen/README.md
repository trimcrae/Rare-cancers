---
id: DOC-EMC-CHECKPOINT-SCREEN-20261217
title: Two AI readings for every addition
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Preserve disagreements and eligibility questions.
scope: Multilingual discovery after the initial inventory.
audience: [external reviewers, maintainers]
---

# Two AI readings for every addition

Two other AI agents received just rank, title and available abstract for each record. Of 323 records, 291 had abstract text and 32 had titles only. English, Chinese, French and unspecified language codes remain as supplied. Hashes reproduce the reader inputs. Votes were independent at the output stage. Agents share model and task context. No human screening or exclusions follow here.

P indicates human clinical material, S secondary reporting, H both, L laboratory or diagnostic, U unclear, D other and C correction. These indicate report type across **all diagnoses**. Y, N and ? flag possible EMC material. Preserve all 25 type and 30 material disagreements. Clinical plus laboratory flags route through clinical review with a second methods check. Primary and review combinations need both. Ambiguous routes stay open. A route is a suggestion for retrieval. Body fields are empty at this step. The separate report ledger controls decisions.

Recheck the pulmonary biopsy at rank 61 in full text. See the metadata issue at rank 62 in [lung cases](../lungcases/README.md). Avoid equating renal mesenchymal disease (59) with myxoid. Trial design (319) is separate from results. Run check.py with the screen raw directory to validate both reader inputs and the paired decisions.
