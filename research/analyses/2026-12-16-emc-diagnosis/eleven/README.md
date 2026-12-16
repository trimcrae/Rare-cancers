---
id: DOC-EMC-DIAGNOSIS-ELEVEN-20261216
title: Which cases count toward metastasis and the 10 cm prognostic comparison?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Test the metastatic denominator in an early mixed series and reconstruct prognosis in a linked primary paper.
scope: Rank 62, a Mayo cohort of 23, a hand series and selected reporting of these findings.
audience: [external reviewers, maintainers]
---

# Which cases count toward metastasis and the 10 cm prognostic comparison?

**The distinction between “at least 10 cm” and “over 10 cm” affects four of 23 patients in an influential series.** Two of the four died of disease. Three had metastases. The authors included equality in their stated cutoff. Several later papers dropped it. The individual rows also disagree with the original paper's own median size, and give different test results under the stated cutoff. These are reasons to check the analysis before using size for prognosis. They do not establish a biological threshold or a treatment rule.

## The original lead

The [1995 abstract](https://pubmed.ncbi.nlm.nih.gov/7590695/) reports four patients with metastases among eleven with historical myxoid chondrosarcoma diagnoses. One primary arose in bone. **Three or four of the ten soft-tissue cases** could account for the four, assuming one case per patient and mutually exclusive origins. This arithmetic bound cannot establish a risk over time, a pulmonary count or even the membership of all ten in a modern EMC cohort. Secondary bone destruction in four cases is a separate observation. No allocation by stain, surgery or treatment can be recovered here. The [publisher record](https://doi.org/10.1016/0046-8177(95)90196-5) and other full-text routes did not yield the original report. An OpenAlex content listing led to a rate limit. Follow references [2](https://pubmed.ncbi.nlm.nih.gov/6500415/) and [5](https://pubmed.ncbi.nlm.nih.gov/4774491/) for possible prior bone reporting and the finger novelty claim. Neither link resolves the issue.

OpenCitations and Europe PMC returned 41 and 27 citing records respectively, potentially overlapping. Five checked passages concerned origin, staining or site. No transfer of the four events was established there. [Thomas](https://pmc.ncbi.nlm.nih.gov/articles/PMC3193646/) and [McKean](https://pmc.ncbi.nlm.nih.gov/articles/PMC6180899/) describe a usual digital location in the context of tendon sheaths. Two fingers among eleven with six lower-limb tumors support occurrence. A restricted hand subset would need its own denominator. Thomas's Table 2 has one EMC among 39 malignancies from 2000–2010. Figure 7 describes continued follow-up after four years, with no lung outcome. Adjacent figure and skin-count problems are mixed-cohort checks only.

## A citing paper with individual outcomes

[Oliveira et al.](https://www.nature.com/articles/3880161) cite the 1995 series for staining on p. 907. They also provide [23 cases](https://www.nature.com/articles/3880161/tables/2) from 1968–96. This second analysis was added after seeing the table and summary. Fifteen cases were earmarked for another paper (pp. 900–901, ref 30). The matching [McGrory series](https://pubmed.ncbi.nlm.nih.gov/11153986/) reports 16 from 1970–94. Regard these as linked until a final crosswalk is available. Do not combine them or assign particular chemotherapy responses across papers.

* Three patients already had metastases. Eight more developed them among 20 initially localized patients. Lung involvement appears in two of the first three and seven of the later eight. All five deaths occurred among those with metastases. The other six with spread were alive at last report. These counts cannot measure lung shrinkage. Only case 15 has preoperative chemotherapy recorded.
* The five deaths at eight and 23 months and six, 6.8 and 22 years leave risk sets immediately before each death of 22, 20, 16, 12 and two. Multiplying the remaining fractions gives 90.68% survival at five years and 77.93% at ten and twenty years, consistent with 91%, 78% and 78%. Last status alone would obscure the long interval without observed deaths.
* The middle diameter in sorted order is 9 cm. The two adjacent values are also 9. Abstract and p. 905 report 9.5 cm. Neither the printed median nor the mean of 8.78 cm supports treating 9.5 as the average of the displayed values. Additional precision, a different analysis set or a data revision remain possible.

### What the prognostic tests can recover

[Table 4](https://www.nature.com/articles/3880161/tables/4), Methods pp. 902–903 and the visually rendered [PDF](https://www.nature.com/articles/3880161.pdf) abstract use inclusive size and Ki-67 cutoffs. Plain text extraction from the PDF can turn ≥ into >. We withdrew that apparent abstract discrepancy.

The table below gives two-sided asymptotic log-rank p-values. Overall survival counts disease deaths here. Metastasis-free survival counts first recorded spread, including three events at time zero unless restricted. The alternative analysis asks about *new* spread among the 20 initially localized patients. Neither analysis adjusts for other factors.

|Size contrast|Overall|Metastasis-free|Initially localized only, metastasis-free|
|---|---:|---:|---:|
|Published ≥10 cm|.033|.027|Unknown|
|Printed rows ≥10 cm|.006218|.017723|.000180|
|Printed rows >10 cm|.193461|.189053|.033713|

All six other reconstructed factors match the published metastasis-free tests to three decimals with baseline spread at zero. For example the mitotic comparison moves from .036506 to .088459 when excluding baseline spread. This pattern supports a possible implementation without proving it. For overall survival four of the other six match, with age and cellularity close to rounding boundaries. See [all tests](tests.csv). Case assignments for Ki-67 are incomplete and are outside this calculation.

Event before censor at equal printed times is the main convention, using hypergeometric variance for ties. Reversing the order independently at the two tied times for each endpoint leaves the inclusive p-values within .00480–.00680 and .01679–.01869 respectively. This cannot explain the entire gap. Across 286 ordered pairs representing one upward reclassification and one omission, only moving case 8 to the large group and omitting either 3 or 15 matches both published p-values to three places. Setting case 8 to exactly 10 cm also gives median 9.5 in either 22-case set. Case 3's 4 cm knee primary was discovered 4.3 years after presentation with spread. Case 15 received preoperative chemotherapy. **These are post hoc possibilities. No patient entry has been altered.** Other changes or methods could fit. Exact dates, measurement timing and original model inputs would discriminate.

### Downstream and verification

[Ulucaköy](https://pmc.ncbi.nlm.nih.gov/articles/PMC10387953/) pp. 1187–8 calls 9.5 a mean and uses greater than 10. Its own cutoff is a separate question. [Ji](https://pmc.ncbi.nlm.nih.gov/articles/PMC10756670/) ref 26 and [Gupta](https://pmc.ncbi.nlm.nih.gov/articles/PMC5351361/) ref 6 also exclude equality in wording. [Lubana](https://pmc.ncbi.nlm.nih.gov/articles/PMC4492482/) and [Liou](https://pmc.ncbi.nlm.nih.gov/articles/PMC8387072/) preserve equality. The [ledger](checks.csv) links these to one source problem and separates grouped citations and Ki-67. Wording cannot show how a clinician acted or how another study coded patients.

[Forward links](citing.csv) cover 113 Europe PMC records for Oliveira, including one preprint. Of 50 with PubMed-linked PMC IDs, 45 XML and five HTML reports yielded 74 explicitly linked blocks in 48 papers. Two may require expanding citation ranges. These are retrieval counts. Only selected claims have been evaluated. The [source log](sources.json) records URLs, access attempts, timestamps and digests. No linked Crossref updates surfaced for Abramovici, Thomas or Oliveira in the checked routes. Unlinked notices remain possible.

Run `python check.py` in this directory for offline checks with NumPy and SciPy. With lxml, `python check.py /path/to/archive` additionally checks retrieved files named by source keys, publisher tables including the [18-case immunopanel](https://www.nature.com/articles/3880161/tables/3), and citation anchors. [Case data](mayo.csv) encode months from reported diagnosis using 12 months per year. Blank event times indicate no recorded event, zero denotes presentation. Blank lung indicates no metastasis recorded, zero indicates spread without lung listed. Operations W, M and A denote wide, marginal and amputation. Ploidy D, A and T denote diploid, aneuploid and tetraploid. Blank ploidy is unavailable. Indicators mark high cellularity, death, and preoperative chemotherapy where recorded.

AI extraction and checks await independent human verification. First double-enter p. 901 with its dagger footnote, compare the rendered cutoff and [Table 4](https://www.nature.com/articles/3880161/tables/4), and check exact censoring and size ascertainment against any public analysis files. Separately obtain pp. 1215–1220 of the 1995 report to assign the four events, assess diagnoses and recover follow-up. No pooled estimate or error frequency is justified.
