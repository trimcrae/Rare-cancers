---
id: DOC-EMC-IBRAHIM-CITING
title: How much of the pediatric lung history survived in later citations?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Separate the evidence about the lung lesion from a local response, a likely repeat report and an ambiguous reference.
scope: Reports citing the 2014 Ibrahim case and selected pediatric histories they cite.
audience: [external reviewers, maintainers]
---

# A lung metastasis followed by surgery and remission

**The citation preserved the report of lung spread but left out the reported remission.** [Al Khader et al., 2019, p. 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC6485760.1/PMC6485760.1.pdf#page=3) correctly report that lung spread was identified five months after excision in the Ibrahim case. Their discussion of poor pediatric prognosis ends that history there. The [original report, pp. 423–425](https://web.archive.org/web/20170810035222id_/http://www.josonline.org/pdf/v22i3p423.pdf) describes one course of chemotherapy, lung surgery, pathology consistent with metastasis, eight more courses and remission on imaging at two-year follow-up. Even the original table omits lung surgery from its treatment column. Using only the later account would miss the remission. Using only the original table could misattribute it to chemotherapy. Neither source provides lung measurements bounding the first course. The two-year statement cannot be converted to time from lung surgery.

Al Khader's own patient had a small, slow-growing leg tumor. The authors preferred a diagnosis of extraskeletal myxoid chondrosarcoma (EMC), with no NR4A3 testing, and report six months of complete remission following excision. They mention radiotherapy as a possibility. There is no lung assessment showing response. The statement comparing the indolent course only to Boyd may refer to behavior over time. Do not interpret it as evidence that only those two patients experienced remission. The earlier compilation of selected cases provides no population estimate of pediatric prognosis.

## Two different e50 records

A citation common to the two papers provides a test of retrieving evidence from an ambiguous number.

- The [Ibrahim reference list, item 10](https://api.crossref.org/works/10.1177/230949901402200331) and [Al Khader item 17](https://api.crossref.org/works/10.1097/MD.0000000000015207) both identify the [January 2011 case abstract](https://doi.org/10.1016/j.tripleo.2010.09.050), volume 111, issue 1, e50. [Another record](https://doi.org/10.1016/j.tripleo.2010.07.059) has the identical title in December 2010, volume 110, e24. Neither Crossref record supplies authors. OpenCitations returns Ibrahim and Al Khader for the January record and neither for the December record. Both complete texts remain unavailable here. Patient identity cannot be settled from titles.
- [Archived Al Khader XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC6485760.1/PMC6485760.1.xml) appends the bare digits 21310350 to e50 in reference 17. The [corresponding PubMed record](https://pubmed.ncbi.nlm.nih.gov/21310350/) describes a dental experiment beginning on e50 in the same journal and volume, **issue 3**. The digits have no identifier tag. They are absent from the printed PDF and PubMed reference list. The PubMed cited-by search for that dental article did not return Al Khader. Treat the suffix as an extraction hazard. There is no basis to attribute a mistaken citation to the authors or to claim PubMed links these papers.

## Where the later case places the spread

[Ibrahim, p. 425](https://web.archive.org/web/20170810035222id_/http://www.josonline.org/pdf/v22i3p423.pdf#page=3) describes a 13-year-old boy with a painless diffuse right parotid mass, excision, radiation and death after one year. [Romañach et al., 2017, pp. e825–827](https://pmc-oa-opendata.s3.amazonaws.com/PMC5474342.1/PMC5474342.1.pdf) share four surnames with Ibrahim reference 10, plus the age, sex, region, presentation, treatment and outcome. Treat as probable overlap pending original abstract inspection. The later account places the center of the tumor in the right masticator space with extension into the parotid. There was no regional or distant spread detected at presentation. A surgical margin was involved, radiation followed, and the reported death one year after diagnosis was due to **locoregional spread to the skull base**. The diagnosis rests on pathology and staining. No patient-specific fusion result was found. This case supplies no pulmonary endpoint.

The 2017 paper's Table 1 has 33 earlier cases and this patient as row 34. Four earlier pediatric entries require care.

| Table 1 | Primary evidence checked | Interpretation |
|---|---|---|
| 2, age 16, nasal | [Tsuneyoshi abstract](https://pubmed.ncbi.nlm.nih.gov/7270148/) covers ages 16–69 | The five-month death is a table observation here. Site of subsequent spread cannot be assigned from the abstract. |
| 17, age 17, intracranial | [González-Lois abstract](https://pubmed.ncbi.nlm.nih.gov/12181708/) | Second local recurrence described. No pulmonary measurement. |
| 23, age 8, maxilla | [Jörg abstract](https://pubmed.ncbi.nlm.nih.gov/16007428/) | Described as highly differentiated myxoid chondrosarcoma of the maxilla. Extraskeletal origin remains uncertain. |
| 27, age 10, sinonasal | [Kim full report, Case Report](https://pmc.ncbi.nlm.nih.gov/articles/PMC2626806/) | The table lists follow-up as unreported. In the original, residual **local** tumor decreased in size and enhancement after subtotal resection and radiation. No numerical change or duration is given. Molecular testing was unavailable. Retain the original diagnosis of myxoid chondrosarcoma with uncertain EMC attribution. |

## Forward search and limitations

On 14 December 2026, Semantic Scholar returned nine candidate citing papers. All four PubMed links were among them. Seven OpenCitations links represented six papers after matching identifiers, including two for the same Ankara series. Crossref counted seven and OpenAlex eight. Counts need not agree across services. OpenAlex listing requests were rate limited and Europe PMC failed to return a usable list. This is an incomplete AI-assisted review.

- **Four full reports evaluated.** In addition to Al Khader, the [adult thigh report](https://pmc.ncbi.nlm.nih.gov/articles/PMC5105269/), [Ankara cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC10387953/) and [vulvar report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9831112/) cite Ibrahim for disease background or morphology. None supplied a later lung measurement for this child.
- **Four abstracts and deposited references evaluated, full texts pending.** A [7-year-old with localized disease](https://pubmed.ncbi.nlm.nih.gov/30776935/) improved symptomatically after surgery. A [Chinese series of 40](https://pubmed.ncbi.nlm.nih.gov/27402218/) included one adolescent without an assignable course in the abstract. Two 2026 reviews cover [round cell tumors](https://pubmed.ncbi.nlm.nih.gov/41930936/) and [chondroid tumors](https://pubmed.ncbi.nlm.nih.gov/42858505/). Their abstracts contain no relevant linked lung response. The ninth [Jackson report](https://www.semanticscholar.org/paper/65a31e7b15f163063c855b46f2d4f24208bd5427) was available only as Semantic Scholar metadata and context snippets. Its listed PDF returned generic HTML. The citation remains unverified.
- **Next step.** Obtain both earlier e-page abstracts and check bylines, tumor site and timing against the 2017 report before counting cases. Prioritize the full Chinese series for the adolescent's site and therapy. The findings support checking original treatment narratives and matching citations on title and issue. No quantitative treatment or prognosis claim follows.

Run `python -B check.py` for the saved identifier comparison or `python -B check.py DIRECTORY` for byte, XML and PDF checks using Poppler and the files named by [source keys](sources.json). Original responses are outside the repository. Live search results may change. Human verification is pending.
