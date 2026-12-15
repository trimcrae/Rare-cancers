---
id: DOC-EMC-RIZZOLI-NODULE-FIGURE
title: Were all five EMC patients in the surgery report confirmed to have malignant lung nodules?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Compare the surgical pathology description with the nodule diagram and test overlap and growth claims.
scope: Rizzoli lung surgery series and potential overlap with other Bologna reports.
audience: [external reviewers, maintainers]
---

# Five people with EMC underwent lung surgery. What did pathology show?

[Tetta et al., 2020, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7230600/#jcm-09-01209-t001) explicitly include five people with extraskeletal myxoid chondrosarcoma (EMC) among 71 undergoing first lung metastasectomy at Rizzoli in Bologna. The histology rows sum to 71. Pathology of every resected nodule was required. The study gives no EMC-specific lesion measurements, molecular results or breakdown by treatment.

**The prose and the diagram give different answers about how many patients had cancer in the resected nodules.** The Results say all 71 had at least one malignant nodule. That would include all five EMC patients. In [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7230600/#jcm-09-01209-f002), the sixth pair of lungs from the left in the fourth row has one blue mark and no red marks. The caption labels blue benign and red malignant on histology. The diagram is schematic. It could contain a misplaced mark.

| Check | Prose or table | Figure 2 reconstruction |
|---|---:|---:|
| Patients or lung diagrams | 71 | 71 |
| Malignant nodules | 139 | 139 |
| Benign nodules | 21 | 21 |
| With at least one benign nodule | 12 | 12 |
| With at least one malignant nodule | 71 | 70 |
| Malignant nodules per person, mean ± SD | 3.2 ± 1.8 | 1.96 ± 1.81 |

The mean is a separate issue. Dividing 139 by 71 gives 1.96 even without using the figure. Dividing by 70 gives 1.99. Neither reproduces 3.2. If another denominator or time period was intended it needs clarification. The reconstruction uses sample standard deviation.

The drawing contains 59 red-only, 11 mixed and one blue-only diagram. **If each drawing accurately represents one person, four or five of the five EMC patients had a malignant nodule.** Nothing identifies which histology belongs to the blue-only diagram. Do not subtract one from the EMC count or assign all five to the group with pathologically established lung malignancy without resolving the conflict. A malignant nodule also does not establish that every lesion was malignant. The five diagrams with the smallest and largest malignant counts would contribute four and 37 nodules respectively. These are possibilities using only the diagram, not measurements of EMC burden.

## Growth before surgery and chemotherapy

The Methods require CT scans three to six months before surgery and within seven days of surgery. [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7230600/#jcm-09-01209-t002) compares scans before surgery. It labels chemotherapy between those scans for only 146 of 160 nodules. Therapy around primary tumor resection in Table 1 is a separate exposure.

| Nodule finding | Malignant | Benign |
|---|---:|---:|
| Smaller | 9 | 0 |
| Unchanged | 36 | 17 |
| Larger | 66 | 2 |
| Newly seen | 28 | 2 |
| Between-scan chemotherapy marked yes | 33 | 4 |
| Between-scan chemotherapy marked no | 95 | 14 |
| No chemotherapy category accounted for | 11 | 3 |

The table does not cross the two variables. The following calculation assumes that every chemotherapy entry is a distinct nodule from those same 160 and that the categories are exclusive. For malignant nodules, at least 22 of the 66 enlarging nodules must fall within the 95 labeled no chemotherapy, since only 44 lie outside that group. Counting new and enlarging together gives at least 50 of 94. If the diagram accurately represents all nodules, the two highest malignant counts sum to 18 and the top seven sum to 46. Reaching 22 and 50 would therefore require at least three and eight people respectively. These are lower limits across **all sarcomas**. No chemotherapy during one interval cannot establish absence of other treatments or prior therapy. New detection differs from measured growth. None to all nine shrinking nodules could fall within the chemotherapy group. Do not extract an EMC pretreatment growth rate or drug response.

Additional consistency checks on the same table support asking for the denominators. A Discussion sentence about malignant nodules gives 52.4% with ill-defined margins. That fraction matches 11/21 benign nodules. The full malignant column has 34/139 (24.5%). If the sentence instead refers to a subgroup without growth, the required cross-tabulation is missing. The round-shape row lists 98 malignant and nine benign against 105 total. Its printed 69.1% malignant fraction fits 96/139, which would also reconcile the row and column counts. This is a candidate explanation only. These shape and margin discrepancies do not enter the growth calculation.

## Can the five be added to other Bologna counts?

- [Tetta et al., 2021](https://pubmed.ncbi.nlm.nih.gov/33639455/) describe 164 patients referred for soft tissue sarcoma lung metastasectomy at Rizzoli from June 1988 to July 2019. Ten surnames and initials match the 2020 report. [Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7230600/#jcm-09-01209-f001) in 2020 begins with 170 and excludes 30 for nonuniform CT, 22 for artifacts, 12 for missing histology and 35 for missing scans. The 2020 approval number begins with 2018. No explicit accrual window was located. Neither common authors nor similar starting counts identify a shared series. The 2021 abstract supplies no verified EMC subgroup.
- [Longhi et al., 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11544818/) include five EMC patients receiving stereotactic body radiation therapy for lung metastases at Rizzoli and Bellaria in 2010–2021. Three author names match the 2020 paper. Prior surgery was allowed and reported in 52 of 102 patients. Neither a five-person overlap nor zero overlap can be excluded from the published margins. The two five-person groups represent **five to ten distinct people with EMC** under consistent diagnosis and unique patients within each study. Do not report ten independent cases, combine endpoints, or apply a mixed-cohort response rate to these people.

## Verification and next step

Compare pp. 4–7 of the [journal PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC7230600.1/PMC7230600.1.pdf) with [the counts in reading order](diagram.csv) and [selected Table 2 cells](margin.csv). Figure 2 is on page 7. Row and column refer to the drawing only. The PDF image is higher resolution than the separate [PMC image](https://pmc-oa-opendata.s3.amazonaws.com/PMC7230600.1/jcm-09-01209-g002.jpg). Visual AI reading prompted a second check using connected regions of red or blue pixels. In the original 1347 by 936 pixel image, thresholds of 160 to 200 on the dominant minus opposite color channel and small boundary shifts reproduce the same 71 pairs of counts. Lower thresholds can merge nearby dots. The five settings and grid geometry are in [the check](check.py) and [extractor](figure.py). This verifies the printed pattern, without establishing the accuracy of the drawing.

The [screen](screen.csv) covers 22 PubMed records from a targeted author and lung query. Title and abstract review and targeted checks of linked PMC reports were used for potential overlaps. The 2021 article was closed in OpenAlex, without an open PDF in Semantic Scholar. Publisher and Maastricht routes were blocked, the Brussels link led to a library page and the Bologna search did not yield the full report. [Crossmark](https://crossmark.crossref.org/dialog/?doi=10.3390/jcm9041209) marked the 2020 article current. Its PubMed and Crossref checks yielded no linked update. This search may miss unlinked notices or institutional reports.

Run `python -B check.py` offline. Supply a directory with the saved [source responses](sources.json) to verify hashes, original cells, author overlaps and the PDF image with lxml, PyMuPDF, NumPy, SciPy and Pillow. [Starting question](plan.txt). AI review only. Have an independent reader count the marks, check the definition of the reported mean and look for a public 2021 accepted manuscript with eligibility dates, histologies and explicit prior cohort links. Hold any numerical correction pending those checks.
