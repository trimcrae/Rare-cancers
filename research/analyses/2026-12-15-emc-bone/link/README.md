---
id: DOC-EMC-TAKEDA-SEQUENCE
title: One likely duplicate and three distinct meanings of a bone finding
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check cross-language overlap, order of organ detection and the attribution of lung response.
scope: Targeted public record checks around Takeda and Ehara and two additional US reports.
audience: [external reviewers, maintainers]
---

# The 2000 Japanese record is likely a second account of the same case

The [earlier handoff](../../2026-12-14-emc-japan/both/README.md) correctly kept a Japanese title separate from the later Ehara series. There is a much closer match. [CiNii record 1570572699395025280](https://cir.nii.ac.jp/crid/1570572699395025280) describes one case of extraskeletal myxoid chondrosarcoma (EMC) with multiple bone metastases in May 2000, volume 74, issue 5, p. 221. The five authors appear in exactly the same order as [Takeda et al. in March 2000](https://link.springer.com/article/10.1007/s007760050145), pp. 171–174.

| CiNii author | Publisher name |
|---|---|
| 武田 明 | Akira Takeda |
| 土屋 弘行 | Hiroyuki Tsuchiya |
| 毛利 良彦 | Yosihiko Mori |
| 野々村 昭孝 | Akitaka Nonomura |
| 富田 勝郎 | Katsuro Tomita |

Author order, diagnosis, timing and presentation make duplicate reporting plausible. The CiNii article page returned no usable text. The title and byline came from the CiNii search index. Count one clinical account pending the actual Japanese page. Do not treat the two titles as independent replication.

## What can be timed?

The [Takeda abstract](https://pubmed.ncbi.nlm.nih.gov/10982652/) describes chemotherapy, resection of the primary tumor, then detection of both lung and multiple bone metastases 20 months later. There was a right femur fracture, surgery for the femur and right humerus, further chemotherapy, lung surgery and vertebral radiation. This gives a sequence, with no lung diameters, intervening scan dates or linked response to that chemotherapy.

[Ehara et al.](https://link.springer.com/article/10.1007/s00256-007-0303-9) cite Takeda as reference 4 and have an author at Kanazawa. The [tables](../spinecases/README.md) give femur and humerus disease in case 3, but no multilevel vertebral disease there. In case 1 the adjacent femoral lesion was considered recurrence and the lungs were involved much earlier. No author matches across the two English papers. Different dates, clocks or selective reporting are possible. There is no explicit case link. Preserve both reports and avoid adding their cases as independent observations.

Two other readings illustrate how an automatic site search could mislead.

- [Shih et al., 2001, p. 84](https://tech.snmjournals.org/content/29/2/84.full.pdf) report uptake on a bone scan in **soft tissue** of the primary thigh tumor. The case text lists Adriamycin, actinomycin D, Cytoxan and vincristine. Lung, pleural and left scapular spread was reported at autopsy after death 28 months later. This supplies neither bone disease at the baseline scan nor 28 months of treatment benefit.
- [Lubana et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4492482/) report a new 4 mm lung nodule and suspicious spine findings at the same follow-up. A bone scan adds evidence of skeletal disease. The enlarging nodule behind the scapula was in soft tissue. The patient declined the proposed chemotherapy. This case cannot establish which site came first or a drug response. See the [earlier review](../../2026-12-14-emc-interferon/overlap/README.md).

## Scope and verification

Two overlapping PubMed searches on disease names, clinical series, metastasis and bone returned [454 distinct records](screen.csv). Of 130 with PMC identifiers, 108 supplied XML and 13 more supplied usable HTML. Broad term pairs flagged 48 abstracts and 69 bodies. Four reports flagged separately in floating tables or captions were already flagged by body. Flags include references to other diseases and general statements. Nine linked records lacked usable article sections. Only priority leads received detailed reading. This does not establish an exhaustive case count.

The [receipts](sources.json) include reused downloads, additional citation probes, DOI metadata and negative routes. Direct Springer tables were inaccessible on this pass but available in the [parallel check](../spinecases/README.md). Citation indexes and a [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) identify the Takeda account. A citing dual-fusion report remained inaccessible via publisher routes. Obtain the 2000 Japanese p. 221 or an accessible full report before upgrading the match. Run `python -B check.py` for the inventory, adding the cache directory for a source replay with lxml. Human review pending.
