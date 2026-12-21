---
id: DOC-EMC-ARTICLE-RECOVERY-20261221
title: What did the recovered case report resolve?
kind: memo
status: live
date: 2026-12-21
last_verified: 2026-12-21
purpose: Document article-specific retrieval, evidence added by a publisher PDF and the conditions for reopening the remaining gaps.
scope: Packet 78. Existing priority reports only. AI review under amendment 8.
audience: [maintainers, external reviewers]
---

# What did the recovered case report resolve?

The [final report](https://journalaorj.com/index.php/AORJ/article/download/159/382) gives **no assessable surgical margin**. The [initial submission](https://pr.sdiarticle5.com/review-history/169974) claimed negative margins. The revision and final article explicitly withdraw that inference. One patient, three versions. There is no postpublication correction here.

## What the chemotherapy result means

Ravisankar and colleagues report one retroperitoneal mass in a man aged 63. A core biopsy favored synovial sarcoma. Six cycles of ifosfamide and adriamycin preceded surgery. The resection was interpreted as extraskeletal myxoid chondrosarcoma (EMC) by morphology and immunohistochemistry. No molecular testing was performed. The change in staining could reflect sampling, intervening therapy or both.

| Question | Public evidence | Reading for an evidence table |
| --- | --- | --- |
| Did imaging show a response? | Pages 502–503 report 16 × 13 × 12 cm then 14 × 12 × 10 cm. Both Figure 2 views are captioned before treatment. The drafts also mention less vascular encasement. | Keep reported shrinkage. The longest diameter decreased 12.5%. For one comparable target, even favorable whole-centimetre rounding allows only 18.18%. The authors give no formal response criteria. Neither a RECIST partial response nor stable disease can be assigned. |
| Can the specimen settle the measurement? | Both drafts give about 30 × 20 cm. The final report gives about 20 × 18 cm in Figure 1 and the operative account. The gross photographs differ in presentation. | The same specimen has different reported dimensions. These cannot be substituted for serial imaging. Neither photograph establishes both dimensions independently. |
| Does treatment establish durable control? | Postoperative radiation was 50.4 Gy. Both drafts give six recurrence-free months after treatment, the final article twelve. Visits are undated. | Keep twelve months as reported. Updated follow-up could explain the difference. The data cannot isolate the effect of chemotherapy, surgery or radiation. |

The discussion quotes a [171-patient study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/). Table 4 compares just six exposed with 128 unexposed among 134 localized surgical patients. The stated lack of significance is defensible. The wide interval cannot exclude benefit or harm. The [Brodsky abstract](https://pubmed.ncbi.nlm.nih.gov/36825763/) supports the quoted stage-specific survival estimates. These external results do not supply missing observations for the case.

**Decision.** Partial, blocked, audited to available evidence. The primary reader and blind challenger checked the article and public versions. The challenger requested additional checks on the clinical citations before agreeing to closure. No new Major finding. Reopen on a public clarification of the measurements or dates, evaluable serial scans, molecular or margin results, linked follow-up or a material new use.

[Ten checks](evidence.csv) · [Coverage](coverage.csv) · [Challenge](challenge.csv) · [Impact judgment](judgments.csv) · [Tracker](../../emc-review-progress/README.md)

## Where further retrieval could change a conclusion

We checked the ordinary queue and cross-referenced its 22 gaps with the 253 access closures. Individual retrieval covered [15 Tier 1 records](routes.csv). The [request log](sources.json) covers 68 separate requests by the file collector, including metadata, unsuccessful attempts and linked versions. Link discovery and checks of earlier receipts are separate. Earlier failed routes were screened against saved URLs. A journal page that had previously been inaccessible exposed a working PDF link. We checked its DOI, dates, eight pages, figures, review history and discussion tab.

Three University of Milan records name the publisher PDF, mark it restricted and offer **Richiedi una copia**. These are concrete routes for a request. They receive no access or audit credit.

1. [Stacchiotti, pazopanib](https://air.unimi.it/handle/2434/807022). Compare Figure 1C and the risk set with the appendix. Obtain the [e559 correction](https://pubmed.ncbi.nlm.nih.gov/31579002/) separately before saying what changed. The alternate publisher views failed.
2. [Callegaro, perioperative treatment](https://air.unimi.it/handle/2434/643225). Check whether EMC was separately analyzed for local recurrence and whether radiotherapy benefit differed by histology. The [ESMO attribution](../2026-12-18-emc-linked/evidence.csv) at link38-98-02 remains unresolved. Omission from an abstract is insufficient to challenge a guideline.
3. [Stacchiotti, sunitinib](https://air.unimi.it/handle/2434/484366). The restricted deposit was known. The detailed record confirms a copy-request option. Check the response denominators and overlap with the later restart series before combining evidence.

None of these inquiries was submitted. Other routes included the Teikyo file field, two journal issue languages in Tunisia, institutional catalogues for affiliated authors, and two Springer PDF links that returned HTML. Failures and empty searches cannot establish that a free copy is impossible. The remaining 274 gaps include 253 prior access closures and 21 waiting reports. Ten records without a confirmed text contribute to existing Major findings. Partial evidence can establish a narrow inconsistency without supporting a complete audit. No error rate follows from this selection.

## Reproduction

[Run summary](run.csv) records the net change, one newly credited text and one available-only decision. The prior five ledger changes averaged 0.4 net full audits. That mix differs from the historical 27.2 all-tier baseline. No usage or cost comparison is available. The paired reading already existed. No new screens, automatic classifications or reclassification credits. All five routed tasks and the version and citation checks are documented. Review was AI-only.

Run `python -B verify.py` in this folder. To replay the hashes and version checks, pass the external directory of objects named by SHA-256 as the first argument. Objects are private working copies of public sources kept outside Git. For an evolving tracker compare the dated snapshot, not later counts.
