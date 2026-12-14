---
id: DOC-EMC-IBRAHIM-SURGERY
title: What the 2014 pediatric case actually says about the lung
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Recover the primary account and isolate the one interval that could inform response of an existing lung lesion.
scope: The archived journal report, all 12 rows of its case table and selected primary checks.
audience: [external reviewers, maintainers]
---

# One chemotherapy course before lung surgery

**The resected lung tissue was consistent with metastatic disease. The authors give no evidence of how much the mass changed during chemotherapy.** The [original journal PDF, pp. 423–426](https://web.archive.org/web/20170810035222id_/http://www.josonline.org/pdf/v22i3p423.pdf) resolves the pathology question left by the [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/25550031/) and [earlier screen](../../2026-12-14-emc-japan/platinum/README.md). The original diagnosis of extraskeletal myxoid chondrosarcoma (EMC) is histologic. The Discussion mentions a characteristic fusion in general. No result for this child was identified.

## Timeline from the report

| Observation | Location | Interpretation |
|---|---|---|
| Thigh tumor in a 9-year-old. Above-knee amputation with clear margin. No detected metastasis. | pp. 423–424 | Method of initial lung staging unclear. The dimensions on p. 423 describe swelling at the primary site. |
| Five months later, chest radiography and CT show a small subpleural mass at the posterior base of the right lower lobe. | pp. 424–425, across the page break | First reported lung detection. Neither a diameter nor the onset date is known. |
| One course of ifosfamide, carboplatin and etoposide before the operation. | p. 425, left column | The only interval that might isolate treatment of this mass. No serial measurements or report of shrinkage, growth or stability across that course. |
| Right middle lobectomy and removal of the small mass. The authors describe the lung pathology as consistent with metastasis. | p. 425, left column | Both procedures are named. The prose shifts from a single mass to plural nodules. There is no reliable count or positive specimen by lobe. |
| Eight further courses of chemotherapy and radiological remission at two-year follow-up. | pp. 423 and 425 | Remission followed combined treatment. The starting date for the two years is unclear. It is unsafe to calculate two years of remission or a duration from lung surgery. |

Figures 1–3 show the primary site, resection and microscopy. There are no paired lung scans. The [companion search](../ibra/README.md) found no patient-specific update resolving the anatomy or providing an interim scan. The two lobes could reflect different surgical steps. We would need a surgical or radiology account before proposing a correction.

## How a case table changes the story

The [row audit](cases.csv) preserves all 11 earlier entries and the authors' own patient. The test counts literal wording in the p. 425 table. It is an audit of the table, **never a denominator for treatment efficacy or pediatric prognosis**. References and follow-up details are incompletely verified.

- Three rows explicitly name lung metastasis. Enzinger and Shiraki describe multiple sites at death in this summary, with regional nitrogen mustard perfusion in the treatment column. The Klijanienko row says chemotherapy was **refused**. Only the present case both names the lung and records receipt using the word “chemotherapy.” The treatment cell omits the lung operation that appears a few lines below. Exclusion of that operation from the cell does not prove an error in care or intent to mislead.
- Two rows mention remission. [Han et al., Case presentation, treatment and Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3029822/) describe disappearance on MRI of a sacrococcygeal mass after four courses. An earlier excision for a presumed cyst preceded identification of the 9.5 × 5.0 cm mass. The abstract says more than six months of remission, while the case text says six. Both concern the primary region. Neither can support a lung response. The other remission is Ibrahim's.
- Hachitanda's two children have matching ages and sites in the [original abstract](https://pubmed.ncbi.nlm.nih.gov/2835146/). The [Yi abstract](https://pubmed.ncbi.nlm.nih.gov/15157219/) reports 21 months, compatible with the table's rounded 1.8 years. The [Boyd entry](../child/README.md) disagrees on sex with its own cited title. The [Romañach reports](../late/README.md) may describe one patient. The CSV links the possible later full report, not a second observation.
- For [Kauffman](https://pubmed.ncbi.nlm.nih.gov/14031358/), [Enzinger](https://pubmed.ncbi.nlm.nih.gov/4261659/), [Jessurun](https://pubmed.ncbi.nlm.nih.gov/7056787/) and [Klijanienko](https://pubmed.ncbi.nlm.nih.gov/2323742/), the bibliographic records do not verify these clinical details. No usable PubMed abstracts or primary texts were obtained for those four studies. The Jessurun title uses “congenital” and “embryonal.” Neither term establishes a modern molecular diagnosis or an age at presentation. Keep the age as transcribed until verified.

**One further time-origin caution.** The Discussion on p. 426 mentions prolonged survival after metastasis followed by 5-, 10- and 15-year estimates of 90%, 70% and 60%. [Reference 14, Meis-Kindblom et al.](https://pubmed.ncbi.nlm.nih.gov/10366145/) reports those estimates in a study of 117 patients, with follow-up in 99, metastasis data in 76 and 35 known to have developed metastases. Its abstract gives no explicit origin or denominator for those survival estimates. Do not cite them as survival from first lung metastasis or as pediatric outcomes. The full survival methods remain to be checked.

## Verify

The [2017 capture index](https://web.archive.org/cdx/search/cdx?url=www.josonline.org/pdf/v22i3p423.pdf&output=json) identifies the old journal URL, capture time and file digest. The downloaded PDF matches that digest. The [Crossref record](https://api.crossref.org/works/10.1177/230949901402200331) confirms the issue and page range. See [receipts](sources.json) for source versions and access failures. The archived PDF is external. Page 425 was also inspected visually by AI. Verification by a human reader is pending.

Run `python -B check.py` to audit the table transcription offline. Add `--pdf FILE` to check a downloaded copy with PyMuPDF, or `--fetch` for the archive digest, file contents, Crossref, PubMed and Han checks with PyMuPDF and lxml. The archive may be intermittently unavailable. `--cache DIR` checks stored responses under the receipt keys. The code checks sequence, matching, and inclusion and refusal words. The judgment that no lung measurement was reported requires reading the paper.
