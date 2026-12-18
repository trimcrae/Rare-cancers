---
id: DOC-EMC-OUT32-20261218
title: How many tumors invaded adjacent structures?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Test published imaging counts, patient histories and clinical denominators.
scope: Five eligible Tier 1 cohorts with partial AI audits. Human verification pending.
audience: [external reviewers, maintainers]
---

# How many tumors invaded adjacent structures?

**Withhold the invasion percentage.** [El Kandoussi et al.](https://link.springer.com/article/10.1007/s00256-024-04800-6) report 11 of 16 patients. [Table 2](https://link.springer.com/article/10.1007/s00256-024-04800-6/tables/2) gives ten across four sites with one upper extremity assessment missing. If both refer to the same imaging definition, the alternatives are 68.75% and 62.5%. This supersedes the advice in imaging-37 and pairs-01 to retain the numerator. Verify the scoring method and rows before choosing either.

[Figure 2](https://link.springer.com/article/10.1007/s00256-024-04800-6/figures/2) calls case 15 a man. [Table 1](https://link.springer.com/article/10.1007/s00256-024-04800-6/tables/1) marks the same 62-year-old with a 25.1 cm thigh tumor F. The table reproduces the overall sex counts. Both this caption and [Figure 1](https://link.springer.com/article/10.1007/s00256-024-04800-6/figures/1) describe central necrosis in separate lower limb cases. Table 2 lists one there. The identities of the 11 evaluated for necrosis remain unknown.

Fourteen of 30 rows list metastases. Six patients had persistent metastatic disease at last contact among 28 followed. The two without follow-up came for second opinions. Neither number measures postoperative incidence.

## Can the Toronto MRI findings identify later lung spread?

[Ashburner et al., Table 2](https://link.springer.com/article/10.1007/s00256-025-05050-w/tables/2) show nodal spread before surgery in two of the five patients with later lung detections. [Table 3](https://link.springer.com/article/10.1007/s00256-025-05050-w/tables/3) tests metastatic disease generally. The [earlier Toronto analysis](../../2026-12-14-emc-nagoya/toronto/README.md) already found a possible binary likelihood ratio fit and questioned the three-group exact fit. [Figure 6](https://link.springer.com/article/10.1007/s00256-025-05050-w/figures/6) and [Figure 8](https://link.springer.com/article/10.1007/s00256-025-05050-w/figures/8) describe sparse and mixed enhancement with nodal spread. Both describe low or predominantly low T1 signal.

Our exploratory sensitivity check allows one metastasis-negative patient omitted from the 34 with contrast, motivated by earlier fits at 43 of 44 for other variables. If both illustrations count, two hypothetical three-group exact fits at 33 put the largest observed fraction outside the solid group. Neither identifies the authors’ actual test or refutes the reported direction. The earlier binary T1 reconstruction also needs scrutiny if those two patients were coded hypointense. Obtain endpoint definitions, group counts and actual methods before interpreting the association.

## Other cohorts and access

The [review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) cites [Gusho](https://pubmed.ncbi.nlm.nih.gov/35962783/) for R1 relapse, [Brodsky](https://pubmed.ncbi.nlm.nih.gov/36825763/) for spread after local treatment and [Shao](https://pubmed.ncbi.nlm.nih.gov/27402218/) for a head and neck ratio. Preserve the earlier record-margin, brod-ever and review-shao cautions. Their abstracts supply whole-series figures. Shao’s marker percentages admit a common denominator of 28 under ordinary rounding. This is a hypothesis to check against stain records.

[Coverage](coverage.csv) records missing methods and supplements. No full article obtained for these five. OpenAlex listed no PDF or retraction, Crossref showed no update-to and Europe PMC returned no linked correction in the retrieved records. Separate notices remain possible. Boston, Toronto, Michigan and Chinese affiliations differ. The US collaborative enrollment window overlaps Michigan’s. Shared referrals or reused cases remain possible. Do not pool. No additional independent cohort identified.

[Checks](checks.csv) extend prior partial work. [Receipts](sources.json) include failed routes. The prior presentation Figure 8 caption and geis review XML were reused after hash verification. Run `python check.py` offline or add the receipt directory for hash checks and Table 1 extraction with Beautiful Soup. Reopen on full texts, individual scoring and event data. No standalone manuscript or clinical recommendation follows.
