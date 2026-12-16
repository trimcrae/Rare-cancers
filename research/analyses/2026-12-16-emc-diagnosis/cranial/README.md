---
id: DOC-EMC-DIAGNOSIS-CRANIAL-20261216
title: Did recurrence follow complete surgery and postoperative radiation in intracranial EMC?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Audit surgical extent, treatment sequence and clinical outcomes in a mixed series and linked intracranial case reports.
scope: Cai case 7, a separate Wuhan case and selected clinical statements in overlapping reviews including Zhu Table 1.
audience: [external reviewers, maintainers]
---

# Does the reported radiation comparison hold up?

**The case table cannot support the reported comparison of recurrence after surgery with and without postoperative radiation.** [Zhu and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC9131214/) report recurrence in four of five patients after surgery alone versus one of four with radiation after surgery. In their [table](https://pmc.ncbi.nlm.nih.gov/articles/PMC9131214/#T1), the only patient listed with gross total removal, radiation and recurrence had radiation **before** surgery. The authors’ underlying records and grouping decisions remain unknown. This matters because the abstract names a preferred treatment and the Core Tip goes further in attributing better outcomes to that combination.

This check concerns rare tumors reported to originate in the head. It cannot establish what happens after radiation, what to recommend to an individual patient, or how to treat lung metastases. Historical intracranial myxoid chondrosarcoma labels do not establish a single molecular diagnosis. We found no documented NR4A3 confirmation for the index patients of Cai, Zhang or Zhu. See also the [earlier diagnostic checks](../../2026-12-16-emc-survival/historical/README.md).

[Prior question and extension](plan.txt) · [Reported claims, checks and suggested interpretations](checks.csv) · [Source records and access limits](sources.json) · [Recalculation](check.py)

## Where this check began

The [recurrence screen](../../2026-12-16-emc-recurrence/README.md) flagged [Cai et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10288519/) at rank 2. We first tested the one EMC case against the entire series. A Wuhan affiliation search then identified a separate cerebellar case with a disputed surgical classification. We followed its use in later case tables and tested the radiation comparison in one of those reports. The extension is targeted and post hoc. These are AI checks awaiting independent human verification. They do not establish a frequency of errors or close review of all linked articles.

### Did the first patient's tumor return 20 days after complete surgery?

In [Cai, pp. 3–4 and 7–8](https://pmc-oa-opendata.s3.amazonaws.com/PMC10288519.1/PMC10288519.1.pdf#page=3), match case **7** across Tables 1–5. The 27-year-old man had a 130 mm mass involving the left face and head. The history and imaging mention meningioma. Two pathologists reviewed the series, which excluded metastatic sarcoma. The authors describe grade 3 EMC and report gross total resection, recurrence at 20 days and death at three months. They describe all three deaths as tumor related. The assessment used surgical records and postoperative imaging. Without case-specific scans, margins, earlier pathology and dates, we cannot distinguish new growth from persisting disease. A gross total resection means all visible tumor was judged removed.

* The radiation cell has an unexplained asterisk. The narrative mentions choosing radiation after recurrence. Whether it was delivered, when and at what dose remains unclear. No chemotherapy or metastasis is recorded for case 7. The lung finding by imaging belongs to **case 9 with mesenchymal chondrosarcoma**.
* Cases 3 and 10 had targeted sequencing. The [BioProject](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA978484) has four runs with HiSeq 4000 metadata in SRA and ENA. Methods specify NovaSeq4000. Libraries could include controls. No demonstrated run mapping to case 7 follows from these data. A [later supplement, Table S1 entry 24](https://pmc-oa-opendata.s3.amazonaws.com/PMC13846566.1/GCC-65-e70205-s001.docx) tracks the RAF1 fusion to the 28-year-old with an occipital spindle cell tumor, consistent with case 10. Keep this accession question separate from the EMC outcome.
* [The 14-row reconstruction](cai.csv) gives nine gross total and five subtotal operations. Cases 1, 6 and 8 lack follow-up. Among those followed, deaths were 1/7 versus 2/4 respectively. All three grade 3 patients followed died and all eight others were alive at last report. No separate surgery effect follows. Follow-up ranges from 3 to 38 months.
* **Mixed sarcomas only.** Discussion describes both recurrence and mortality as lower than in [Haider's review](https://pubmed.ncbi.nlm.nih.gov/35151057/), which included 78 adults with central nervous system sarcomas, ten spinal. Deaths are numerically lower (3/11 vs 60/78). Recurrences in cases 2, 4, 7 and 9 give **4/11 or 36.4%**, above 21/78 or 26.9%. Even assigning no relapse to all three missing patients gives 28.6%. An unreported restriction to adults gives 3/10 followed. Only if also using all 12 adults does it give 25%. Those missing outcomes cannot be assumed negative. Neither cohort matching nor common follow-up is established. No comparison of underlying risks is justified.

## One patient, two surgical classifications and five later tables

[Zhang et al., 2017](https://pubmed.ncbi.nlm.nih.gov/29381948/) describe a 41-year-old woman at a different Wuhan hospital in March 2015. Different age, sex and site distinguish this case from Cai's case 7. The [public erratum](https://pmc.ncbi.nlm.nih.gov/articles/PMC5815816/) changes attribution and affiliation. It does not settle the surgery. Use the [existing notice entry](../../2026-12-16-emc-systematic/notices/README.md) once. Later tables use the Qin byline.

Read the abstract's Interventions and rotate [page 2, Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC5708947.1/PMC5708947.1.pdf#page=2) to check row 13 against its key. The abstract describes complete excision. The row codes **STL**, defined as subtotal. The emergency scan included bleeding around a 4.9 × 4.3 cm lesion. Surgeons described removing a 3 cm cystic mass with poorly defined dissection margins the next day. The authors attribute a later 1.7 × 1.2 cm finding to bleeding. Neither description settles residual tumor. A 19-month table entry and a narrative beyond 20 months could be successive updates. Retain at least 19 months without reported recurrence. Avoid assigning a precise event or censoring date.

| Later source for the same 41-year-old | Extent used | Additional check |
|---|---|---|
| [Hong, Table 1 ref 13](https://pmc.ncbi.nlm.nih.gov/articles/PMC8561226/#T1) | Subtotal | 20 months. The printed 4,060 cGy converts to 40.6 Gy. The original describes two targets at 56 and 50 Gy. |
| [Selvaraj, Table 1 ref 21](https://pmc.ncbi.nlm.nih.gov/articles/PMC8426030/#table1) | Subtotal | 19 months and one of those doses. |
| [Narayanan, Table 1 row 14](https://pmc.ncbi.nlm.nih.gov/articles/PMC11226283/#TB2340012-1) | Subtotal | 19 months. |
| [Zhu, Table 1 ref 19](https://pmc.ncbi.nlm.nih.gov/articles/PMC9131214/#T1) | Gross total | 20 months and both doses. |
| [Wang, Table I ref 27](https://pmc.ncbi.nlm.nih.gov/articles/PMC12750061/#tI-ol-31-2-15437) | Gross total | Both doses. The original gives separate target prescriptions. Sequence is uncertain. |

## Rebuilding the nine-patient comparison

Check [Zhu pp. 5–6, Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC9131214.1/PMC9131214.1.pdf#page=5) against [p. 9, Discussion](https://pmc-oa-opendata.s3.amazonaws.com/PMC9131214.1/PMC9131214.1.pdf#page=9). Each [transcribed row](zhu.csv) is identified by its **printed reference number**. The authors describe excluding three cases without outcome information and two unrelated deaths. They do not give the exact row list. Exclude refs 13, 16 and 18 with missing recurrence and, provisionally, the patients followed for 13 days and one month (printed 6 and 11). Hong and [Selvaraj](https://pmc.ncbi.nlm.nih.gov/articles/PMC8426030/) support early deaths in these profiles. This leaves the stated 11 patients, including one partial and one subtotal operation, and nine gross total resections.

| Radiation among those nine as printed | References | Recorded recurrence |
|---|---|---|
| None listed | 7, 8, 10, 15, 20 | 4 of 5 |
| Explicitly preoperative | 17 | 1 of 1 |
| Other radiation, provisionally postoperative | 12, 19, present case | 0 of 3 |

Combining the last two rows gives exactly 1/4 versus 4/5. This is one possible reconstruction. The code checks every nine-case selection from all 13 gross total rows. None has a recorded recurrence with radiation unless the explicitly preoperative case is used. Treating a missing outcome as a recurrence would introduce unsupported information.

**Could the timing label be wrong instead?** Zhang Table 1 places Dulou's radiation beneath a postsurgical heading. Hong specifies neoadjuvant treatment, consistent with Zhu's preoperative label. The [Dulou abstract](https://pubmed.ncbi.nlm.nih.gov/22426765/) does not establish sequence and gives the opposite side of the head from Zhu. If this patient actually received postoperative radiation, the numerical split could be explained. The table and comparison still need reconciliation. Do not attribute a particular coding decision to the investigators.

Further tests change interpretation.

* Removing the disputed cerebellar operation from gross total cases leaves 1/3 with any listed radiation and 0/2 with other radiation. These are sensitivity checks only.
* In [Sorimachi's abstract](https://pubmed.ncbi.nlm.nih.gov/18976082/), residual tumor enlarged after partial removal, 14 months from symptom onset. Gross total removal came **second**. Zhu ref 15 gives gross total and recurrence. Hong distinguishes progression and seven subsequent months without recurrence. Wang ref 22 gives no recurrence and adds 59.4 Gy. Verify the complete course before scoring any relapse after gross total removal.
* [Park](https://pmc.ncbi.nlm.nih.gov/articles/PMC3483328/) reports two pretreatment dimensions over time, clear postoperative imaging and six-month symptom follow-up. Interval tumor status is missing in Zhu ref 18. Preserve that uncertainty. Radiation at recurrence in [Salcman](https://pubmed.ncbi.nlm.nih.gov/1513440/) belongs to salvage care.
* In the reconstruction that yields 1/4, the only event occurred by month 10. Other follow-up ends at 12, 20 and 36 months without reported recurrence or death. On ordinary time-to-event assumptions, survival without progression would remain at 75% after that event. **A median would be unreached.** The Discussion says 36 months after calling 10 months a median for the other group. It does not define the second statistic separately. Thirty-six months is the longest observation. The surgery-only event dates are incomplete. Do not substitute last follow-up for progression.
* Zhu's own patient had gross total surgery, 45 Gy in 15 fractions after discharge, improvement of eye symptoms and no clinical or radiographic recurrence reported at 12 months. Preserve this individual result. The reported comparative benefit remains unproven.

Two further discrepancies recur in Wang Table I. [González-Lois](https://pubmed.ncbi.nlm.nih.gov/12181708/) describes a 17-year-old girl with recurrences at 16 and 19 months. Both tables instead assign her profile to [Chaskis](https://pubmed.ncbi.nlm.nih.gov/12134922/), whose record indexes an older male. Both give age 75 for [Akakın's patient](https://pmc.ncbi.nlm.nih.gov/articles/PMC5820899/), aged 35 in the original. Correcting only this age changes the median of Zhu's selected cases from 42 to 40 years. These repeated patterns link evidence without showing the route of reuse or independently confirming diagnoses.

## Coverage and next checks

* The archived PubMed affiliation search returned seven records and warned about the quoted project accession. Check the project directly. Europe PMC supplied 11 citing records for Cai. Semantic Scholar added one. Among ten inspected full reports including supplements, we found no repetition of the mixed recurrence comparison. [42229376](https://pubmed.ncbi.nlm.nih.gov/42229376/) and [39492680](https://pubmed.ncbi.nlm.nih.gov/39492680/) remain unresolved beyond metadata.
* Europe PMC returned 11 records citing Zhang, including the notice. Five case tables are linked above. Four other available records include the notice and PMIDs 42621976, 34007412 and 31849484. PMIDs 40668466 and 37231851 and extra unindexed Semantic Scholar leads remain open. For Zhu, Semantic Scholar returned four links. Wang and [another citing case](https://pmc.ncbi.nlm.nih.gov/articles/PMC13489216/) did not repeat the exact treatment comparison in the inspected passages. The other two require further retrieval. Europe PMC access failed for this citation query. Three Crossref update filters returned zero hits despite Zhang's known erratum. No separate supplement was tagged in the three principal PMC XML records. These checks cannot exclude other versions or notices.
* Run `python check.py` here for the offline tests. With copies of the 74 hashed receipts named by key in [sources.json](sources.json), run `python check.py /path/to/receipts` with Poppler installed. This also checks hashes, printed anchors, table rows, linked publications and accession metadata. Changing database responses require dated comparison. Raw source files are excluded. In Cai, 1 means yes and 0 means no, RT and CT indicate radiation and chemotherapy, and NA indicates unavailable. In Zhu, a dash means no radiation listed, RT means listed without explicit preoperative designation, and follow-up uses days or months. The files reproduce printed classifications before corrections.
* **Human verification priority.** Independently transcribe the five source rows for Dulou, Zhang, Sorimachi, Park and the González-Lois patient, separating each operation, treatment date, indication, imaging result, recurrence and last contact. Obtain the full [Dulou report](https://doi.org/10.5114/ninp.2012.27176) first. Resolve positions against the PDF keys and identify any previously unlisted postoperative treatment before deciding whether the discrepancy is in the table, summary or both. Keep uncertain pathology apart and complete review of the remaining clinical, imaging and molecular claims in linked papers.
