---
id: DOC-EMC-CATALOGUE26-20261218
title: What did the China off-label catalogue report for EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Separate guideline attribution from drug registration and treatment evidence.
scope: Two EMC entries and related counts in PMID 41164765.
audience: [maintainers, external reviewers]
---

# What did the China off-label catalogue report for EMC?

[The review](https://doi.org/10.3389/fphar.2025.1668620) attributes two extraskeletal myxoid chondrosarcoma (EMC) options to NCCN Soft Tissue Sarcoma version 3.2024. Table 2 and supplemental worksheet rows 186 and 236 agree. **Pazopanib is listed as preferred and sunitinib as another recommended intervention.** Both carry category 2A, defined in S3 as uniform consensus on lower-level evidence. Neither entry gives a specific dose or combination. The table defaults to palliation. The workbook codes the line as “Unlimited”. This coding cannot establish benefit at every line.

AI assessment under the [amended protocol](../../2026-12-16-emc-systematic/protocol.md). Recommend Tier 1 secondary. Full index inspection completed, including both figures and all four supplements. Keep external verification open and human adjudication pending. No new patients, molecular observations, treatment comparisons or direct EMC reporting conflict identified. Do not infer clinical use from counts of recommendations.

## What would change the interpretation?

- **Guideline context.** B68 cites the [NCCN site](https://www.nccn.org/) with access dated 31 October 2024. The site and guideline PDF returned 403 here. The historical page and footnotes are needed to verify exact preference, setting and treatment sequence. Adjacent STS rows do not transfer a gemcitabine partner or general first-line criteria to the EMC entries. Row 175 cites a different bone guideline and never specifies EMC.
- **Registration.** The catalogue uses the Chinese label as its reference. Its cited 31 December 2021 pazopanib and 29 July 2022 sunitinib inserts omit STS according to the extracted rows. The [NMPA landing page](https://english.nmpa.gov.cn/database.html) did not supply those inserts and Yaozh returned 403. Manufacturer landing page attempts also failed. Verify historical versions and intervening label changes before relying on either designation. No claim about present authorization.
- **Other jurisdictions.** The linked [US pazopanib insert](https://www.accessdata.fda.gov/drugsatfda_docs/label/2024/022465s036lbl.pdf) §1.2 requires prior chemotherapy in adults with advanced STS and specifies efficacy limitations. The [US sunitinib insert](https://www.accessdata.fda.gov/drugsatfda_docs/label/2021/021938s039lbledt.pdf) §1 has no general STS indication. The retrieved [EMA pazopanib information](https://www.ema.europa.eu/en/documents/product-information/votrient-epar-product-information_en.pdf) §§4.1 and 5.1 restricts histologies and lists chondrosarcoma among trial exclusions without separately naming EMC. That wording leaves the soft tissue subtype uncertain. This copy cannot authenticate the October 2022 version in S1.
- **Clinical evidence.** The [pazopanib phase 2 abstract](https://pubmed.ncbi.nlm.nih.gov/31331701/) concerns advanced progressive disease and discusses use after anthracycline failure. The [sunitinib series](https://pubmed.ncbi.nlm.nih.gov/24703573/) describes named use in progressive metastatic disease. These contextual abstract checks cannot establish comparative superiority or authenticate the guideline. Keep separate primary audits and possible overlap with earlier cases.

## Reproducible differences

Counting S4 data rows as specified gives **157 cancer-type items**, two more than the abstract. All 157 differ across columns A–F. Including 31 line, 21 regimen and six dosage items reproduces 215. No basis to remove either EMC entry. The drug-specific counts of seven and six headings survive grouping. The article does not supply paired classifications for independent kappa calculation. Keep this aggregate difference and the label version issues in checks.csv outside direct EMC conflicts.

The Europe PMC title query found only this report. Its metadata and Crossref record showed no linked correction. This limited check cannot rule out unlinked updates. The PubMed web request did not provide a usable record. Run `python check.py` for structure and arithmetic or pass the saved response directory for hash and workbook replay. Receipts include unsuccessful access attempts.
