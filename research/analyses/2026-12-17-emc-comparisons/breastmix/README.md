---
id: DOC-EMC-COMPARISONS-BREASTMIX-20261217
title: Breast case measurements, operations and survival
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check source measurements, treatment and follow-up behind breast case tables used in EMC reviews.
scope: Linked reports of breast chondrosarcoma and mixed sarcoma. No additional confirmed EMC patient count.
audience: [external reviewers, maintainers]
---

# What was measured and who was followed?

**The tumor measured 3 cm.** The surgeon removed a larger section of breast tissue. Four later tables use its 6.5 cm dimension in a size field. Two explicitly label this as tumor size. A second problem concerns follow-up. One patient was lost after three months, which three articles describe as three months free of disease. The original gives no dated examination confirming that outcome.

These are source checks behind published discussions of extraskeletal myxoid chondrosarcoma (EMC). The three full readings concern linked clinical evidence. They establish neither three independent studies of EMC nor additional definite patients. A purely cartilaginous lesion, a myxoid background and a diagnosis of EMC have different evidentiary meanings. [Exclusions](exclusions.csv) retain other diagnoses and cases without attributable EMC material. [Checks](checks.csv), [coverage](coverage.csv) and [passages](passages.csv) distinguish direct evidence, comparisons against later tables and open leads. AI readings only. Independent human verification pending.

## Comparing the original cases with later tables

- [Pasta and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC4315059/) p1117 Fig 1 gives an ultrasound diameter near 3 cm. On the same page the first lines under Histopathological results name the 6.5 × 4.5 × 5 cm parenchymal section and then a maximum tumor diameter of 3 cm. The 1.2 cm finding on the next page was fibrosis. The abstract describes extraskeletal chondrosarcoma. A myxoid appearance is reported microscopically. A specific EMC diagnosis remains uncertain.
- [Cong](https://e-century.us/files/ijcem/11/4/ijcem0032535.pdf) Table 1 p4318 case 2 and [Agrawal](https://pmc.ncbi.nlm.nih.gov/articles/PMC11685164/) Table 1 ref 15 show all three excision dimensions. [Sharma](https://pmc.ncbi.nlm.nih.gov/articles/PMC9248243/) Table Ia row 4 and [Santiago](https://www.scielo.org.mx/pdf/facmed/v69n2/2448-4865-facmed-69-02-39.pdf) Table 1 case 16 show the first. Sharma specifies maximum tumor dimension and Agrawal specifies tumor size. Cong labels the column Size and Santiago uses maximum diameter. These latter headings alone do not specify which object was measured. Each matches the original age, right side, operation and follow-up. It is one discrepancy across four uses. The direction of copying among reviews is unknown.
- **Why size matters.** Santiago lists 3* for grade and IIIA for stage. Under the [NCI soft tissue sarcoma staging table](https://www.cancer.gov/types/soft-tissue-sarcoma/hp/adult-soft-tissue-treatment-pdq) for trunk and extremities, the size change crosses 5 cm. Holding grade 3 and N0 M0 fixed would move T2 to T1 and stage IIIA to II. The assumptions, including the starred grade and staging workup, cannot be verified from the case. This is a sensitivity check. No patient is restaged.
- Sharma lists 20 known sizes totaling 196.8 cm. Changing that one entry gives 193.3 cm and a mean of 9.665 cm. Also using the two maxima in the [Beltaos abstract](https://pubmed.ncbi.nlm.nih.gov/433839/) gives 203.8 cm and a mean of 10.19 cm, which rounds to 10.2 or truncates to the reported 10.1. Other measurements still differ. For example, the Gupta 2003 entry has a maximum of 15 cm in Agrawal and 12 cm in Cong. Preoperative chemotherapy and differing specimen or exam dimensions might explain this. The two Gupta reports listed by Pasta, [2003](https://pubmed.ncbi.nlm.nih.gov/14716123/) and [2006](https://pubmed.ncbi.nlm.nih.gov/16856593/), may overlap. Do not adopt a revised cohort mean.
- [Bagri](https://pmc.ncbi.nlm.nih.gov/articles/PMC4360354/) Case Report ends with good condition on discharge and loss to follow-up after three months. Agrawal retains loss under ref 14. Cong case 3, Sharma Ib 5 and Santiago case 15 describe a disease-free interval. A negative evaluation could have taken place, but none at three months is documented in the original. Axillary exam and MRI were negative. Pathological node status is unverified. For Agrawal's own patient the **table itself** reports three months with no evidence of malignancy and the text mentions loss. Both could be true. Delivery of planned radiation is unclear.

## A possible second report and a separate survival question

[The Rome series](https://pmc.ncbi.nlm.nih.gov/articles/PMC4518869/) cites Pasta's case as ref 27. Its Tables 1–3 share several features with that report, including the operation for a right upper outer quadrant chondrosarcoma, age, sex, institution network and adjuvant agents. The chondrosarcoma entry is row 8. Its diameter is 60 mm, its follow-up five years and its chemotherapy described as three to five cycles. The case report gives a 30 mm tumor within a 65 mm specimen, 30 months of follow-up and a six-cycle plan. Units differ for drug amounts. The first publication appeared online in December 2014 and the series in July 2015. Earlier data collection could account for the different follow-up. They lack an explicit crosswalk. Preserve possible overlap, with neither a pooled count nor a five-year extension of the original case.

[The row reconstruction](series.csv) aligns all ten entries by diagnosis, order and surgery. The printed tables support several observations.

| Measure | Text | From the tables |
| --- | --- | --- |
| Age | Median 52.8 years | Median 48.5 years. Mean 52.8. |
| Tumor diameter | Median about 101.6 mm | Median 125 mm. Mean 106.5. The range of 15–160 agrees. |
| Cellular atypia | Six severe cases | Seven marked yes for any atypia. The table omits severity. |
| Outcomes | Two deaths after mastectomy, one lung event after quadrantectomy | Timing and status agree. The lung metastases at year four belong to sarcoma in a phyllodes tumor. |

If the integer years in Table 3 are treated as exact, counting deaths and censoring living patients at last contact gives five-year overall survival of 9/10 by Kaplan–Meier. The single death through year five occurred at year one with ten at risk. The other death was at year six. No comparison of treatment efficacy follows from the two selected groups of five. The text includes prior local recurrences in survivors. No disease at last contact is different from continuous freedom from recurrence.

The Introduction states that five-year overall survival does not exceed 55%. [Bousquet](https://pubmed.ncbi.nlm.nih.gov/18023492/) reports 55% in one mixed series. [Fields](https://pubmed.ncbi.nlm.nih.gov/18723152/) reports 67% and [Zelek](https://pubmed.ncbi.nlm.nih.gov/12829679/) reports 62% even at ten years. All three appear in the Rome bibliography. Patient populations differ. None supplies an EMC survival bound.

A second comparison concerns local relapse below and above a 1 cm margin. Rome cites [Canter](https://pmc.ncbi.nlm.nih.gov/articles/PMC2605207/) and [Lan](https://pmc.ncbi.nlm.nih.gov/articles/PMC4114652/). Canter includes EMC within a broader low-grade group. Neither source showed the quoted margin comparison. A close match appears in nearby ref 31, [Baldini](https://pubmed.ncbi.nlm.nih.gov/10506627/). The complements of ten-year local control of 87% and 100% give 13% and 0%. That study includes 1 cm in the wider group and concerns selected limb and trunk tumors treated without radiation. It cannot define a universal surgical threshold. Separately, the XML link at Rome ref 24 leads to [a 2016 guideline](https://pubmed.ncbi.nlm.nih.gov/27283169/) while the printed guideline citation says 2014. Attribution of that link to an author or publisher is unknown.

## Recovering the source behind MC00553

The exact title **Primary Chondrosarcoma Of The Breast: A Case Report** appears in the [archived six-page PDF](https://web.archive.org/web/20180720062441id_/http://www.webmedcentral.com/wmcpdf/Article_WMC00553.pdf) pp1–2 and the [archived landing page](https://web.archive.org/web/20240417123123id_/https://www.webmedcentral.com/article_view/553). Page 1 dates publication to 7 September 2010. The download stamp is later. The [Crossref entry](https://api.crossref.org/works/10.9754/journal.wmc.2010.00553) supplies the journal label and article_view/553. The article number WMC00553, authors, year and title resolve [Militello ref 11](https://pmc.ncbi.nlm.nih.gov/articles/PMC5389100/).

The case describes a man whose disease progressed to the lungs after three cycles of chemotherapy. He died after respiratory failure. Planned surgery is unconfirmed. This supplies another male example in the broad literature, missing from Pasta Table I. The report describes a purely cartilaginous breast tumor. It supplies no identifiable EMC treatment result. [Kennedy and Biggart](https://pmc.ncbi.nlm.nih.gov/articles/PMC2008190/) Table I p639, row 28 is another important control. The original scan shows death from cerebral hemorrhage after 9½ years without recurrence. The plain text rendering of the Fig 6 legend can read 91 years. The later tables preserved the interval correctly.

## Verification and limits

The [plan](plan.txt) records what was already known from the [earlier comparison](../../2026-12-17-emc-checkpoint/breastpath/README.md). The Rome series was identified during forward tracing. No independent pathology or imaging diagnosis was attempted. [Rakha](https://repub.eur.nl/pub/69726) concerns malignant matrix-producing breast tumors with an epithelial differential. The 21% nodal rate is unsuitable for primary EMC. For [Rao](https://pubmed.ncbi.nlm.nih.gov/11917595/), frozen section clarified a tentative aspiration diagnosis but the abstract does not establish mastectomy. Those two reports and Beltaos remain partial.

The [register](sources.json) lists exact public URLs, timestamps, failed routes and hashes. The three full audits used published PDFs, JATS XML, image files and PMC file inventories. No supplemental file or linked public correction was identified in these packages, PubMed or targeted Crossref update searches. Unretrieved full sources, indexing gaps and differing versions remain possible. The passage ledger separates 32 comparisons from bounded index searches. A search yielding no forward citation for Agrawal still missed the Spanish review. A link does not establish agreement.

Run `python -B check.py` for the table reconstructions and ledger checks. With receipt files stored by key, `python -B check.py /path/to/raw` also tests hashes, citation coverage and original source anchors using lxml and pdftotext. Both passed on 17 December 2026.

**Next checks.** Independently read the p1117 measurement paragraph against all four table headers and the Rome row. Look for an explicit case link and original chemotherapy history before assigning follow-up. Obtain Beltaos pp345–349 for cause of death and the Gupta case pages for size, timing and possible duplication. Human adjudication remains pending.
