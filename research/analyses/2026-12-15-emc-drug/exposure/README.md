---
id: DOC-EMC-PAZOPANIB-EXPOSURE
title: Can a pazopanib dose be linked to a measured lung response in EMC?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check drug exposure, diagnosis and outcome links in mixed studies and individual cases.
scope: Selected non-French pazopanib monitoring reports, supplements and two case histories.
audience: [external reviewers, maintainers]
---

# What can the dose records tell us?

**One more treated case needs a diagnosis check.** A separate Dutch study supplies real tumor measurements and model code. Neither source connects a blood level to a lung tumor measurement for someone with confirmed extraskeletal myxoid chondrosarcoma (EMC).

## The case hidden in the introduction

[Agarwal and Mangla, 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11002829/) describe a patient taking pazopanib and an elderberry supplement. The title and abstract give only a broad sarcoma diagnosis. The last paragraph of the Introduction specifically calls the tumor localized extra-skeletal myxoid chondrosarcoma.

The Case report gives the needle biopsy diagnosis as unclassified pleomorphic spindle-shaped sarcoma. The operation could have clarified the subtype. The authors report clear margins and 85% dead tumor tissue after pazopanib **and** radiation to the thigh, without specifying the final subtype or an NR4A3 test. The [publisher version](https://www.spandidos-publications.com/10.3892/mco.2024.2734) contains both descriptions. Keep the EMC label unresolved. The chest CT showed no metastases. The 85% describes tissue examined at surgery and cannot measure shrinkage or isolate the drug's effect.

Drug use is clear. The authors describe a dose increase, interruption and restart at a lower dose. Table I reports liver tests. The Discussion explains why the team did not measure pazopanib levels. The restart also followed supplement discontinuation, so the case cannot establish an interaction.

For comparison, [Paoluzzi, Case presentation and Figures 1–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC6280406/) reports an EWSR1–NR4A3 fusion. About five months after a reduction from 600 to 200 mg daily, the scan narrative describes enlarged pelvic and groin nodes. It gives no blood level or paired lung sizes around the reduction. The [prior image review](../../2026-12-14-emc-lung-growth/series/README.md) covers the chest scans. The authors' proposed flare remains a hypothesis.

## Could simulations supply the missing comparison?

[Tan et al., Table 1 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC12064635/) describe 39 people with soft tissue sarcoma and 93 with kidney cancer. Counting restarts after long interruptions separately takes 132 people to 135 records. The increase is in the kidney group. The sarcoma column gives 104 drug measurements and 81 tumor size observations. The latter are sums of target lesion diameters. [Supplementary Figure S9 and the final STS model](https://pmc-oa-opendata.s3.amazonaws.com/PMC12064635.1/40262_2025_1504_MOESM1_ESM.docx) show individual trajectories grouped by cancer type, without a key linking a curve to EMC, lung targets or a dose record. Underlying records are available by request according to the article.

The authors tested whether exposure predicted tumor change and found no significant effect in these data. In the final sarcoma model, the tumor starts at the measured baseline. Its rate of change equals current size multiplied by `KG − KD × exp(−λ × time)`. Growth, decay and resistance parameters have no input from dose or blood concentration. The code computes drug exposure separately. Holding the starting tumor and parameters fixed, changing dose alone leaves that equation unchanged.

[Figure 4c](https://pmc.ncbi.nlm.nih.gov/articles/PMC12064635/figure/Fig4/) shows overlapping simulated ranges with different median curves. That overlap cannot independently validate dose equivalence. This check covers the published equations only. We did not reproduce the simulations or determine the origin of the median differences. No dosing recommendation follows.

## Checks on other possible sources

| Report and location | What limits the inference |
|---|---|
| [Verheijen, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC5686255/) and [correction](https://link.springer.com/article/10.1007/s00280-020-04090-4) | Named diagnoses account for all 26 sarcomas without an EMC label. The correction changes an author name. [Two low-dose cases](https://pmc.ncbi.nlm.nih.gov/articles/PMC6276240/) have leiomyosarcoma and angiosarcoma. |
| [Meertens, Table 1 and Figure S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11271328/) | Of 122 sarcomas, 20 are grouped under Other. Listed examples account for 13. Seven remain unspecified in that category. They cannot be assigned to EMC. |
| [Rieborn](https://pmc.ncbi.nlm.nih.gov/articles/PMC12272318/), [Westerdijk](https://pmc.ncbi.nlm.nih.gov/articles/PMC10951019/) and [Van Riet](https://pmc.ncbi.nlm.nih.gov/articles/PMC13421152/), Table 1 in each | First two report 31 and 33 sarcomas. Van Riet has drug levels for 87 of 108 in the drug-only group. No EMC linkage found. Tan and Rieborn share Leiden, overlapping years and approval G21.200. Do not sum cohorts. |
| [Tanaka, Tables 1 and 3](https://www.jstage.jst.go.jp/article/bpb/43/5/43_b19-00560/_html/-char/en) and [Aoyama, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9902386/) | Tanaka has 40 sarcomas at entry but only 12 in Table 3. Aoyama has 19 sarcomas. Neither table identifies EMC. |

[Extracted quantities](measurements.csv) use each study’s own units. [Searches and file hashes](sources.json) retain 15 December PubMed and PMC queries. PubMed yielded 38 distinct records across q0–q1. PMC q2–q3 were discovery searches. PMC ignored “mg” in q3. The q5 author and topic check found no clarification. Crossref returned empty relation fields for the case and the model paper. This does not exclude updates. We checked the named reports and supplementary text where listed, with visual checks of Tan Figures S9 and 4. Run `python check.py` for arithmetic or add the local source directory for byte and text checks with lxml.

These are targeted checks. Other search hits remain incompletely screened. No new confirmed lung response enters the paper. Before promotion, independently screen remaining records and look for a public final pathology clarification or a released subtype key for the Dutch curves. The current evidence cannot resolve either link.
