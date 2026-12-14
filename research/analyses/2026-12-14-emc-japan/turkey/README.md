---
id: DOC-EMC-TURKEY-VERSION-CHECK
title: What did the Turkish cohort report before the full paper?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test whether the age, follow-up and survival discrepancies arose in archiving or across reports.
scope: A conference abstract, the journal and archived versions, and a targeted correction search.
audience: [maintainers, external reviewers]
---

# What did the Turkish cohort report before the full paper?

**The 51.8% five-year survival estimate and the 24–96 month follow-up range were public in 2020.** Both appear in an earlier meeting abstract. The conflicting individual times appear in the full article as published. Converting that article to an online table cannot explain the mismatch.

## The earlier report

The [Orthopaedic Proceedings abstract](https://boneandjoint.org.uk/Article/10.1302/1358-992X.2020.11.005) and [publisher XML](https://boneandjoint.org.uk/article/10.1302/1358-992X.2020.11.005/xml) identify EORS2020-005, listed for the September 2020 meeting and published in December, volume 102-B, supplement 11, p. 5. The full Turkish Journal of Medical Sciences paper was received in January 2022 and dated 10 August 2022 in final form.

The title names extraskeletal myxoid chondrosarcoma (EMC) in both. The meeting Methods use a broader label. Six author surnames overlap. Both report 13 people diagnosed during 2006–2018, mean age 53.6 years (range 28–73), eight lower-limb tumors, mean tumor size 10.4 cm, one positive margin, five recurrences, six with lung metastasis and seven deaths. Both give 52.8 ± 19.9 months of follow-up, median survival 61 months with the same 50.5–71.4 limits, and the same five-year estimate. Both say lung metastasis did not significantly separate survival curves. Both select an 11 cm size threshold. The conference abstract does not supply the later treatment comparison or individual follow-up. Its closing note directs readers to the authors for figures and tables.

**Treat as a probable repeat report.** These agreements support a common cohort or shared summary. They do not establish identities, consistent definitions or which numbers to use. Do not double either the patient count or the evidence supporting the estimate.

## What the full paper actually says

[Journal PDF](https://journals.tubitak.gov.tr/cgi/viewcontent.cgi?article=5450&context=medical), [archived PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10387953.1/PMC10387953.1.pdf) and [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10387953/). The journal file has two extra preliminary sheets. The seven common pages have identical extracted text and identical pixel renders with the same renderer. All 13, 44 and 28 XML table-body rows, including headers within the body, match the corresponding published pages after whitespace and dash normalization. That text check does not establish column alignment. We also read the rendered tables.

| Printed page | Reading and limit |
|---|---|
| 1183–1184, Abstract, Methods and Results | Histopathologic confirmation required. Kaplan–Meier and log-rank methods specified. Diagnosis dates bound inclusion. No explicit origin for overall survival or follow-up, no analysis cutoff, and no timing of metastasis or postoperative systemic therapy relative to baseline. Seven deaths attributed to disease or complications. |
| 1185, Table 1 | Follow-up uses the symbol n, defined in the footnote as month. Exitus is marked Ex or left blank. The paper does not supply a separate censoring key. Ages include 74 and 75. Follow-up includes 14 and 19. CT means chemotherapy. One row has both RT and CT. The last lung-positive row has neither. |
| 1185, Figures 3–4 | Figure 3 legend uses less than 11 versus at least 11, consistent with Table 3 and more precise than the Discussion's wording “above 11.” Figure 4 uses Postop KT and the caption calls this CT. The axis reads Months. Neither plot identifies the starting event or reports a lung-specific response. |
| 1186, Table 2 | Age range 28–75, agreeing with the patient table rather than either abstract. Follow-up median 52 months (24–96). Five with postoperative chemotherapy and six with lung metastasis. The footnote about repeat resection and amputation concerns recurrence. |
| 1187–1188, Table 3 and Discussion | Table 3 labels the limits around 61 months as a 95% confidence interval. Results calls these a range. Avoid reading them as minimum and maximum observed survival. Lung metastasis has P = 0.085 versus 0.024 for chemotherapy. Discussion acknowledges more advanced disease in the chemotherapy group and refers to referral case mix when explaining low survival. |

Different time origins such as surgery versus diagnosis, different extraction dates, an earlier table, or data entry errors are plausible. None is established. A later follow-up update alone would not lengthen survival already completed at death if the starting event and recorded dates stayed fixed. One would need the time definitions, analytic data cutoff, group coding and original survival output to resolve this. Classifying a later therapy or later lung spread as present at baseline could also bias a survival comparison. The paper does not give enough timing detail to assess this. No drug regimen or serial lung measurement supports a treatment effect.

## Correction search and reproduction

On 14 December 2026, [PubMed](https://pubmed.ncbi.nlm.nih.gov/36326382/) had no linked correction in its XML, and a [Crossref updates query](https://api.crossref.org/works?filter=updates%3A10.55730%2F1300-0144.5422&rows=20) returned zero. Europe PMC title and DOI searches returned the journal report, and no explicit correction surfaced in the targeted queries or six indexed citing titles. [University metadata](https://avesis.aybu.edu.tr/publication/details/1a80c2e7-0efe-44ed-9e50-284f219c4e16/oai) repeats the summary. No supplemental material element occurred in the PMC XML. The publisher-hosted meeting text was accessible even though the DOI resolver failed. Metadata searches cannot exclude an unlinked notice, presentation materials or later changes.

See [source receipts](sources.json). Run `python check.py` for receipt checks or `python check.py --fetch` with PyMuPDF to verify the original PDFs, tables, conference text and selected correction links. Alternatively use `--cache DIR` with files named by receipt key. Check the original dates, printed labels and two versions independently before outreach. The original downloads and cached replay succeeded. A repeat journal PDF request with the default Python user agent returned HTTP 403. Repeating with the original research user agent returned identical bytes. Live server access can vary. This was AI review only.
