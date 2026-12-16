---
id: DOC-EMC-LANDMARKS-SCREEN-20261216
title: Two AI readings for each of 240 candidates
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Record the next screening assignments and retain disagreements for inspection.
scope: Additional records followed by linked originals in the existing review.
audience: [external reviewers, maintainers]
---

# Two AI readings for each of 240 candidates

[Selection](../catalogue.py) takes the 78 unscreened additions and then 162 remaining PubMed records in frozen linked order. The [roster](roster.csv) retains 211 abstracts and 29 title-only entries. English was the first recorded language or the working title language where metadata were missing. This tranche doesn't restrict future searches by language. Public inputs in [receipts](sources.json) include five DOI to PubMed mappings, four other OpenAlex abstracts or title records and the initial F1000Research version for rank 7. Keep [the later revision](https://pubmed.ncbi.nlm.nih.gov/33796273/) separate. Rank 1 uses the previously recorded title only.

Three AI pairs received disjoint blocks by rank modulo three. Growth and geisflow took ranks 1, 4 and so on, anemia and arrays started at 2, kit and wounds at 3. Each reader saw 80 records without the partner's votes. Shared models and related work limit independence. No human screen. [Decisions](decisions.csv) preserve the [votes](votes.csv).

- Clinical or context codes include P primary, H hybrid, L laboratory, D different or incidental context, C correction and U uncertain. The pairs agree on 129 U, 98 D and one each H, P and C. Ten differ.
- Material signals matched as N on 161 and ? on 46. The remaining 33 differ. All 38 records with a disagreement on either dimension get a specific follow-up. Retain uncertain and split calls for full-text resolution. No code completes or excludes a report.
- The earlier text pattern returned hits in four of 96 available archived bodies including separately stored tables and figures. Five meeting records without body paragraphs remain open. Rank 105 illustrates why a pair of D votes still needs inspection. Rank 203 uses EMC for effector memory cells. Recheck rank 101's paired tumor types and treatment citations. For the [rank 142 correction](https://pubmed.ncbi.nlm.nih.gov/31579002/) retain the earlier [notice scope](../../2026-12-16-emc-systematic/notices/README.md) until actual wording is recovered.
- Rank 89 led directly to the [French study](../french/README.md). This cohort is missing from simple title searches for the full subtype name.

Run `python -B check.py` for vote reconciliation and add a directory of original files for source hashes, normalized input digest, and lxml text checks. Reader judgments cannot be regenerated automatically.
