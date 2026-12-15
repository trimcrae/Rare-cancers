---
id: DOC-EMC-EWSR1-CASE-NUMBERS
title: The same case number points to different fusion partners
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Prevent a false molecular attribution to an EMC treatment history.
scope: One three-case report, its published appendix and supplementary workbook.
audience: [external reviewers, maintainers]
---

# The same case number points to different fusion partners

**Do not merge the clinical and sequencing tables on case number alone.** In [Salguero-Aranda et al.](https://www.mdpi.com/1422-0067/25/3/1735), that would attach BEND2 to the patient described with EMC who received sunitinib and nivolumab. The authors repeatedly associate that clinical history with NR4A2.

| Printed case | Results section and figure | EWSR1 partner in those sources | EWSR1 partner in Table A1 |
|---|---|---|---|
| 1 | §2.1, Figure 1 | NR4A2 | BEND2 |
| 2 | §2.2, Figure 2 | RORB | RORB |
| 3 | §2.3, Figure 3 | BEND2 | NR4A2 |

The [published PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10855420.1/PMC10855420.1.pdf) gives a second way to check the mismatch. Section 2.3.2 on p. 9 explicitly cites Table A1 and reports 1,977 reads supporting the BEND2 fusion for Case 3. Only row **#1** on p. 13 has that count. The [supplementary workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10855420.1/ijms-25-01735-s001.zip) lists the study's BEND2 tumor as an undifferentiated mesenchymal neoplasm in Table S1, a separate literature list with its own numbering. The pattern is consistent with a reversal of labels 1 and 3. The public records cannot establish which labels were intended or verify sample identity.

**Clinical effect on the review.** Table 1 and §2.1.1 on p. 3 describe treatment stopping after one year for severe neurotoxicity and 16 months of clinical and radiological stability. Section 2.1.2 on p. 5 describes an initially negative NR4A3 test and ends with the authors' diagnosis of EMC with EWSR1::NR4A2. Preserve this as an author-diagnosed unusual case outside the NR4A3-confirmed group. The subsequent metastasis was in the chest wall. There is no measured lung response here. The [previous interpretation](../../2026-12-14-emc-lung-growth/membership/README.md) stands.

**Verification.** AI visual inspection of rendered PDF pages 3, 5, 7, 9 and 13 agreed with the [PMC text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10855420/) and publisher HTML. The [version history](https://www.mdpi.com/1422-0067/25/3/1735/notes) shows HTML updates through 28 August 2026. The mismatch persists. No linked correction surfaced in [PubMed](https://pubmed.ncbi.nlm.nih.gov/38339014/) or the Crossref updates query. The [receipts](sources.json) include two blocked publisher PDF requests and an unrecognized PubMed phrase. The revised title search returned the original article alone.

Run `python check.py` on the [extract](partners.csv) or `python check.py /path/to/cache` with Poppler and the successful receipts saved under their listed keys. Human review is pending. Before proposing a correction, have a reader compare pp. 9 and 13 and verify whether the journal has clarified the numbering.
