---
id: DOC-EMC-PLATINUM-RESPONSE-AUDIT
title: What do the platinum reports establish about EMC?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Separate documented treatment, reported dose units and measured response.
scope: Selected EMC chemotherapy series, a pelvic case and a subsequent review.
audience: [external reviewers, maintainers]
---

# What do the platinum reports establish about EMC?

**The strongest correction candidate is a unit change.** A review repeated the same numerical amounts for cisplatin in a patient with pelvic extraskeletal myxoid chondrosarcoma (EMC) but changed the unit. In the systemic series, two courses of doxorubicin plus cisplatin had stable disease as the best result. Neither course has an identified lung measurement.

## The dose in the case and the review

The comparison below documents published wording only. These values must not be used as treatment instructions.

| Source | Initial cisplatin notation | Later notation | Timing |
|---|---|---|---|
| [Honda et al., 2023, Treatment](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890794/#s4) | 120 mg/body/course | 100 mg/body | Grade 4 thrombocytopenia after two courses. Dose reduction described after three courses. |
| [Remiszewski et al., 2025, Radiotherapy, printed p. 12](https://link.springer.com/content/pdf/10.1007/s00432-025-06316-5.pdf) | 120 mg/m² | 100 mg/m² | Reduction described after two cycles. The passage occurs in both columns. |

The primary uses a total for one person. The review expresses an amount per square meter of body surface area. Reusing a number with a different unit changes what it means. Neither passage documents a conversion. The discrepancy concerns reporting. The publications cannot establish what was actually administered. The timing difference may reflect conflating when toxicity occurred with when the dose changed. The treatment chart does not label each dose.

Both passages explicitly cite Honda. The pelvic site, initial dimensions and treatment sequence match. Count one case. An [earlier repository note](../../../manuscripts/care-delivery/emc-oligometastatic-rt-concept.md) identified the different attributions for the preceding radiation history. The unit discrepancy occurs **within** the repeated Honda account, independent of who described the preceding case. The Springer and PMC review PDFs have identical hashes. Both columns of the publisher PDF were checked visually and by separate text extraction against the review XML. The full primary PMC text and figures were accessible, but the original BMJ PDF was unavailable. No supplement clarifying dose was apparent. [Honda Crossmark](https://crossmark.crossref.org/dialog/?doi=10.1136%2Fbcr-2022-250218) and [review Crossmark](https://crossmark.crossref.org/dialog/?doi=10.1007%2Fs00432-025-06316-5) both said current. PubMed had no linked correction on either record on 14 December 2026. This does not exclude a change elsewhere.

### Three separate clinical questions

- **Where was the change?** The authors diagnosed a pelvic EMC clinically, histologically and by immunohistochemistry. No fusion result was located. Systemic CT found no metastases before treatment or at seven years. The patient received radiotherapy with intra-arterial cisplatin followed by intra-arterial carboplatin. The authors explicitly say the chemotherapy contributions are unclear. There is no pulmonary treatment response here.
- **What was measured?** [Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890794/figure/F5/) shows pelvic tumor volume going from 401 to 4 cm³ by about month 50. The last plotted number is approximately 1% of baseline. The Outcome text separately reports less than 1% by CT and a trace on MRI seven years after treatment began. The linked [MRI](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890794/figure/F6/) and [CT](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890794/figure/F7/) captions say six years after diagnosis. Verify the scan dates. The primary authors themselves describe a complete response, which the review repeats. There is no explicit RECIST assessment. A small residual imaging finding need not be viable cancer. Do not derive a formal complete or partial response from volume or infer the date it began.
- **How many courses?** The text twice states 19 carboplatin courses. Figure 5 shows five filled downward arrows under CDDP (cisplatin) and **20** open downward arrows under CBDCA (carboplatin). The legend names the drugs but does not define an arrow as a course. Preserve the reported 19, flag the marker discrepancy, and do not replace it with 20. On the [646 × 230 image](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4841/9890794/4d286800d416/bcr-2022-250218f05.jpg), zero-based row 177, columns 140–429, contains 20 dark runs across arrow tops. Rows 180, 185 and 190 each have 40 outlines in the same range. This holds at thresholds 140, 160, 175 and 195 on a grayscale of 0–255. Check visually along with the script.

**Priority for human review.** Compare the original Treatment paragraph and review p. 12 in their latest editions. Confirm both cisplatin units and whether the timing refers to the adverse event or the later reduction. Ask separately about figure conventions if the marker discrepancy matters. Nothing here demonstrates an error in care.

## Directly reported chemotherapy in larger groups

**[Drilon et al., 2008, Methods, Results and Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/#T4).** The centers in the US and UK used expert pathology review. The 21 treated patients contributed 39 courses. Of 32 courses with response information, 11 progressed, 13 had stable disease under six months and eight had stable disease lasting at least six months. The [18 regimen rows](table4.csv), reused from the [earlier analysis](../../2026-12-13-emc-audit/drilon/README.md) and checked against the full source XML, include these three explicitly platinum-containing courses.

| Regimen | Progression | Stable under six months | Stable at least six months |
|---|---:|---:|---:|
| Doxorubicin plus cisplatin | 0 | 1 | 1 |
| Etoposide plus cisplatin | 0 | 1 | 0 |

The study accepts radiologic or clinical assessment. There were no reported radiologic complete or partial responses. Stability could include modest shrinkage. We do not know if the two combination courses were in two different people, what sites were assessed, the lung growth before treatment or whether these were both for metastatic disease. The 32 metastatic courses and the 32 with response information need not coincide. No inference applies to the seven without response information or to unspecified investigational agents.

**[Masunaga et al., 2025, Results, pp. 6–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/).** Among 171 Japanese registry patients from 2002–2022, 29 had distant spread at diagnosis. Of these, 27 had lung metastases and two had peritoneal spread. Sixteen received chemotherapy for advanced disease, including two reported to receive Adriamycin (doxorubicin) plus cisplatin. The eight regimen counts total 20, so they cannot be presumed mutually exclusive. Between zero and two of the two combination recipients could have had lung metastases at diagnosis. All six perioperative chemotherapy recipients described for localized disease received a different regimen. The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC12398172.1/13018_2025_6245_MOESM1_ESM.docx) concerns mortality after surgery for localized disease in 134 people. It gives no link between combination treatment and response.

### Other series and exclusions

- [Stacchiotti et al., 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/), Methods and Results. Eleven with NR4A3 rearrangements received doxorubicin alone (one) or epirubicin plus ifosfamide (ten). Do not count their responses as platinum outcomes. [Chiusole et al., 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/), Results and Table 3, group 11 first-line anthracycline regimens together, four doxorubicin alone and seven combinations. The paragraph does not identify all partners. No inference of platinum use or absence follows. The potential for overlapping referral series precludes simple addition.
- [Morioka et al., 2016, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/). Prior doxorubicin plus cisplatin is assigned to case 6 with **mesenchymal** chondrosarcoma. The two EMC entries list ifosfamide and etoposide or doxorubicin. The lung target decrease reported for EMC case 2 was on trabectedin. [Pollack et al., 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7489365/) studied doxorubicin plus pembrolizumab. The [Takagawa report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9044308/) concerned brachytherapy at other sites.
- Drilon Table 5 and Discussion led to the [Patel](https://pubmed.ncbi.nlm.nih.gov/7900708/), [McGrory](https://pubmed.ncbi.nlm.nih.gov/11153986/), [Saleh](https://pubmed.ncbi.nlm.nih.gov/1451062/) and [Rubinger](https://pubmed.ncbi.nlm.nih.gov/7606973/) abstracts. Patel describes mainly doxorubicin and dacarbazine regimens and no objective responses. McGrory reports two responses among six, but the drugs are unspecified. Rubinger describes a pulmonary response to interferon. These abstracts yield no identifiable platinum lung response. Complete historical treatment tables remain unchecked. Some publisher routes failed. A molecular diagnosis in every historical case cannot be presumed.

**Decision.** Keep the two combination courses as context for the older Japanese report. They cannot verify or refute a measured pulmonary response in that person. No pooled response rate or comparative treatment paper is warranted. Reopen if regimen-specific, site-specific lesion measurements or an expanded historical account are obtained. This targeted cohort review is incomplete. Broader Europe PMC queries timed out in this lane. [Receipts](sources.json) record versions, dates, searches and access failures. Run `python check.py` for offline arithmetic. With Pillow and PyMuPDF use `python check.py --fetch` to repeat selected table, record, text and pixel checks or `--cache DIRECTORY` with filenames equal to receipt keys. HTML and metadata can change. AI readings and automated checks await independent human verification.
