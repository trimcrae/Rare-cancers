---
id: DOC-EMC-ANTIGENS-SPECIMENS18-20261218
title: Which specimens support an EMC diagnosis?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Verify tumor identity, denominators and diagnostic comparisons in public reports.
scope: Thirteen targeted reports including mixed cohorts, laboratory controls and secondary claims.
audience: [external reviewers, maintainers]
---

# Which specimens support an EMC diagnosis?

**The NGS paper reverses the figure key.** In the [PDF p5 caption](https://pmc-oa-opendata.s3.amazonaws.com/PMC12529307.1/PMC12529307.1.pdf#page=5), the authors assign fusions to B and amplifications to C. The plots and individual graphics place amplifications on p6 in B and **fusions on p7 in C**. The XML repeats the caption. This affects where to find the result. The four EWSR1–NR4A3 events in the text agree with the chart.

Three counts describe different aspects of [the same series](https://pmc.ncbi.nlm.nih.gov/articles/PMC12529307/).

- Supplementary Table 1, row 24 in mmc5, gives seven patients with extraskeletal myxoid chondrosarcoma (EMC). Its 102 labels sum to 694 patients. The 90 sarcoma subtypes in the text could involve grouping or omitting other diagnoses. Figures S2 and S3 also label seven.
- Table 2 p3 and Figure 1 p4 show two revisions to EMC, one from myxofibrosarcoma and one from sarcoma NOS. Adding these to seven would assume an unverified time point.
- Figure 2C shows four EWSR1 and two TAF15 fusions with NR4A3. Figure S1 supports both links. Figure S3 ties the first pair to EMC. The custom panel list in mmc6 includes TFG–NR4A3, which does not establish a detected event. No patient-level mapping establishes six unique molecular confirmations or one negative.

Keep broader discrepancies separate. The 24 reported impacts on strategy could include more than the eight changes in approach discussed on p8. Table 3 has 17 regimens and no explicit EMC row. Three listed durations exceed six months. Including two at six reproduces five. Exact dates could change that interpretation. Authors report no objective responses. See [checks](checks.csv) for the alternative denominators and other mixed comparisons.

## Diagnostic errors and test performance

- [Swedish aspiration series](https://pmc.ncbi.nlm.nih.gov/articles/PMC13858663/), Table 4A p5, left S–10, records one histologic EMC with a cytology interpretation of restrained atypia. F denotes incorrect malignancy classification. The right S–10 is a separate leiomyosarcoma. The number of all EMC aspirations remains unknown. Figure 1 leaves 490 after subtraction versus 503 included. Figure 2 supports 428/503 correct binary calls and 148/168 or 88% negative predictive value in paired soft tissue results. The abstract agrees and section 3.1 gives 89%. No individual molecular correction is documented.
- [Moroccan series](https://pmc.ncbi.nlm.nih.gov/articles/PMC9508571/), Ewing subsection p4 and Discussion p7, reports one compatible EMC with EWSR1 rearrangement. Other tumors share that signal. Table 4 yields 59% sensitivity against histology. Its single binary ROC vertex would imply 0.751 versus 0.760 printed. Figure 6 may reflect other inputs. Table 5 uses an integrated diagnosis incorporating molecular data. The [replay](check.py) shows one reconstruction consistent with both final-reference areas. None supplies EMC-specific accuracy.
- [Jugular illustration](https://pmc.ncbi.nlm.nih.gov/articles/PMC9200490/), Figure 8 p6, strongly resembles the [earlier case abstract](https://doi.org/10.55920/2771-019x/1036) by presentation, anatomy and shared authors. Keep a possible overlap link. Publisher access failed and imaging alone cannot confirm molecular identity. The older patient in reference 19 differs. Reference 21 gives a general skull base comparison.

## Controls and secondary claims

[The methylation series](https://pmc.ncbi.nlm.nih.gov/articles/PMC6375211/) includes nine primary EMCS comparators on 450k in Additional file 1, rows 53–61. Figure 1 shows separation without validating a diagnostic test. Two of 17 AFX used 450k according to the manifest despite the abstract assigning all to EPIC. [The exon study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3235801/) has two EWS-CHN tissues in Table 1. Keep them separate from HEY1-NCOA2 mesenchymal disease. Both PMC spreadsheet endpoints returned HTML. Europe PMC and publisher attempts failed. The original array archive was unavailable.

[Chordoma p7](https://pmc.ncbi.nlm.nih.gov/articles/PMC13360090/) correctly carries forward [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4567944/) with zero nuclear positives among 18 EMC. These are tissue comparators. [Fusion survey p3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13206013/) supports a distinct NR4A3-associated class. [Myxoma p2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13140542/) cites MUC4 data that leave both EMC and cellular myxoma negative. [Pineal review p10](https://pmc.ncbi.nlm.nih.gov/articles/PMC13124280/) needs the qualification that [reference 87](https://pubmed.ncbi.nlm.nih.gov/29924341/) studied mimics. Its EWSR1-CREB1 example lacked demonstrable NR4A3 rearrangement. [Endometrial study p5](https://pmc.ncbi.nlm.nih.gov/articles/PMC3297840/) mentions historical SNF mutations. [Original loss cases](https://pubmed.ncbi.nlm.nih.gov/18580682/) lacked detected major fusion transcripts. [OFMT morphology p3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3480774/) has partial support from a separate aspiration series. [The other OFMT paper p3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3424692/) only names the differential.

## Audit limits and replay

AI review only. Independent human verification remains **Pending**. Full public EMC claim review proposed for the chordoma, fusion survey and myxoma reports. The differential-only OFMT report is a contextual exclusion candidate. Keep the remaining nine partial for unresolved source access, case linkage, sample reuse, measurement or denominator questions in [coverage](coverage.csv). These are targeted comparisons under the expanded protocol. They cannot estimate error frequency.

[Passages](passages.csv) distinguishes cited evidence and independent comparisons. [Receipts](sources.json) cover archived XML and public downloads including HTML barriers. PubMed correction links and Crossref DOI updates returned no indexed corrections for the 13 on 18 December. This does not rule out silent edits or unindexed notices. No exhaustive forward citation search here.

Run `python -B check.py` for structure and arithmetic. Add the raw cache directory as an argument for source hashes, article identities, table and spreadsheet extraction and citation anchors. Chart inputs were read visually. Verify those independently, then prioritize the seven-case classification time point and the aspiration flow before pooling.
