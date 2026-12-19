---
id: DOC-EMC-PRIORITY-SERIES-20261219
title: How should readers interpret the reported radiotherapy and long-term outcomes in EMC?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Test five original abstracts and distinguish missing journal pages from unresolved public copies.
scope: Packet 50, seven Tier 1 evidence reviews plus related access checks. The 15 December 2026 cutoff is unchanged.
audience: [maintainers, external reviewers]
---

# How should readers interpret the radiotherapy and long-term outcomes?

**The nine-point difference in five-year cancer-specific survival is a weighted association.** The [Kemmerer abstract](https://pubmed.ncbi.nlm.nih.gov/27819877/) supports 94% with external beam radiotherapy and 85% without. The abstract does not establish that radiotherapy caused that difference. The selected comparison concerns localized trunk or extremity disease. It supplies no estimate of the effect of treating lung metastases.

[Claim comparisons](evidence.csv) · [Coverage](coverage.csv) · [Decisions by report](decisions.csv) · [Independent AI checks](challenge.csv) · [Current tracker](../../emc-review-progress/README.md)

## What changes when surgery is taken into account?

The registry query spans 1973–2012. The 172 patients identified had diagnoses in 2004–2012. The abstract reports treatment percentages for 156 assessable patients. It does not explain the other 16. Under nearest whole percent rounding, 94% surgery allows 146 or 147 patients and 32% radiotherapy allows 50. If everyone in this denominator received surgery, radiation or both, only two tables fit.

| Surgery | Both treatments | Surgery alone | Radiation alone | Neither |
|---:|---:|---:|---:|---:|
| 146 | 40 | 106 | 10 | 0 |
| 147 | 41 | 106 | 9 | 0 |

Neither reconstruction is an observed patient table. Under either one, every patient without surgery received radiation. If all 156 entered weighting, there was no untreated comparison for radiation among those without surgery. Positive weights cannot produce exact balance on surgery in that situation. Check whether the authors restricted the analysis, how weights were handled, and how much residual imbalance remained. The abstract does not specify those details or promise exact balance. The finding is **Not major** under [amendment 8](../2026-12-16-emc-systematic/protocol.md#scope-amendment-8--19-december-2026-1520-utc). The missing information does not demonstrate a biased estimate.

The three-year difference is 97% versus 85%. Median follow-up of 33 months leaves precision at both landmarks unresolved. The reported P values of .01 and .02 concern the two cancer-specific comparisons. Neither is identified as a separate five-year test. Overall survival P values are .06 and .08. The [later negative sign](../2026-12-16-emc-combination/evidence.csv) at masslung-35 is absent in this original. Retain the existing downstream record. All nine diagnosis years overlap the broader [Brown registry analysis](../2026-12-18-emc-versions/response/README.md). Actual shared cases remain unknown. The endpoints and populations differ.

## Other clinical comparisons

| Report | What the accessible evidence supports | Limit |
|---|---|---|
| [Saleh et al.](https://pubmed.ncbi.nlm.nih.gov/1451062/) | Nine of ten developed lung metastases. Four with metastases plus the one without known spread had a local recurrence. Seven died of tumour. | Three deaths occurred before ten years. Minimum potential follow-up or follow-up until death can explain the wording. Neither 9/10 nor 7/10 is a ten-year risk estimate. The times of pulmonary spread are unavailable. |
| [Lucas et al.](https://pubmed.ncbi.nlm.nih.gov/10469211/) | Three of four with high-grade disease developed metastases and died of disease. One was lost to follow-up. One low-grade primary became high grade at recurrence after 3.5 years. | Count that patient once. These observations do not establish high grade at initial presentation in all four, survival time from metastasis or an independent grade effect. |
| [Tsuneyoshi et al.](https://pubmed.ncbi.nlm.nih.gov/7270148/) | Fourteen EMC cases among 603 sarcomas. Ten in lower extremities including buttocks. Four examined by electron microscopy. | The microscopy subset supplies no follow-up denominator. Historical descriptions do not establish molecular equivalence or population incidence. |
| [Smith et al.](https://pubmed.ncbi.nlm.nih.gov/1253108/) | Forty-one refers to previously reported cases. The abstract describes a tumour and recommends distinguishing EMC from bone chondrosarcoma. | Keep eligibility pending. No basis for 42 unique patients, a comparative effect or a new survival denominator. |

Check accrual dates, patient histories, institutions and histology before combining series. The article bodies, images, patient tables, attachment inventories and references remain unverified. No quantitative corrections to these reports are proposed.

## What we could verify about access

The [new requests](sources.json) include a previously deferred rank 99 search and a Springer issue listing at rank 50. Neither supplied a new copy. Four BASE results with HTTP 200 contained verification screens. The writer missed the first title and sent three further requests before inspection. No verification was attempted. We stopped the host, excluded all four as search evidence and added a tested stop for HTML challenges to the shared cache. Do not repeat these queries. Transport errors, generic search forms and denied requests supplied no absence evidence. The proposed SAGE issue for rank 92 used the wrong volume and was discarded before a request.

We inspected [MED versions](versions.csv), the [original index receipts](indexes.json), [Semantic Scholar records](semantic.json), [earlier issue searches](../2026-12-19-emc-text-access/sources.json), and publicly indexed institutional and archive results. The remaining 13 records from the 1992 archive query contained no target issue. The 1976 and 1992 volume indexes do not supply the papers. Three 1999 archive matches were unrelated technical reports. The UOEH interface returned empty search forms, but the underlying public records service returned zero hits for both exact DOIs. These two new institutional checks address the remaining search questions for the [prior Okamoto and Hisaoka readings](../2026-12-19-emc-priority-access/README.md). We reused those readings without duplicating claims.

Two AI assessments supported dated access closure for ranks 7, 10, 12, 34, 37 and 70 after checking available evidence. No known free copy remained for these six on 19 December. These decisions remove them from unfinished work and leave them Partial. New versions, attributable extracts, corrections or material uses can reopen them. **Rank 48 stays open.** We reversed an initial recommendation to close it. OpenAIRE reported OPEN and Semantic Scholar reported BRONZE. The [two Wiley PDF routes](held.json) returned 403. The subscription link in MED cannot settle this disagreement. We rechecked the affected indexes and all seven access decisions. Never infer exhaustion from the lack of a file.

## Reproduction and handoff

AI readers used the preserved paired screens and complete available abstracts. No new screening, inventory expansion, eligibility decision from search hits, human validation or new full audit. Ten [binary decisions](impact.csv) retained the conditional comparisons without counting a Major finding. The 27 routed tasks comprised 21 claim checks including two sampled compatible results and six proposed access closures. The first challenger saw the previous grade for ser50-12-01 after reading the abstract. A fresh blinded reader repeated that item and supplied the recorded judgment. The additional access challenge at rank 48 was retained separately. See the [run log](run.csv).

Run `python -B research/analyses/2026-12-19-emc-priority-series/replay.py` from the repository root. Add the path to the local emc-source-pool to verify the original digests and responses. These tests reproduce accounting and conditional arithmetic. They cannot validate causal inference.

Next check the remaining high-citation Tier 1 therapy reports at ranks 23, 27 and 31 against existing versions and source checks. Resolve any remaining repository leads before an access decision. Revisit rank 48 only on new version or access evidence. Defer broad searches and reranking.
