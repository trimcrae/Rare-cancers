---
id: DOC-EMC-OBSERVED-20261218
title: What changed after surgery in two EMC reports?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check the pulmonary case and the evidence for treatment hypotheses after relapse.
scope: Two Tier 1 cases and their cited comparisons.
audience: [maintainers, external reviewers]
---

# What changed after surgery in two EMC reports?

**One patient had no reported abnormality at 32 months. The other progressed despite chemotherapy.** These distinct cases provide no treatment comparison. Both qualify for Tier 1 under [amendment 3](../../2026-12-16-emc-systematic/protocol.md). This AI extension completes the available article and attachment review alongside the earlier checks. Human adjudication remains pending.

## Keep the lung diagnosis as reported

[Zhou et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3487864/) describe a peripheral mass without respiratory complaints in a woman with severe anemia. Transfusion preceded resection. The reported absence of anemia at discharge cannot isolate a surgical effect. Prior films were unavailable and no molecular confirmation is reported. Continuity, pulmonary origin and distinction from primary pulmonary myxoid sarcoma remain uncertain. Preserve the [case and citation checks](../../2026-12-16-emc-landmarks/anemia/README.md), [later differential](../../2026-12-17-emc-registry/lungmass/README.md) and [slide search](../../2026-12-17-emc-intervals/growth/README.md).

The seven plates are available. The external slide remains unverified after a failed HTTPS lookup and an empty Arquivo.pt URL history. Keep that object open and retain partial status if it is required for full credit. A matched slide could refine morphology. Reclassification would need stronger evidence such as a linked molecular report.

## Separate progression from treatment prediction

[The ankle and foot case](https://pmc.ncbi.nlm.nih.gov/articles/PMC9330136/) supports EMC by pathology and NR4A3 break-apart testing. Disease spread and function worsened. The measured variants cannot establish a molecular transition from the unsequenced primary. Preserve the [earlier variant and caption corrections](../../2026-12-17-emc-denominators/chondroid/README.md). A single course without targeted therapy cannot show drug sensitivity or resistance. The authors withhold underlying data for privacy. Reopen assay attribution on a public correction or aggregate specimen-level clarification.

**The cited lung comparison changes disease label and shifts endpoint.** [Sun et al., Table 2 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC3372920/) studied non-small cell carcinoma. The source describes a nonsignificant amplification frequency difference and a significant association with earlier brain metastasis. It did not track gradual amplification within each primary. Under an exact paired binary test the marginal totals permit both significant and nonsignificant results and cannot reproduce the printed P of 0.53. The authors may have used another comparison. Verify the cross-tabulation and test before substituting a value. Keep this citation issue outside direct EMC conflicts.

[Checks](checks.csv) separate biological rationale from clinical evidence, including null results. [Coverage](coverage.csv) identifies open passages and source limits. The MED citation snapshot found no new follow-up beyond earlier leads. External comparator abstracts are labeled. [Sources](sources.json) include reused receipts with original retrieval dates. Run `python check.py` for structure and arithmetic or supply the separate receipt directory as an argument for offline verification.
