---
id: DOC-EMC-KIT31-20261218
title: Which patient received which kinase inhibitor?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile Research Square cases with published treatment histories and the evidence for KIT variants.
scope: Two complete AI reviews and one partial AI review. Human verification pending.
audience: [external reviewers, maintainers]
---

# Which patient received which kinase inhibitor?

[Wang v1, p. 5](https://assets-eu.researchsquare.com/files/rs-824533/v1/covered.pdf#page=5) says a previous patient never received sunitinib and benefited from it. [Urbini, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC6073125/) says the patient **never received imatinib** and describes a prolonged response to **sunitinib**. [Table S1, sample 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6073125.1/ijms-19-01855-s001.pdf) records a woman aged 48 at primary diagnosis. [Liu v1, p. 4](https://assets-eu.researchsquare.com/files/rs-2332528/v1/covered.pdf#page=4) calls this patient a man. The male aged 48 in row 7 lacks the reported deletion. Keep a single deletion case with no verified response duration.

[Wang’s journal discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC9052449/) adds “previously” to the sunitinib statement. A treatment-naive reading is possible. The original does not detail lines of treatment. Wang v1 also gives 177 cases for the [117-case series](https://pubmed.ncbi.nlm.nih.gov/10366145/) duplicated in references 3 and 12. The larger number disappears in the article. The conflicting necrosis descriptions and omission of the prior positive KIT stain persist.

| Reported variant | Clinical observation |
|---|---|
| Urbini exon 11 deletion | Qualitative sunitinib response. No independent linkage to the ten-person series. |
| [Jennings exon 11 c.1669T>G](https://pmc.ncbi.nlm.nih.gov/articles/PMC8395296/) | Three years of stable disease on imatinib. This case was public twelve days before Wang v1. |
| Wang exon 13 A to G | Surgery alone. Nearly two months without reported recurrence or metastasis in v1 and about ten in the article. Same age, site, imaging, stains, junction and byline. |
| Liu exon 11 c.1727T>C | No further treatment after surgery. Alive without reported recurrence or metastasis at about ten months. Extraovarian lesions at operation complicate staging. |

Liu Figure 4B supports a mixed peak and the coding sequence supports L576P. No EMC activation assay or drug test is shown. [GIST histology](https://pubmed.ncbi.nlm.nih.gov/19723893/) tempers [favorable clinical reports](https://pubmed.ncbi.nlm.nih.gov/26942271/). [Melanoma activity](https://pubmed.ncbi.nlm.nih.gov/35999272/) cannot establish efficacy here. Grading is incomplete and the selected cases lack a comparison group. The [later E554K series](https://pubmed.ncbi.nlm.nih.gov/36948401/) gives two of 48 tested and does not supply that comparison in the abstract. Withhold predictive claims. [NCCN, Radiation Therapy](https://pmc.ncbi.nlm.nih.gov/articles/PMC10186762/) cautions against routine adjuvant radiation in intra-abdominal soft tissue sarcoma.

## Which reports overlap?

[Ji v1](https://assets-eu.researchsquare.com/files/rs-2660921/v1/covered.pdf) gives six, eighteen and twelve months without recurrence or metastasis on pp. 2, 4 and 6. These observations can coexist. The [journal report](https://pmc.ncbi.nlm.nih.gov/articles/PMC10756670/) identifies anlotinib after surgery and adds local imaging through eighteen months. Keep one patient. The contradictory ages, historical table problems and unsupported numerical reduction in postoperative complications predate publication. Do not attribute postoperative disease control to the drug.

[Ou](https://pubmed.ncbi.nlm.nih.gov/38271245/) reports ovarian and abdominal wall findings at Liu’s hospital. Check the clinical dates, operative findings and imaging before counting another patient. Access returned 402. The [2015 conference entry](https://avesis.medipol.edu.tr/publication/details/a9b47554-56f7-4312-92de-f1b03906865e/oai) shares authors with a [later pelvic recurrence](https://pubmed.ncbi.nlm.nih.gov/39924782/). Its clinical details remain unavailable. Neither record settles primary ovarian origin.

## Evidence and limits

The [checks](checks.csv) reuse verified comparisons for unchanged passages from [Wang](../../2026-12-17-emc-transfer/wang/checks.csv), [KIT](../../2026-12-16-emc-landmarks/kit/checks.csv), [Ji](../../2026-12-17-emc-outcomes/jicourse/references.csv) and [calcification](../../2026-12-16-emc-safety/bleed/checks.csv). Preprint reference numbers can differ. The [coverage](coverage.csv) records remaining uncertainty, including older table sources and assay denominators. Complete AI assessment does not mean every citation was accessible. Liu remains partial pending ovarian overlap, partner sources and full guideline review. The ESMO DOI redirect returned a 403 tunnel failure without a saved body. No explicit correction was identified in the Research Square pages or Crossref records. OpenAlex does not mark retraction but merges Wang and Ji with their respective articles. These checks cannot exclude other notices.

Run `python check.py` for offline checks. Supply the raw directory as an argument for [receipt](sources.json) verification and source tests with pdftotext. These findings support corrections to the case histories. They cannot establish an EMC treatment effect.
