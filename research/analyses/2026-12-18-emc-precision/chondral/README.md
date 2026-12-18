---
id: DOC-EMC-POLISH26-20261218
title: Which cabozantinib trial includes EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Distinguish trial eligibility from outcomes and test the transfer of evidence to a mixed review.
scope: All identifiable EMC content of the 2026 Dey review and targeted source checks.
audience: [maintainers, external reviewers]
---

# Which cabozantinib trial includes EMC?

The [review](https://doi.org/10.5603/ocp.114539) correctly identifies [NCT05836571](https://clinicaltrials.gov/study/NCT05836571) on p8. On p9 it calls [NCT04551430](https://clinicaltrials.gov/study/NCT04551430) EMC-focused. That study compared cabozantinib with and without dual checkpoint blockade in soft tissue sarcoma. Its [2023 abstract](https://doi.org/10.1200/JCO.2023.41.17_suppl.LBA11504) describes selection for tumors lacking translocations. The registry excludes translocation-driven sarcomas except alveolar soft part sarcoma. The design conflict stands even if an unexpected diagnosis was enrolled. Reopen if an EMC-specific arm or dated amendment emerges. The positive secondary endpoints cannot establish response superiority or an EMC effect.

On p8 the review repeats the [dedicated combination abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513). The crude fraction gives 69.6%. The 77% estimate could reflect different handling of follow-up. The illustrative risk sequence in check 09 demonstrates possibility only. Keep one underlying result and an unresolved estimator. The review repeats the earlier-line suggestion without establishing a treatment sequence. It correctly repeats the [pazopanib](https://pubmed.ncbi.nlm.nih.gov/31331701/) response percentage without reproducing the disputed interval.

## Search boundaries

AI Tier 1 secondary audit, selected after the citation was known. Independent human review pending. The [checks](checks.csv) and [coverage](coverage.csv) concern EMC content only. No original patients added. The [receipts](sources.json) include exact URLs and retained failures. Reused GEIS responses retain their retrieval dates. Crossref dates the report earlier than receipt, both possible publication dates within cutoff.

- Europe PMC query ep returned 26 NCT04551430 records, all 26 titles screened with epall. Intersecting with “extraskeletal myxoid” in search yielded eight. Their XML trial passages describe STS, combinations or broad eligibility. PMC8678134 says all STS, an overbroad shorthand. PMC10463641 places both trials alongside one another and identifies EMC for NCT05836571. No verified antecedent for the specific focus claim in these passages. No copying inferred.
- Query geis returned eleven records from May 2025 through cutoff. XML screening for 11513, IMMUNOSARC II, 16/23 and 13.2 months found other years or histologies and no resolving EMC update. PMC12772631 is a meeting wrapper, which cannot clear all meeting material. [Yao Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12558941/) lists the reversed disease name under pazopanib and sunitinib. Route PMID 41164765 separately for recommendation verification.
- The history request hist returned 403. Use the pre-review 2023 abstract and the November 2026 registry together. ref21 and fusions returned 503, ref71 a browser checkpoint. Use PMC12504171 and PubMed XML genes and comparators. No linked erratum identified. Refresh citations and public notices before synthesis.

Run `python check.py` here, optionally appending a local directory of saved public responses for hashes and content tests.
