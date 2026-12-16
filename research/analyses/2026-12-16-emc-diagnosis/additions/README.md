---
id: DOC-EMC-DIAGNOSIS-ADDITIONS-20261216
title: Which Liu paper studied lymph node surgery?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Link the registry analysis to later statements and distinguish two clinical studies.
scope: 52 source identifiers, 26 citing records, targeted clinical context and checks for updates.
audience: [external reviewers, maintainers]
---

# Two papers by Liu answer different questions

The [2024 review of lymph node surgery](https://pmc.ncbi.nlm.nih.gov/articles/PMC11683405/) says that preventive lymph node removal improved survival even where the removed tissue had no tumor cells. Twice, [p. 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC11683405.1/PMC11683405.1.pdf#page=9) cites reference 140. **That paper compares survival by spread of disease. It does not compare having this surgery with foregoing it.**

The same bibliography offers a way to repair the attribution. [Reference 37](https://doi.org/10.1186/s13018-022-03050-3), already cited for risk factors, does examine surgery. It has a different first author with the same surname and appeared in the same year. We cannot know which source the authors intended. The comparison in reference 37 is observational and limited to other types of sarcoma. It cannot tell an EMC patient whether this surgery would help.

| Recheck | What to preserve |
|---|---|
| [Ref 140](https://pmc.ncbi.nlm.nih.gov/articles/PMC9303001/), Figure 6 and Discussion | Compares four groups by lymph node and distant disease. Discussion of another study of 631 patients undergoing dissection does not give the claimed survival comparison. [The registry check](../sites/README.md) covers its EMC rows. |
| [Ref 37, Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8931984.1/PMC8931984.1.pdf#page=6) | The six rows sum to 3,276. They are leiomyosarcoma, rhabdomyosarcoma, angiosarcoma, Ewing sarcoma, epithelioid sarcoma and clear cell sarcoma. Of 2,993 without nodal disease, 2,756 had surgery. This explains the smaller [S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8931984.1/13018_2022_3050_MOESM1_ESM.xlsx) denominator. |
| Ref 37, Tables 4–5 and Figures 4–5 | The comparison across five types starts with 968 without the dissection and 260 with it. After matching, there are 244 in each group. The overall survival hazard ratio of 0.718 (95% interval 0.535–0.962) is an association. Unmeasured differences can remain. The separate leiomyosarcoma comparison did not show the same finding. |

## How far did the mistaken exclusion count travel?

The [Europe PMC return](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/35875111/citations?format=json&pageSize=1000) for ref 140 led to [26 MED records](liu.csv). We recovered 19 XML bodies and identified the specific reference in each. [Passages](passages.csv) shows 17 with explicit cross-links and two cited in numeric ranges. An explicit count is the number of XML cross-references. A range check adds the two reports that would otherwise be missed, without claiming to capture every citation in every article. There was no literal 2698 with or without a space or comma in those 19 bodies. Six lacked a PubMed Central identifier in the record and one XML request failed. Figures, supplemental files, translations, other citation databases and indirect repeats remain open. Do not infer that no one repeated the count.

- [Ref 12 in the imaging guidance](https://doi.org/10.1007/s00330-024-10897-z) preserves 11.9%, corresponding to 4,299 of 35,987 across diagnoses at presentation.
- [Ref 28 in a pulmonary metastasis paper](https://doi.org/10.2106/jbjs.oa.26.00034) gives 2.54 for size over 10 cm and discusses metastasis generally. The matching odds ratio in the registry's Figure 7A is **2.543 for lymph node involvement**, with the group at or below 5 cm as reference. The number checks out in that setting. Do not transfer it to the risk of new lung metastases between treatment and surgery.
- This extension follows references after inspecting the registry. The two Liu studies use SEER, with different selections and potentially overlapping records. The external comparators and review are context for the citation trail. Do not add them to the eligible EMC denominator on that basis.

## Identifier and notice checks

The [crosswalk](crosswalk.csv) matches 33 report keys against earlier lists. [Nineteen additions](records.csv) include 14 resolved by a DOI search, one by Crossref and four from the targeted follow-up above. The Crossref language value for the 1983 record refers to its metadata. Verify the actual Japanese text separately. A candidate is a record to check. It can be a comparison source, a version, a notice or another disease. The [citing list](liu.csv) is separate and overlaps. It has one prior key and three entries also in the additions. Reconcile before expanding the inventory.

[Source receipts](sources.json) give PubMed XML, the two surgery searches, Crossref queries and XML access results. PubMed links [a correction](https://pubmed.ncbi.nlm.nih.gov/29390404/) to [its parent](https://pubmed.ncbi.nlm.nih.gov/29381948/). Keep the byline issue separate from data. [A comment link](https://pubmed.ncbi.nlm.nih.gov/31972596/) leads to [PMID 33443863](https://pubmed.ncbi.nlm.nih.gov/33443863/). A comment alone does not establish a correction. [Three context records](context.csv) verify that the comment concerns mesenchymal chondrosarcoma, the alternative archive belongs to a salivary gland study and the pulmonary cohort cited in the maintenance note was published online on December 9. Keep these supporting records separate from adjudicated EMC studies. The Crossref updates filters returned zero for the initial 47 DOIs and the separate pair of surgery and review DOIs. Five individual metadata requests were rate limited. A negative lookup cannot rule out notices.

Run `python -B check.py` here with the adjacent earlier analyses or add a raw directory for hash, identifier, XML, table and supplement checks using lxml and openpyxl. Use the item keys for filenames. The [ledger](checks.csv) includes the positive controls. Reading and adjudication remain human tasks. Next, verify both Liu citations on the review page against the attached bibliography and check the seven unavailable citing records by publisher route.
