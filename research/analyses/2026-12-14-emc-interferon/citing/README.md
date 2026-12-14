---
id: DOC-EMC-RUBINGER-CITING
title: How a metastatic interferon case appears in a table of primary lung cancers
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Check how later reports identify the patient, label the response and describe follow-up.
scope: Direct citations of Rubinger 1995, five cases in Jiang 2016 and the sources needed to distinguish them.
audience: [external reviewers, maintainers]
---

# A patient with lung metastases in a table of primary lung cancers

**A later review table very likely includes the interferon case among tumors that began in the lung.** The [original 1995 abstract](https://pubmed.ncbi.nlm.nih.gov/7606973/) calls the disease metastatic. PubMed indexes it under unknown primary. A tumor discovered in the lungs can have spread from elsewhere. The location of the primary remains unresolved in the [recovered portions of the report](../chest/README.md).

## Test the linkage against all five rows

[Jiang et al., 2016, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5059262/#t1) calls all five tumors primary myxoid chondrosarcomas of the lung. The introduction cites references 2–5 for them. The Discussion cites Rubinger (4) for interferon and Ichimura (3) for six years after surgery. The rows have no individual citation keys. We [transcribed every row](patients.csv) and tested the proposed links against original sources and two later compilations.

| Row | Likely source | What supports or weakens the link |
|---|---|---|
| 1 | [Watanabe 1990, pp. 616–618](https://www.jstage.jst.go.jp/article/internalmedicine1962/29/6/29_6_616/_pdf) | Man aged 67, fever and cough, right lower lobe, resected mass 5.4 cm. Operation in April 1986, no recurrence by January 1990, about 45 months apart. Jiang gives 46 months. |
| 2 | [Ichimura 2005, abstract](https://pubmed.ncbi.nlm.nih.gov/15782574/) | The only six-year postoperative follow-up. The abstract gives **11 mm** on CT, stable for 18 months before surgery. Jiang gives **11 cm**, ten times that diameter. Confirm the measurement method and row before requesting a correction. |
| 3–4 | [Kalhor 2011, abstract](https://pubmed.ncbi.nlm.nih.gov/21496864/) | Four resections, two myxoid tumors. One myxoid case had a death from surgical complications 45 days after diagnosis. Jiang lists both follow-ups as unavailable. The primary abstract cannot assign the death to a particular row. |
| 5 | [Rubinger 1995, archived preview](https://web.archive.org/web/20240418214208id_/https://www.sciencedirect.com/science/article/abs/pii/S0012369216386305) | Only interferon row. Man aged 56, initially asymptomatic, left lower lung, concordant with the preview. Two initial nodules each under 5 mm in that report. Jiang gives 2 cm with no date or matched lesion. |

[Yasin et al., 2020, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7049877/#T1) explicitly attributes a 35-year-old man with an incidental left lower lobe tumor and 72 months of follow-up to Ichimura. Their Kalhor entry identifies the two myxoid cases as men aged 69 and 53, matching rows 3 and 4. [Milacek et al., 2025, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12722692/#table2-17534666251406045) gives 1.1 cm for Ichimura, matching the original unit conversion, but age 32. The Watanabe entries in these two tables give 44 and ten months respectively. Neither compilation can substitute for primary records. The other cases need not be extraskeletal myxoid chondrosarcoma (EMC) by current diagnostic standards.

**Row 5 says “Progress/29 m” in the follow-up column.** No start date or progression rule accompanies this label. The 1995 Figure 2 caption places the second chest image 28 months after starting treatment. Neither a shared clock nor a progression event at month 29 is established. A later progression could coexist with a preceding response. Do not calculate pretreatment growth from the two differently described sizes or count another interferon patient.

## Which treatment outcomes are actually documented?

- [Drilon et al., 2008, Discussion and Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/#T5) and [Han et al., 2010, Discussion and table](https://pmc.ncbi.nlm.nih.gov/articles/PMC3029822/) both describe a partial response followed by 12 months of stable residual disease **after treatment ended**. The wording overlaps. This is one historical case. The [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) describes 16 months of disease control. The original abstract gives 16 months of therapy. The caption supports an image a year later, but that timing alone cannot show uninterrupted stability. An indexed excerpt of [Ogura 2012](https://pubmed.ncbi.nlm.nih.gov/22678528/) mentions partial response over 12 months. Reference 23 matches Rubinger. The surrounding text was unavailable.
- **A second observation has a different outcome.** [Drilon, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/#T4) lists **one course of interferon with progressive disease** in the authors' own series. The drug subtype, site, individual identity and specific assessment method are unspecified. The [previous reconstruction](../../2026-12-13-emc-audit/drilon/README.md) distinguishes 32 assessed courses in 21 people from 32 courses for metastatic disease. Do not combine Table 4 and the literature summary in Table 5 into a response rate.
- [Stacchiotti, reference 27](https://pmc.ncbi.nlm.nih.gov/articles/PMC3534218/) mentions response and [Lubana, reference 17](https://pmc.ncbi.nlm.nih.gov/articles/PMC4492482/) specifies partial response. [Villert, reference 31](https://pmc.ncbi.nlm.nih.gov/articles/PMC4579798/) describes several promising studies but attaches a single case reference. [Wąż, reference 25](https://journals.viamedica.pl/oncology_in_clinical_practice/article/download/108816/86091) uses it in a group of citations about management of metastatic disease. None supplies serial lung dimensions.
- [Jazieh et al., phase I trial, pp. 464–469](https://www.jarcet.com/articles/Vol4Iss3/Jaziehrev.pdf) cite the case among anecdotal responses. Seven of 12 enrolled patients had soft-tissue sarcoma. Three of those seven had stable disease for five, six and ten months on the combination of tamoxifen and interferon. No EMC assignment is possible from the reported histologies.

## Coverage and limits

[Plan](plan.txt) and [source receipts](sources.json), 14 December 2026. PubMed, Europe PMC, OpenCitations and Semantic Scholar identified 7, 9, 12 and 14 citing records respectively. The [16 distinct candidates](candidates.csv) include nine with full citation contexts above, three with indexed excerpts only, two with abstracts only and two with metadata only. The other excerpts concern a breast tumor with adenofibroma and a mesenchymal tumor study citing a precedent. The other abstracts concern costal tumors and pleomorphic sarcoma cell work. Citation contexts in a liver case and a 2026 radiotherapy article were inaccessible. Crossref confirms Rubinger at reference 14 in the latter. OpenAlex listed 14 citations but the list request was rate-limited. Counts from different indexes need not agree.

For the row test, references 2–5 were identified by their direct PubMed links. The downstream Jiang search included five Semantic Scholar records, covering the three Europe PMC and four OpenCitations candidates by DOI. Two full tables are discussed above. One excerpt cites rarity, and the Kumar and Radiopaedia texts were unavailable. A supplementary PubMed title and abstract query returned nine records after two unrecognized phrases were dropped. It identified both later tables and a further accessible [pulmonary report](https://pmc.ncbi.nlm.nih.gov/articles/PMC8384390/) without a resolving reference. Crossmark supplied no status for Jiang. Unindexed sources, additional deposits and unavailable text could change the assignment. No frequency estimate or treatment conclusion follows.

Run `python -B check.py` offline, or append a directory of archived responses named by source key to check hashes, links, table rows and selected text with lxml and PyMuPDF. These checks are AI-assisted. A human reader should verify the complete Rubinger case, Ichimura's imaging and specimen sizes and Jiang's source mapping before using the apparent discrepancies in an editorial request.
