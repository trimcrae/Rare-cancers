---
id: DOC-EMC-SAFETY-BLEED-20261216
title: What happened before the bypass and when did the tumors recur?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Recover a safety event, test outcome definitions, and reconcile recurrence and imaging in a linked primary report.
scope: A two-case technical report, a separate femoral vein case, linked imaging reports and supporting mixed studies.
audience: [external reviewers, maintainers]
---

# The bleeding preceded the definitive bypass

[Barillà et al., Case 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13049615.1/PMC13049615.1.pdf#page=2) describes a man aged 54 with extraskeletal myxoid chondrosarcoma (EMC) in the right groin. This is [rank 37](../../2026-12-16-emc-diagnosis/screen/decisions.csv). Both abstract readings were uncertain. The diagnosis appears in the body and Figure 2. Molecular status is unknown.

- Radiation preceded excision. The surgeons removed veins and preserved arteries. A wound infection at one month involved resistant staphylococci and Enterococcus. Major bleeding from an artery required emergency repair. No separate time from radiation to bleeding can be calculated.
- After further repairs, an infected donor graft, stents and thrombosis, the patient had another hemorrhage. The authors attributed it to extensive infection. The three-week interval relates to ischemia after stenting. The paper gives no way to isolate the effect of radiation from the extensive surgery, infection and repeated procedures.
- After definitive bypass, the authors report six weeks of antibiotics and an open graft without reinfection at 12 months. Compare p. 3 with [Figure 5 on p. 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC13049615.1/PMC13049615.1.pdf#page=5). No cancer response or local control outcome follows from that imaging.
- The suspicious lung nodules and chemotherapy belong to **Case 2 with leiomyosarcoma**. Restaging reportedly excluded distant disease. The venous graft, nine-month follow-up and improved swelling also belong to Case 2. The [commentary](https://pmc.ncbi.nlm.nih.gov/articles/PMC13365836/) discusses both operations and cautions about selection. It adds no EMC case.

## The linked imaging paper needs a separate correction

The search for a duplicate found [Oike et al.](https://pubmed.ncbi.nlm.nih.gov/24818862/), a distinct case involving the femoral vein. This patient was 70, had postoperative radiation and was followed for eight months. The publisher returned only the abstract. Two citing articles led to [Zhang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6011095/). This is a separate study, found after the initial plan. It included 13 surgically assessed cases across two hospitals. The diagnosis rests on the authors' pathology report. No individual molecular confirmation was identified.

**Four people had local recurrence among nine with reported follow-up.** Compare [p. 4, section 3.5](https://pmc-oa-opendata.s3.amazonaws.com/PMC6011095.1/PMC6011095.1.pdf#page=4) and [p. 6, Discussion](https://pmc-oa-opendata.s3.amazonaws.com/PMC6011095.1/PMC6011095.1.pdf#page=6). The first reports 5–19 months. The second explicitly describes four in the study group within 2–4 years after surgery. As intervals they are disjoint. The maximum reported follow-up was 33 months. If the later wording gives only an upper bound, earlier events could qualify. Confirm dates and operations before using either for time-to-event analysis. The additional recurrence after a second surgery concerns someone already counted. One person died of lung metastases. No row identifies that person or whether they also had local recurrence. Four patients lack reported follow-up here.

| Compare [Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6011095.1/PMC6011095.1.pdf#page=3) with the text | Finding and limitation |
|---|---|
| Age and sex | Ages sum to 597, giving 45.9 years versus 41.9 in Results. Case 10, the only 48-year-old with chest wall disease, is female in the table and male in Figure 6. The six men and seven women in the table match Results. |
| Tumor size | The larger of each pair averages 5.74 cm, range 1.5–12. The text gives 5.3 and later 5.5 with maximum 8.9. The first nine rows reproduce the latter mean and range. The first eleven give 5.3 rounded. These are post hoc coincidences or possible subset clues. The paper does not link row numbers to follow-up. |
| CT and MRI | Seven rows have CT descriptions and ten have MRI entries. Four have both, as the limitations state. If everyone had at least one test, 13 minus ten plus four gives seven. The abstract, Methods and Results give six, seven and nine CT cases. Six have enhanced CT entries. Slashes may indicate missing information. |
| Case numbering | The first case number in Results 3.2 appears to be 1 where Figure 2, Table 1 and the limitations support 2. Case 6 crosses the 10 HU threshold in opposite directions in Results and Table 1. Keep both conflicts open. |
| Calcification | The abstract and Discussion mention three. Table 1 identifies two CT cases. Results describes two with a particular pattern. Microscopic and radiographic findings or different patterns could explain part of this. [Ji et al., Discussion ref 12](https://pmc.ncbi.nlm.nih.gov/articles/PMC10756670/) preserves three among 13 in a CT discussion. Do not quote 3/13 as a CT detection rate. |
| Prognosis in other series | [Kawaguchi](https://pubmed.ncbi.nlm.nih.gov/12599237/) reports 100% and 88% survival at five and ten years. [Meis-Kindblom](https://pubmed.ncbi.nlm.nih.gov/10366145/) reports 90% and 70%. Zhang's 100% then approximately 70% should not be treated as one cohort. The 48% and 46% rates also have distinct bases of 83 and 76 in the latter paper. |

## What the wound statistics actually measured

[Barillà, p. 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC13049615.1/PMC13049615.1.pdf#page=4) describes 35% versus 17% as wound dehiscence, or reopening. [The randomized trial](https://pubmed.ncbi.nlm.nih.gov/12103287/) reports **wound complications within 120 days** in 31 of 88 evaluable patients given radiation before surgery and 16 of 94 after. The difference is 18.2 percentage points, consistent with the published 18 points. A two-sided Fisher test rounds to the reported p of 0.01. The full trial article was unavailable. [Later methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11095023/) citing it describe drainage, readmission for antibiotics and other possible events. That protocol uses its own 90-day window. [A second source](https://pmc.ncbi.nlm.nih.gov/articles/PMC11417144/) preserves the 120-day window. The dehiscence-specific rate remains unknown.

Barillà p. 1 calls [Klein et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11527775/) multicenter. The cited study describes one center. Its 23.2% overall infection rate is correct for 85 of 366. Eight were later than 90 days. Table 1 uses groups of 77 and 289, but the diabetes, smoking and arteriosclerosis rows sum to 85 and 281. Pearson tests without continuity correction on those latter counts reproduce all three printed values. The preoperative radiation cells instead sum to 107 exposed and 259 unexposed, compared with 103 and 263 printed. Check [Table 1 p. 4 and Figure 1 p. 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC11527775.1/PMC11527775.1.pdf#page=4) before using the models. No identifiable EMC outcome was found in this supporting report. These external controls cannot supply an EMC risk estimate or count as separate EMC reporting errors.

## Two claims that can be narrowed now

Zhang p. 6 says calcification had never been reported. [Oh et al. in 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC5083120/) describe extensive calcification on CT and ultrasound, Figures 1 and 2, in a neck tumor considered consistent with EMC on excision, Figure 5. This refutes the unrestricted claim about earlier reports. We cannot verify the modern diagnosis from the images or use the historical case to resolve the number in Zhang.

The Introduction uses references 5 and 6 to support a male preference over 40. [Reference 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5288621/) reports a **mesenchymal** shoulder tumor. It uses the abbreviation EMC broadly and says **female** preference. Its Introduction cites two papers on mesenchymal disease. [Reference 6](https://pubmed.ncbi.nlm.nih.gov/27655120/) does describe myxoid disease in middle-aged men. Change the supporting citation without reversing the underlying claim or imposing a strict cutoff.

A second AI read of the PDF and XML agreed on the row counts. Six of the seven CT entries document enhancement. This could explain six in the abstract, but leaves nine unexplained. Checking all 715 possible sets of nine also failed to recover both the mean age of 41.9 and the stated 5.5 cm mean larger dimension in the same group. The Discussion mentions onset, which might differ from age at imaging. Use 45.9 only for the ages printed in the table.

## Limits and independent checks

[Plan](plan.txt) · [Dated extensions](extension.txt) · [Checks and interpretations](checks.csv) · [Imaging rows](imaging.csv) · [Source receipts](sources.json) · [Code](check.py)

The receipts include all nine references of the technical paper by PubMed lookup. Mixed cohort checks are limited to clinical context. The sole Europe PMC citing record there was the commentary. Of three links for Oike, two journal reports discuss CT, including Zhang's range 19–21. Ji's earlier version was inaccessible. Of eleven Europe PMC citing records for Zhang, six XML bodies were available. The Ji passage was the focused check. The others still require full comparison. Crossref updates queries returned no linked updates. PubMed comments alone do not establish corrections. The registry searches did not recover the original randomized trial record. Recheck unavailable sources via different public routes.

Run `python -B check.py` with SciPy for calculations and add the raw directory with files named by receipt keys for archive checks using PyMuPDF. Receipts pin external inputs, including reused XML. AI review only. The checks do not independently diagnose images or validate clinical records. Next, have a reader transcribe the thirteen rows from the rotated PDF before viewing this analysis, identify all instances of surgery and recurrence dates, and check whether a missing follow-up table or earlier version explains the subgroup pattern.
