---
id: DOC-EMC-INTRACRANIAL-20261222
title: Which treatment preceded the intracranial EMC recurrence?
kind: memo
status: live
date: 2026-12-22
last_verified: 2026-12-22
purpose: Reconstruct treatment order and follow-up in a small intracranial series and test dependent clinical and imaging claims.
scope: Packet 79. Targeted retrieval and linked original-source checks under amendment 8. AI-only review.
audience: [external reviewers, maintainers]
---

# Which treatment preceded the intracranial EMC recurrence?

**The only recurrence in Zhu’s four irradiated cases followed radiation given before surgery.** That patient also received ifosfamide, but the recurrence had already happened when chemotherapy began. The sequence rules out using this case to document a failure of either postoperative radiation or preventive ifosfamide. It does not establish which treatment works.

The [journal archive](https://journals.viamedica.pl/neurologia_neurochirurgia_polska/article/view/60778) supplies [Dulou et al., 2012, pp 76–81](https://journals.viamedica.pl/neurologia_neurochirurgia_polska/article/download/60778/45976). Earlier publisher and identifier searches had missed this copy. The page, DOI 10.5114/ninp.2012.27176, citation, byline and complete six-page article agree. Both figures and all three tables are present. No additional attachment or correction was identified there.

## One patient, several uses

1. A pulmonary embolism delayed surgery. The patient received 60 Gy in 30 daily fractions during the delay. The authors describe slight enlargement without a formal response measurement (p 77).
2. The surgeons describe gross total removal in pieces with an indistinct deep margin. The pathology describes infiltration. Neither microscopic clearance nor residual tumor is established (pp 77–78).
3. MRI showed same-site recurrence three months later. Four cycles of ifosfamide followed, with no clinical benefit reported and moderate MRI progression (p 78). Table 2 on p 79 says **RT before surgery** even though the column heading refers to postoperative treatment. Earlier adjuvant treatment concerned breast cancer.

Keep the historical intracranial diagnosis as reported. No patient-specific NR4A3 confirmation is shown. The age, history, delay, treatment and operative findings suggest overlap with the earlier French NR48 report (series63-347-01–02). Do not count it as an independent response.

## Reconstructing the radiation comparison

[Zhu et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9131214/#T1) already labels Dulou’s course preoperative. In the Discussion, search for “Due to the extreme rarity” to find the comparison of 4/5 recurrences after surgery alone with 1/4 after surgery and postoperative radiation. [All 16 clinical rows](zhu.csv) are retained. Omitting the three rows without recurrence status and the two apparent early unrelated deaths gives the stated 11 patients, nine with gross total removal. The authors do not give a roster of exclusions. Use the clinical rows because two historical names appear interchanged across reports.

| Gross total resection and initial radiation | Reported recurrence | Basis |
|---|---|---|
| No initial radiation listed | 4 of 5 | Zhu refs 7, 8, 10, 15 and 20. Retreatment is separate. First event times and the distinction between recurrence and residual growth are incomplete. |
| Preoperative | 1 of 1 | Dulou, ref 17, MRI recurrence at three months. Ten months is the narrative interval to death. |
| Postoperative with known status | None reported in three | [Im, p 302](https://pmc.ncbi.nlm.nih.gov/articles/PMC3055022/) at 36 months, [Qin](https://pmc.ncbi.nlm.nih.gov/articles/PMC5708947/) beyond 20 months with concurrent temozolomide, Zhu at 12 months. |
| Postoperative with unknown status | Unknown, excluded above | [Park](https://pmc.ncbi.nlm.nih.gov/articles/PMC3483328/) reports symptom improvement at six months. Tumor control cannot be imputed. |

Pooling both sequences reproduces 1/4. Restricting to postoperative treatment need not reverse the apparent direction. Different follow-up, selection, co-treatment and uncertain case definitions preclude a benefit estimate from this comparison.

Zhu explicitly calls the surgery-only 10 months a median and gives “the PFS was 36 mo” for the combined group. **Thirty-six months is a documented event-free observation in Im.** Under a surgery origin, with four patients at risk at month three and subsequent event-free contacts censored at last follow-up, the sole event leaves 3/4 progression-free. The median is unreached. The postoperative subset has no observed events. These are conditional checks. The authors may have meant an individual observation, and the surgery-only median cannot be independently reconstructed. The next test is the included roster, individual time origins, event and censoring dates, and definition of the 36-month statistic.

Evidence from other settings needs its own qualifier. [Bishop et al., Fig 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) report better local control in a broader series including preoperative radiation. [Drilon et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/#T2) show local recurrence in 9/22 with radiation and 18/51 without, with no demonstrated crude advantage. The latter attribution was already checked in cranium-32. Neither answers the intracranial postoperative question.

## What should change in the evidence table?

| Source and claim | Best-supported reading | Consequence and limit |
|---|---|---|
| [Qin, Table 1 row 6 and p 4, ref 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC5708947/) places radiation after surgery and invokes recurrence despite functionally safe wide excision. | The original describes preoperative irradiation and gross total piecemeal removal. Wide excision is discussed separately. | Retain early recurrence after reported total removal. No evidence that a documented wide excision failed. Qin accurately reports ifosfamide dosing and lack of benefit. |
| [Selvaraj, Table 1 and Discussion, refs 18 and 21](https://pmc.ncbi.nlm.nih.gov/articles/PMC8426030/) describes two adjuvant chemotherapy cases, including ifosfamide. | Only Qin’s postoperative temozolomide fits among those two. Dulou received salvage ifosfamide. The table groups preoperative radiation with adjuvant treatment too. | Remove this adjuvant ifosfamide precedent. This is a two-citation check. Selvaraj’s own case received 54 Gy in 30 fractions. No demonstrable change in prescribing. |
| Dulou pp 80–81, ref 2, attributes 37% distant metastasis and 3.3 years to Drilon. | [Drilon Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/#T2) assigns both values to local recurrence (18 + 9 = 27/73). Distant recurrence was 10 + 9 = 19/73 (26%), with a reported median interval of 3.2 years among those recurring distantly. | Correct the endpoint in summaries. These are observed counts after curative-intent therapy in broader EMC. They do not estimate individual or fixed-time intracranial risk. |
| Dulou p 78 gives death ten months after surgery. Table 2 gives five months each for survival and follow-up. | An earlier snapshot is possible. Neither the three-month recurrence nor later reviews resolve the date. | Quote the narrative with the conflict. Do not pool survival without a clarified time origin and date. |
| Dulou p 80 says three of six earlier patients with 13–37 months of follow-up relapsed. | Tables 1–2 support two marked recurrences. Repeat events in one patient cannot add a third patient. [Im Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3055022/) describes failure in Sato after partial removal. | A different progression definition might explain three. The discrepancy matters in six people. Neither proportion is a verified replacement estimate. |

## What survived the challenge?

* **Imaging.** [Shi’s abstract](https://doi.org/10.1007/s10072-025-08362-w) and [supplement S1](https://static-content.springer.com/esm/art%3A10.1007%2Fs10072-025-08362-w/MediaObjects/10072_2025_8362_MOESM1_ESM.docx) remain partial evidence. All 15 printed test statistics match Pearson calculations on rounded percentages, none on counts. Ten rows report P below .001. With probability-ordered fixed-margin exact tests on the counts, one falls below .001, four below .05 and two below .05/15. The calculation does not establish how the authors generated their results.
* S1 puts ref 44 in the mixed T2 category. Dulou Table 3 on p 80 distinguishes homogeneous high T2 signal from heterogeneous enhancement. Moving that case to high changes 8/10 to 9/10 and exact P from .000324 to .000041. Moving Park and Zhu the other way as well gives .001110. The descriptive contrast survives. A different reading protocol remains possible. Five myxoid reference IDs overlap between CT and MRI. Named positive cleft sources also appear in T2 and lobation rows. Unnamed negatives prevent reconstruction of a joint decision rule. Shared patients across features alone do not invalidate separate tests.
* **Pathology.** [Wang Table II](https://pmc.ncbi.nlm.nih.gov/articles/PMC12750061/) assigns cytokeratin and S-100 positivity to Park despite explicit negatives. Dulou p 78 reports strong cytokeratin and less intense PS-100 positivity. Counting weak positivity, holding all other rows fixed and limiting to historical cases with both results, the printed 1/9 becomes 0/9 after the Park change alone and **1/10** after both changes. The coexpression example survives in another patient. There is no diagnostic frequency estimate.
* Qin’s abstract reports complete excision and the case gives progression-free survival beyond 20 months. Selvaraj lists subtotal removal and 19 months. Retain the originals and uncertainty over resection terminology and follow-up origin. No separate treatment inference follows.

## Reproduction and reopening

[Source receipts](sources.json) · [Individual routes](routes.csv) · [Coverage](coverage.csv) · [Claim comparisons](evidence.csv) · [Independent challenges](challenge.csv) · [Decisions](judgments.csv) · [Run](run.csv).

AI-only checks of public materials. Five new Major findings concern the surgical margin, chemotherapy timing, local versus distant endpoint and two incompatible outcome summaries. Radiation timing across the three reviews strengthens one existing finding. None is a confirmed public correction. The chemotherapy disagreement was resolved on the loss of the only named ifosfamide example, irrespective of whether practice changed. The relapse disagreement was resolved on the printed patient count, leaving the underlying outcome uncertain. The second pass added the independent margin and chemotherapy checks and consolidated the repeated radiation classification.

The recovered article moves from access closure to review through available evidence. No new full audit. Reopen the historical denominator for [Sato](https://pubmed.ncbi.nlm.nih.gov/8310804/), [González-Lois](https://pubmed.ncbi.nlm.nih.gov/12181708/) or [Cybulski, Dulou ref 11](https://pubmed.ncbi.nlm.nih.gov/3982625/) if available. For this last citation the journal issue page required payment, and [OpenAlex](https://api.openalex.org/works/W2058031013) listed no repository copy under either DOI. It is a source check only, separate from the 17 priority reports in the retrieval log. Distinguish diagnosis, residual disease, first recurrence and salvage. Reopen Shi for the full article, a correction or the case-level coding rules. Failed lookups are not evidence of permanent unavailability.

Run `python -B research/analyses/2026-12-22-emc-intracranial/verify.py` from the repository root. The default checks use the archived counts and two transcriptions. Add a directory containing the files named by the source keys for digest, PDF, XML and Word checks with PyMuPDF, lxml and python-docx. Public files are linked rather than redistributed.
