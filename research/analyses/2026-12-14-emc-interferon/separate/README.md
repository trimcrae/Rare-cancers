---
id: DOC-EMC-PAZ-SEPARATE
title: What a search for myxoid and chondrosarcoma as separate words added
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test whether broader retrieval uncovers hidden lung outcomes on pazopanib.
scope: Additional PMC hits after subtracting the two disease alias searches.
audience: [external reviewers, maintainers]
---

# Plurals, an abbreviation and two table labels

**Eight further reports named or described EMC under a relevant label.** No newly linked pulmonary measurement during pazopanib treatment emerged in this targeted screen. Plurals and wording in tables matter even when the search contains multiple synonyms.

- [One review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10046205/) uses the plural. [Another](https://pmc.ncbi.nlm.nih.gov/articles/PMC10772240/) uses “extraskeletal myxoid CS.” Both cite [the same IMMUNOSARC trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/), references 31 and 55 respectively. The partial response pertains to nivolumab and sunitinib. It supplies no separate lung response here.
- [Pulmonary metastasectomy review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8107546/) discusses the histology in general. The [diagnostic comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC6792219/) and [two](https://pmc.ncbi.nlm.nih.gov/articles/PMC5098123/) [background reports](https://pmc.ncbi.nlm.nih.gov/articles/PMC7059546/) use plurals in molecular or pathological discussions. None of these mentions assigns a pazopanib outcome.
- [ARST0332](https://pmc.ncbi.nlm.nih.gov/articles/PMC11534274/) has the “chordoid type” footnote [previously checked](../../2026-12-14-emc-pediatric/cog/README.md). [A treatment catalogue](https://pmc.ncbi.nlm.nih.gov/articles/PMC12558941/) places “Chondrosarcoma” before “Extraskeletal myxoid” in table cells. Guidance cannot establish receipt of a drug.

## A trial with public results and unknown EMC enrollment

[A 2020 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7409290/) calls the results of a romidepsin trial in “extra skeletal chondrosarcoma” pending. [NCT00112463](https://clinicaltrials.gov/study/NCT00112463?tab=results) actually included multiple eligible sarcomas. Results first posted May 12, 2017. A journal report might still have been pending. Of 40 enrolled, 35 were evaluated for objective response and two responded. The [registry record](https://clinicaltrials.gov/api/v2/studies/NCT00112463) specifies extraskeletal (myxoid) chondrosarcoma under eligibility. Its results section supplies no corresponding diagnostic breakdown. Keep the [previous classification](../../2026-12-13-emc-trials/registry/protocol.csv) as protocol evidence only for EMC. A PubMed search for the identifier gave no hit and a broader drug, disease and identifier search found 22 records without a matching trial account in the titles. The laboratory EMC model among these cannot establish clinical participation.

## Coverage and reproduction

The [plan](plan.txt) and [requests](sources.json) define the comparison. The separate-word PMC search returned 359 identifiers under the shared drug and lung filters. Removing the union of the two previous queries (213 and 21 identifiers) left 161. Captured PMC sources comprise 140 version-one XML articles, 14 HTML articles and seven abstracts. One of the seven also had [publisher text on dedifferentiated disease](https://pmc.ncbi.nlm.nih.gov/articles/PMC9235431/). Other full-text attempts encountered challenges, restrictions, timeouts and metadata pages. Priority gaps include [lung metastases in mixed bone and soft-tissue sarcoma](https://pmc.ncbi.nlm.nih.gov/articles/PMC8627774/) and [systemic therapy review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7050046/).

The [ledger](screen.csv) gives four overlapping flags in order. Chondrosarcoma within 45 characters of anatomical or myxoid terms yielded 33 hits, selected acronyms and aliases three, pazopanib or Votrient within 55 characters of myxoid or chondrosarcoma ten, and specific labels eight. Checks included article and reference text with targeted context review. Generic sarcoma, unspecified myxoid tumors and extraskeletal origin alone cannot identify EMC. This AI screen can miss other nomenclature, image-only details, supplements or individual cases in pooled groups. No independent human review has taken place. Add explicit plurals and abbreviated labels to future searches and check the missing full texts before claiming comprehensive retrieval.

Run `python -B check.py` offline. With lxml, add a directory of original responses named by receipt key to regenerate flags and verify hashes. The optional `--build` switch rewrites the ledger and source log and requires adjacent JSON `.meta` files.
