---
id: DOC-EMC-TRANS27-20261218
title: Which patients contributed to the IMMUNOSARC median?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Verify the EMC entries in two immunotherapy reviews against patient populations and endpoint versions.
scope: Tier 1 AI review of EMC content. Independent human review pending.
audience: [external reviewers, maintainers]
---

# Which patients contributed to the IMMUNOSARC median?

**Four people with EMC enrolled in the phase II soft tissue cohort of 52.** The [trial paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) reports central median progression-free survival of 5.6 months across 49 per protocol, including four EMC bars in Figure 3. Three enrolled participants never received nivolumab. Central RECIST response assessment covered 46. One partial response occurred in EMC. The EMC denominator for that assessment remains uncertain.

## Two readings of the same evidence

- [PMID 38983859, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11231074/) gives the correct enrollment vector. Its glossary leaves ESMCS undefined. The counts and ordering match the trial and the earlier review. The weeks/months heading resolves “ms” as months. No separate EMC outcome, immune marker result or recommendation appears. The 2022 label has no matching citation among 65 references. The matching trial report appeared in 2020. Leave the intended source open. Similar text cannot establish borrowing.
- [PMID 38279265, section 6 and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10816403/) defines ESMCS and includes the partial response. Keep the existing [response-07 through 09](../../2026-12-16-emc-tables/response/checks.csv) once as downstream evidence. The 21% pools phases (12/58), while the phase II rate is 6/46. The paper's Table 1 and [supplement p9](https://pmc-oa-opendata.s3.amazonaws.com/PMC7674086.1/jitc-2020-001561supp001.pdf#page=9) contradict universal metastatic status and prior systemic treatment. These are mixed-population issues. No additional direct EMC discrepancy emerged. The later review omits those claims.

## Cohort boundaries

[Registration](https://clinicaltrials.gov/study/NCT03277924) lists eligible histologies and 197 enrolled across the broader study. The recorded start (31 May 2017) preceded first public posting (11 September 2017). The STS paper gives an assessment window through 18 April 2019. These dates do not identify individual enrollments or rule out earlier registration elsewhere.

The [2020 Palmerini abstract](https://doi.org/10.1200/JCO.2020.38.15_suppl.11522) includes four dedifferentiated cases within fourteen bone chondrosarcomas. Both reviews reproduce its medians. The [longer follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC11694334/) appeared after both reviews. Neither version contributes EMC cases.

[Checks](checks.csv) · [Coverage](coverage.csv) · [Cached source receipts](sources.json). Run `python -B check.py` here and optionally supply the response directory to test hashes and anchors. The Frontiers reading uses PMC XML, including its glossary table. The IJMS reading adds PDF figures and table rendering. The bone meeting comparison uses Crossref abstract text. Reopen for altered versions, added material, a matching 2022 report or a histology key to RECIST evaluation.
