---
id: DOC-EMC-TRIAL-DIAGNOSIS-ATTRIBUTION
title: Does a myxoid chondrosarcoma label establish EMC?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Separate a clinical diagnosis from a possible synonym or laboratory label.
scope: Three candidate clinical reports and their public supporting evidence.
audience: [maintainers, external reviewers]
---

# Three unresolved clinical labels

**Keep all three reports separate from explicitly diagnosed EMC.** Each describes “myxoid chondrosarcoma” in a clinical table. A [comparative pathology study](https://pubmed.ncbi.nlm.nih.gov/9781944/) found the tested fusion in 7/9 extraskeletal cases and 0/6 skeletal cases. Conversely, [a five-case study](https://pubmed.ncbi.nlm.nih.gov/23588370/) describes EMC-like tumors in bone supported by molecular findings. A broad diagnostic name and an anatomical group are both imperfect clues. Neither establishes the disease identity of these trial participants.

## Which observations survive?

- [Olmos et al., figitumumab](https://pmc.ncbi.nlm.nih.gov/articles/PMC2941877/). Table 1 lists one myxoid chondrosarcoma among 29. [Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d9c6/2941877/3cc143cfed6a/nihms-215906-f0002.jpg) has one chondrosarcoma bar showing a small decrease and five treatment cycles. Both objective responses were in Ewing sarcoma. The [2020 EMC review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) cites a different drug, R1507 (reference 63), for activity in EMC. Olmos (64) is one of several citations for the subsequent discussion of the drug class. That citation does not resolve the diagnosis.
- [Schulte et al., pazopanib plus oral topotecan](https://pmc.ncbi.nlm.nih.gov/articles/PMC8368095/). The strongest clue favoring EMC is placement in the soft-tissue cohort. Table 1 lists nine diagnoses among 29 “Other” participants. If each diagnosis is represented and mutually exclusive, one to 21 could carry this label. The [trial record](https://clinicaltrials.gov/api/v2/studies/NCT02357810) excludes “chondrosarcoma” and permits a copy of the pathology report instead of local review. A distinct soft-tissue interpretation is plausible. No case-level pathology or linked response was found. Cohort response totals also differ. The paper reports 7.5% and discusses one complete plus eight partial responses, while the posted results record seven responses in 104. Nine of 105 evaluable would be 8.6%. Different analyses or cutoffs may contribute. None resolves this subgroup.
- [Nelson et al., pembrolizumab combination](https://pmc.ncbi.nlm.nih.gov/articles/PMC12434394/). The clinical table contains one myxoid chondrosarcoma. The explicit extraskeletal term describes a laboratory reference. [Figure 1A–B](https://pmc-oa-opendata.s3.amazonaws.com/PMC12434394.1/ccr-24-3952_f1.jpg) links the single chondrosarcoma label to stable disease followed by progression. The [supplement](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12434394/supplementaryFiles) did not provide a qualifying diagnosis in the clinical tables or extracted PDF text.

[Status table](studies.csv) records counts of unqualified labels. A “no” in the diagnosis columns means documentation was absent in the materials reviewed. A linked pathology amendment, explicit clinical diagnosis or compatible molecular report could change the classification. [Search receipts](sources.json) include registry, publication and citation checks, two pathology abstracts, the cached review and failed lookups. Several secondary articles and a separate topotecan supplement were unavailable. Search hits alone were not treated as clinical evidence.

Run `python3 check.py` for record linkage and conditional bounds. Optional `--cache PATH` verifies the three clinical HTML files named by source IDs. Clinical and visual attribution still require manual review.
