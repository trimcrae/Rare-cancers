---
id: DOC-EMC-CINII-VARIANTS
title: Two lung histories found with Japanese search terms
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Verify which reports a CiNii English search missed and check additional lung outcomes.
scope: Four Japanese queries, two English spellings and selected linked reports.
audience: [external reviewers, maintainers]
---

# Two lung histories found with Japanese search terms

**A 2026 report documents at least 1,417 days alive after the first reported lung metastasis.** The title concerns local recurrence after joint replacement and mentions neither EMC nor lungs. A separate 2002 meeting abstract describes a late lung event. Both emerged in the Japanese search. Neither provides paired lung measurements or a drug response estimate.

## What the reports actually measure

- **[Fukushima et al. 2026](https://doi.org/10.5035/nishiseisai.75.1), [PDF pp. 2–3](https://www.jstage.jst.go.jp/article/nishiseisai/75/1/75_1/_pdf/-char/ja/).** Table 1 lists one EMC among 12 surgical patients. Case 1 starts in the right column on p. 2 and continues at upper left on p. 3. The authors report lung metastasis 285 days after surgery, later multiple lung metastases and a palliative approach. The patient was alive with disease on day 1,702. Subtraction gives 1,417 days, about 3.9 years, to this last report. Subsequent survival, exact date of multiple lung lesions, individual lung growth and complete treatment history are unknown. Do not label this interval untreated, stable or progression free.
- **Two easy reading errors.** CT findings at days 1,303 and 1,448 concern the knee region. The first was recognized retrospectively, 145 days before the scan prompting local recurrence diagnosis. Palliative radiation, 50 Gy in 20 fractions, was given for symptoms at the local recurrence. The gemcitabine and docetaxel in the adjacent column belong to case 2, a different sarcoma. Neither treatment supplies an EMC lung response here.
- **[Yamaguchi et al. 2002](https://opac.ll.chiba-u.jp/da/curator/900032707/), [scan p. 272, item 20, lower left](https://opac.ll.chiba-u.jp/da/curator/900032707/KJ00004240089.pdf).** Four EMC with bone invasion. The abstract describes favorable outcomes after three wide resections. The unresectable case developed multiple lung metastases “50 months later” and died. The starting event and interval from metastases to death are unspecified. Do not code 50 months as survival after metastasis or compare treatments across these cases. Item 19 on the same page is a separate rib series. A [check of later publications](follow/README.md) found no reliable way to date the lung course.

Both clinical readings were checked against rendered pages by AI. Molecular confirmation was not established from these reports. No attempt was made to identify people or to add the cases to existing cohorts.

## Which records did the alternate searches retrieve?

CiNii Research articles, 14 December 2026. We used the general q field, unquoted, 200 records per page, through the last page. The comparator, *extraskeletal myxoid chondrosarcoma*, returned 361 distinct article identifiers. Each row below gives distinct identifiers within its query. All listed DOIs were checked after normalizing case and surrounding whitespace, including multiple DOIs on one record.

| Search term | Records | ID in comparator | With DOI | DOI in comparator |
|---|---:|---:|---:|---:|
| extraskeletal myxoid chondrosaroma | 3 | 2 | 3 | 2 |
| 骨外性粘液型軟骨肉腫 | 54 | 25 | 22 | 13 |
| 骨外性粘液性軟骨肉腫 | 17 | 8 | 6 | 5 |
| 骨外性粘液軟骨肉腫 | 2 | 0 | 2 | 0 |
| 骨外性粘液様軟骨肉腫 | 1 | 0 | 0 | 0 |
| Japanese queries combined | 73 | 33 | 29 | 18 |

One record appeared under two Japanese terms. Of 40 additional Japanese identifiers, 11 had listed DOIs absent from the comparator and 29 lacked a DOI in these results. No extra identifier had a direct DOI match to the comparator. Absence of that field leaves publication matches open.

**The missing c.** The [1999 pathology study](https://doi.org/10.1046/j.1365-2559.1999.00735.x) and [2008 case report](https://doi.org/10.11452/neurooncology2005.17.1_1) match the standard results by both identifier and DOI. Both have standard spelling in their titles and the variant in indexed abstract text. The latter shows multiple bilateral lung masses on a chest radiograph ([Fig. 1](https://www.jstage.jst.go.jp/article/neurooncology2005/17/1/17_1/_pdf/-char/ja/)). Only the [2011 Mie series](../jp/README.md) was extra, and the first Japanese query also recovered it. Printed p. 513 uses both spellings, with the variant in the English title footnote and standard spelling in the keywords. These observations cannot establish how CiNii indexed the paper.

**Duplicates and limits.** Matching first author, topic, journal, year, volume and pages suggest repeated citations among the additional records for 1992 volume 10 pp. 418–419 (two IDs), 1992 volume 43 pp. 201–206 (four IDs), 1996 volume 39 pp. 197–203 (two IDs, pulmonary embolism), and 2010 volume 61 pp. 670–671 (two IDs). A [2022 DOI record](https://doi.org/10.11477/mf.1408202423) matches a [standard result without a DOI](https://cir.nii.ac.jp/crid/1520574600932503040) on authors, title, journal, issue and pages. Two 2003 microscopy and molecular reports at pp. 79–81 and 160–168 have likely translated counterparts with matching pages and journal volumes but incomplete author fields. Keep these links provisional. The counts include nonclinical, veterinary and incidental records. They cannot estimate the number of independent studies or patients.

The second Japanese query also recovered the [1987 chemotherapy title](https://cir.nii.ac.jp/crid/1573105975743576576). The catalog still supplies no primary treatment measurements. Other checks include [pathology](https://doi.org/10.14924/dermatol.105.1769) and [no recurrence or metastasis at 20 months after surgery](https://doi.org/10.11477/mf.1408902673), neither a lung response.

## Reproducibility and next step

[Receipts](sources.json) and the [identifier ledger](ids.csv) document this exploratory screen. The ledger contains the 75 IDs across all alternative searches. Columns typo, gata, sei, short and you follow the five query rows in order. Blank DOI fields mean unreported. Run `python check.py` for ledger counts or `python check.py --fetch` to compare fresh API results with those rows. Results can change. These checks do not automate Japanese interpretation.

Stop at the available texts. Have a Japanese-reading reviewer verify the two case passages before using the timelines. Preserve the 1987 source as a priority if the original page becomes available. The positive finding for a retrieval paper is the documented gain from searching Japanese text and inspecting case sections. No correction to these new clinical reports is proposed.

Run `python verify_report.py` with Poppler to check the 2026 case and compare the CiNii description with the full report. The indexed description names EMC and gives local recurrence timing. It omits lung metastasis and the two days used to calculate the 1,417-day interval. The script checks separate text for cases 1 and 2. Reading the original columns is necessary to confirm the interpretation.
