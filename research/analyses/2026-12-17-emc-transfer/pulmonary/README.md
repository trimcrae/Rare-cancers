---
id: DOC-EMC-TRANSFER-PULMONARY-20261217
title: What counts as a recurrence in the mixed pulmonary review?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile reported treatment, recurrence, diagnostic performance and subtype claims with source cases.
scope: One primary pulmonary case and review, 46 earlier patient rows in 45 reports, 57 references and one CARE supplement.
audience: [external reviewers, maintainers]
---

# What counts as a recurrence in the mixed pulmonary review?

[Milacek et al.](https://doi.org/10.1177/17534666251406045) report about 21% recurrence and an average of 21 months. **Neither figure gives the chance or timing of relapse for a person with EMC.** The reports combine different cancers arising in or around the lung. They do not form a group of patients treated for lung metastases from EMC elsewhere.

The [full report](https://pmc.ncbi.nlm.nih.gov/articles/PMC12722692/) has its own separate case. The clinical account describes low-grade disease with hyaline cartilage and no evidence of recurrence at a clinical examination twelve months after surgery. The last illustrated CT was at six months. Figures 1–5 on pp2–4 and the [CARE checklist](https://pmc-oa-opendata.s3.amazonaws.com/PMC12722692.1/sj-pdf-1-tar-10.1177_17534666251406045.pdf) support a case description, with no molecular evidence establishing EMC in this patient.

This extends the [earlier symptom and selection audit](../../2026-12-16-emc-landmarks/anemia/README.md) without re-counting its six comparisons. All judgments here are AI checks of public materials, pending independent human verification.

## Reconstructing the two 21s

Number the patient lines in Table 2 pp5–7 from Hamilton as 1 through Nichkaode as 46. Carry the Kalhor reference across its two lines. The treatment column identifies 33 single operation entries and four other operative courses. Thus 37/46 gives 80.4%, consistent with p9. Two treatments are missing. The review cautions about missing outcomes.

| What is counted in the printed table | Rows or fraction | Interpretation |
|---|---|---|
| Operative rows missing a final outcome | 11/37 | This includes row 10, which describes recurrence in the size column. |
| Final cell mentions recurrence or metastasis | 7/37 (18.9%) | Rows 13, 17, 23, 24, 35, 37 and 42. |
| Any column, one mention per person | 9/37 (24.3%) | Rows 10 and 16 are added. Four mention recurrence and six mention metastasis with row 24 shared. |
| Any column restricted to operative cases with an informative final cell | 8/26 (30.8%) | Selection changes both numerator and denominator. |

These are text counts. Dividing the last eight by all 37 gives 21.6%, but would mix denominators and overlook row 10. None establishes the authors' rule or a corrected recurrence rate. Absent outcome data cannot establish freedom from recurrence. Case selection, unequal observation and repeated operations preclude a reliable survival reconstruction.

A possible numerical explanation for the mean on p9 is to use the first timed disease event in each informative **last cell**. Row 13 dates death, leaving six times in rows 17, 23, 24, 35, 37 and 42. Averaging 28, 11, 54, 21, 8 and approximately 1.38 months gives 20.56 months. This exploratory calculation mixes a 4.5-year interval before a vertebral metastasis following prior recurrences with other events and a detection six weeks after surgery. Onset times remain unknown.

- [Onari p733](https://www.jstage.jst.go.jp/article/haigan/46/6/46_6_733/_pdf) supports local recurrence at eleven months. The Japanese abstract starts 46 months at initial surgery. The English abstract refers to initial onset and absence of other organ involvement.
- [Li pp4760–62](https://e-century.us/files/ijcem/9/2/ijcem0017713.pdf) describes renal and gluteal metastases yet explicitly records no local recurrence. Its gross size matches the later review, though Li's own summary table gives a smaller value.
- [Kurotaki](https://pubmed.ncbi.nlm.nih.gov/1636438/) describes contralateral metastasis at three years despite the later review's one-year disease-free entry. [Shah](https://pubmed.ncbi.nlm.nih.gov/17609814/) documents several prior events. Later disease-free intervals can coexist with recurrence.

## Corrections and limits that matter

| Location and original reading | Evidence and interpretation |
|---|---|
| Row 41, eight months stable after chemoradiation | [Wen, Treatment, Outcome and Fig 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10198077/#F3) shows initial stability after diagnosis in December 2021, then progression assessed by RECIST after radiation beginning February 2022, then similar CT after four cycles of temozolomide plus bevacizumab in April–July. Eight calendar months inclusive may explain the summary. Continuous disease control is contradicted. The temporal sequence cannot establish that radiation caused progression. This is dedifferentiated disease. Fig 1 predates that treatment. |
| Row 46, no outcome | [Nichkaode p PD13](https://doi.org/10.7860/jcdr/2025/78557.20910) gives three postoperative years recurrence-free. Correcting just this cell leaves ten operative rows lacking a final outcome. |
| Row 34, disease-free three years | [Wang Case 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4114614/) documents survival at three years. Recurrence status is unstated. The other two masses involve ribs, supporting caution before adding them. |
| Row 40 coded female, row 39 lacks size | [Nasri Case presentation](https://pmc.ncbi.nlm.nih.gov/articles/PMC8384390/) specifies a man, changing 25/46 to 26/46 male if corrected alone. [Yasin Fig 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7049877/) supplies a 5 cm resection size. |
| Radiology p8 cites PET/CT sensitivity 94% and specificity 89% for staging | [Zhang Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC7310032/) reports these values for diagnosis against benign cartilaginous lesions, with 95% intervals 86–97% and 82–93%. Performance for finding distant disease remains unknown here. [Perry](https://pmc.ncbi.nlm.nih.gov/articles/PMC11551805/) documents a PET-detected pancreatic metastasis confirmed by biopsy. A single observation cannot supply test accuracy. |

The [WHO contents](https://publications.iarc.who.int/download/ToC_STB5.pdf) list extraskeletal myxoid and mesenchymal chondrosarcoma separately on pp303 and 385. The biphasic cartilage and small-cell description on p8 matches the mesenchymal description in Perry. Genetic alternatives matter too. A [reported EMC translocation](https://pubmed.ncbi.nlm.nih.gov/22740963/) supports the chromosome 9 and 17 pairing. The scope concern persists. [Kalhor](https://pubmed.ncbi.nlm.nih.gov/21496864/) describes four surgical cases including a postoperative death 45 days after diagnosis in a myxoid case. Yasin Table 1 assigns both women to hyaline histology, making their selective inclusion here plausible. No inference of mortality suppression follows. [Jiang](https://pubmed.ncbi.nlm.nih.gov/27747033/) uses myxoid terminology without establishing molecular EMC.

The [ivosidenib trial](https://clinicaltrials.gov/study/NCT02073994) and its [initial report](https://pubmed.ncbi.nlm.nih.gov/32208957/) and [longer follow-up](https://pubmed.ncbi.nlm.nih.gov/40100120/) share patients. The 3/13 response result belongs to conventional IDH1-mutant chondrosarcoma. It cannot establish drug activity in EMC.

## Verification and remaining work

[Coverage](coverage.csv) maps each section and panel. [Checks](checks.csv) includes agreements, sensitivities and unresolved questions. [Reference map](passages.csv) identifies 18 article-level comparisons, 26 abstracts, 11 index records, one contents list and one citation only. This documents access depth for comparisons within this review. Each underlying paper needs its own audit decision.

[Receipts](sources.json) preserve original retrieval times, failures and cached hashes. Crossref update searches returned zero for the index and refs 3, 12, 25, 34 and 49. Searches for refs 15 and 51 were rate limited. PubMed linked citations, OpenAlex, OpenCitations and Semantic Scholar returned no citing leads for the index in the recorded responses. Crossref returned seven linked review-process items including an author response. Content access failed. Neither a public correction nor downstream uptake of these specific claims was established.

Run `python -B check.py` here for the offline [row reconstruction](rows.csv). Add a path to the receipt-keyed public cache to verify hashes, parse source XML and regenerate the row fields. Append `--pdf` with PyMuPDF installed to verify selected original pages too. Binary flags mark printed mentions only. The first and maximum dimensions use the initial lesion before recurrence text, treating the greater-than bound as its threshold for sensitivity only.

**Next step.** Have an independent reader reconstruct Table 2 with a separate event date, event type, last assessment and time origin for each operation. Prioritize the original Kalhor and Shah texts, Sun's recurrence field and the underlying selection rule. Keep the two 21s unverified pending that work.
