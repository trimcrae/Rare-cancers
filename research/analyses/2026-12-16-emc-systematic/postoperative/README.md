---
id: DOC-EMC-LAI-POSTOPERATIVE
title: What treatment did Lai and colleagues document after surgery?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate patient care, diagnostic uncertainty, survival citations and an archive conversion discrepancy.
scope: The 2025 buttock case and public sources bearing directly on selected claims.
audience: [external reviewers, maintainers]
---

# Record radiation after surgery and leave chemotherapy uncertain

[Lai et al.](https://doi.org/10.12659/AJCR.947135) describe a man who underwent surgery for a large buttock tumor. The [journal-formatted PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC12376927.1/PMC12376927.1.pdf) records a course of local radiotherapy after wound healing and no reported recurrence during five years of follow-up. There is no patient-specific chemotherapy course to extract. Neither the causal effect of treatment nor the diagnosis of extraskeletal myxoid chondrosarcoma (EMC) can be established from this account.

This case was already flagged in the [December 14 evaluation](../../2026-12-14-emc-japan/asian/README.md). It resurfaced in both the PubMed retrieval and a targeted check of citations to an Ankara series. Count this as one report. New checks identify a unit lost in electronic text and trace six survival percentages to two other original series.

## What the versions establish

| Question | Checks against the [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376927/) and PDF | How to use it |
|---|---|---|
| Was chemotherapy given? | Page 1 case summary, p. 3 clinical account and p. 6 Discussion specify radiotherapy. The Introduction on p. 2 attributes the outcome to surgery and chemotherapy. The abstract conclusion and p. 7 conclusion emphasize chemotherapy. | A general recommendation could explain the conclusions but leaves the Introduction unexplained. Both treatments could have been given. The [PubMed abstract](https://pubmed.ncbi.nlm.nih.gov/40831041/) also contains both labels. A treatment timeline with modality, drugs or dose and dates could settle this. |
| Was this EMC? | Title includes “myxoid.” The p. 3 final diagnosis is common type extraosseous chondrosarcoma. Page 6 explicitly says genetic testing was omitted because of cost. | The word could be descriptive. Retain the competing labels and seek pathology review. The general discussion of NR4A3 supplies no individual test result. Keep out of a molecularly confirmed series. |
| How old was the patient? | Patient box on p. 1 says 65. The abstract on that page and presentation on p. 2 say 67. | No distinct age reference dates are given. A repeated value cannot adjudicate the discrepancy. |
| Did the tumor measures conflict? | The examination on p. 2 describes an external base of about 45 by 35 cm. The excised specimen on p. 3 measures about 40 by 31 by 14 cm. | The 40 cm summary agrees with the specimen. Different measurements are a sufficient explanation. |

**An electronic text defect.** On p. 2, the PDF text gives a white blood cell count of **9.1 × 10⁹/L**. The exponent is absent in the corresponding PMC HTML, [PMC XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC12376927.1/PMC12376927.1.xml), [PMC plain text](https://pmc-oa-opendata.s3.amazonaws.com/PMC12376927.1/PMC12376927.1.txt) and [Europe PMC XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12376927/fullTextXML). These versions share content. Classify the mismatch once as a retrieval problem and exclude it from totals of errors in papers. Use the PDF unit for extraction. No underlying laboratory record was checked. The discrepancy illustrates why automated extraction needs a version check even when several formats agree.

## A better source for the survival numbers

The Discussion on p. 7 attributes three survival ranges to one series, [reference 23](https://pubmed.ncbi.nlm.nih.gov/11153986/). The [archived Results](https://web.archive.org/web/20231205072048/https://journals.lww.com/clinorthop/fulltext/2001/01000/extraskeletal_myxoid_chondrosarcoma.25.aspx) report five- and ten-year survival in the 13 people initially presenting with localized disease. Even the ten-year value falls outside the cited range.

| Source | 5 years | 10 years | 15 years |
|---|---:|---:|---:|
| Lai, Discussion | 82–90% | 65–70% | 58–60% |
| McGrory, Results, initially localized | 87% | 63% | Unverified |
| [Drilon, Results text](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/), 86 patients | 82% | 65% | 58% |
| [Meis-Kindblom, abstract](https://pubmed.ncbi.nlm.nih.gov/10366145/), 117 cases, 99 followed | 90% | 70% | 60% |

**Subsequent check on December 16.** The lower bounds match Drilon’s text. The [archived Figure 2D appears lower at 15 years](../../2026-12-16-emc-combination/courses/README.md). The ten-year point is sensitive to a nearby step. Verify both before reuse.

**Suggested correction.** Give the two earlier series separately with their own sources. [An earlier paper, references 3 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/), explicitly cites both for these ranges. [Another prior case report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9330136/) also reports the ranges. This supports a mismatch in citation and population. It cannot establish how the wording arose. The ranges have no pooled interpretation, and cannot serve as a prognosis for this patient. The [1999 report's survival population and time origin remain uncertain](../../2026-12-14-emc-series/meis/README.md), and [the McGrory graphs remain unavailable](../../2026-12-14-emc-series/rounded/README.md). Even a further estimate in a graph would leave the published ten-year mismatch for the localized group.

## Coverage and decision

[Checks](checks.csv) and [receipts](sources.json) distinguish the patient record, background claims and later use. Original PDF, XML, HTML, plain text, abstract, reference 23 and survival sources evaluated at the levels above. The [Ankara reference 20 check](../../2026-12-14-emc-japan/pathology/README.md) was reused and the absence of agent names checked again. The paper mentions antiangiogenic drugs generally. It cannot verify the drug-specific claim.

On December 16, PubMed links, Crossref update data and a Europe PMC title-notice search showed no linked correction. No PMC supplement was identified. Direct publisher requests returned HTTP 403. Cached journal PDF and public text versions permit comparison, but later updates could be missed. Europe PMC, PubMed and OpenCitations returned no citing record through the routes checked. Semantic Scholar and OpenAlex both identified a [2026 review](https://pubmed.ncbi.nlm.nih.gov/42858505/), confirmed by its [Crossref reference key ending bib0096](https://api.crossref.org/works/10.1016/j.semdp.2026.151061). The publisher route failed. The abstract cannot establish what the citation supports.

**Shelve the standalone paper** on this case. Retain the checked statements for the wider review. Pending work includes retrieving the citing passage, checking the largest-tumor claim against references 6–11 and the broader literature, and completing review of other background statements. Human clinical and pathology adjudication remains necessary. This AI check cannot settle the treatment history or authorize a change to a diagnosis.

Run `python -B check.py` offline or `python -B check.py DIRECTORY` with lxml, PyMuPDF and the named public files. Original downloads remain outside the repository.
