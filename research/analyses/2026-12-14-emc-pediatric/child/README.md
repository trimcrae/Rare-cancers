---
id: DOC-EMC-PEDIATRIC-NODULE
title: A resected lung metastasis and diagnostic uncertainty in pediatric EMC
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Separate a verified site of spread from drug response and molecular diagnosis.
scope: Selected childhood reports, an adolescent in a mixed-age series and diagnostic comparators.
audience: [external reviewers, maintainers]
---

# What does the excised lung nodule tell us?

**A 2025 report adds direct evidence of a lung metastasis in a child diagnosed with extraskeletal myxoid chondrosarcoma (EMC).** It cannot measure lung response to chemotherapy. There are three separate judgments here.

- **Site.** [Andrade Rojas et al., p. 4, Figure 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC12285907.1/PMC12285907.1.pdf#page=4) show a right upper lobe nodule on staging CT and report metastasis on microscopy after excision. The 9 mm measurement describes the excised lesion. It is unsafe to treat that value as a baseline scan measurement.
- **Timing.** The report describes removal before the account of chemotherapy and radiation. Exact dates of the first course and lung operation are missing. The recurrence 16 months after treatment was **local**. Follow-up was subsequently lost. Neither a pair of lung measurements nor a duration of pulmonary control can be extracted.
- **Subtype.** The [Case presentation and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC12285907/) describe a 12-year-old with a right thigh primary, rhabdoid features, retained INI1 staining and ultrastructural investigation. The authors explicitly state that NR4A3 rearrangement was never tested. Retain their diagnosis with this caveat. The histology of the lung deposit supports spread from the primary without independently resolving the tumor type.

The clinical histories differ substantially from [Ibrahim et al., pp. 423–425](https://web.archive.org/web/20170810035222id_/http://www.josonline.org/pdf/v22i3p423.pdf). That report describes a nine-year-old, a lung mass detected after amputation, and a chemotherapy course before lung surgery. Do not merge the two histories or count either as a measured lung response.

## An inconsistent entry and why the diagnostic qualifiers matter

The Ibrahim table, p. 425, codes Boyd as **M/15**. Its own reference 11 on p. 426 says “adolescent female.” [Boyd's original title and abstract](https://pubmed.ncbi.nlm.nih.gov/22804337/) describe a 15-year-old female with a thigh tumor. [Crossref](https://api.crossref.org/works/10.1111/j.1600-0560.2012.01943.x) corroborates the title. Match these records by reference, despite the sex discrepancy. The title calls this a translocation-negative cellular tumor. The methods and range of rearrangements excluded remain unverified. Wiley's PDF returned 403.

[Al Khader et al., Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC6485760/) describe Boyd as negative and their own 11-year-old's leg lesion as untested. Their six-month remission followed excision. Neither the later review nor a negative result for one fusion can adjudicate all historical cases. Other reports illustrate the limits.

| Source | Implication |
|---|---|
| [Hachitanda et al.](https://pubmed.ncbi.nlm.nih.gov/2835146/) | Both boys, ages four and one, had histologic and ultrastructural findings the authors regarded as different from adult EMC. No fusion reported in the abstract. Reuse the two reports of patients in Ibrahim as the same two cases. |
| [Seven-year-old with paraspinal disease](https://pubmed.ncbi.nlm.nih.gov/30776935/) | The abstract describes localized disease with an EWSR1 translocation. No NR4A3 partner specified. Publisher access failed. |
| [Neonatal high-grade sarcoma](https://pubmed.ncbi.nlm.nih.gov/18235511/) | A chromosome pattern was suggestive of EMC. Retain the authors' uncertainty. Intrathoracic masses alone cannot establish pulmonary metastases of EMC. |
| [Shao et al., 40 cases](https://pubmed.ncbi.nlm.nih.gov/27402218/) | One adolescent. The abstract gives EWSR1 findings in 12 of 14 tumors tested, with no linkage to the adolescent's tumor or outcome. Full text unavailable through the attempted route. |
| [Intracranial case](https://pmc.ncbi.nlm.nih.gov/articles/PMC12750061/) and [three previously studied intracranial mimics](https://pubmed.ncbi.nlm.nih.gov/29924341/) | The 17-year-old was untested. All three comparator tumors lacked NR4A3 rearrangement. One had EWSR1–CREB1 and two had loss of INI1 staining. These findings cannot reclassify the teenager. |

### Checking alternative explanations

[Tables 2 and 4 of a comparison of myoepithelial carcinoma and cellular EMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3371325/) have three people under 18, all in the comparator group. Case 6 has an EWSR1 rearrangement without an NR4A3 rearrangement. Case 8, age 17, had lung spread. Neither is an EMC case. All five EMC cases were adults. [An Ewing tumor with EMC-like areas](https://pubmed.ncbi.nlm.nih.gov/31933786/) had an EWS–FLI1 fusion. [A separate adult case](https://pmc.ncbi.nlm.nih.gov/articles/PMC9033707/) initially called EMC was reassessed after a BCOR fusion was found. These examples illustrate potential errors in relying on keywords or on one gene.

Conversely, a rhabdoid appearance is compatible with genetically supported EMC. In [Agaram et al., Results and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4015728/), five of ten tumors with variant NR4A3 fusions had plasmacytoid or rhabdoid morphology. All 26 patients were adults aged 33–81. The finding cannot establish a child's fusion status. Even a negative NR4A3 test needs context, as illustrated by the [adult NR4A2 case](https://pmc.ncbi.nlm.nih.gov/articles/PMC10855420/) already captured in the trial review.

## Coverage and next check

On 14 December 2026 a PubMed title and abstract search for the disease with child, infant, pediatric, adolescent and related terms returned 24 records. The [screen](screen.csv) covers all 24. E means evaluated at the stated level, usually abstract, U unsuitable for a pediatric pulmonary outcome, P pending full assessment and A unavailable beyond citation. A broader Europe PMC query for myxoid chondrosarcoma yielded 33 records with 23 shared. The ten additional records included a [young adult study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11816224/) with minimum age 18.5 at diagnosis, a historical essay, unrelated tumors and head and neck reports lacking a clear extraskeletal assignment in their abstracts. Full adjudication of those ambiguous sites remains pending.

[Receipts](sources.json) retain the searches, additional candidate lists, public links, hashes and failures. The broader diagnostic searches are discovery lists only. No complete pediatric denominator, systematic molecular review or comparative prognosis follows. Next obtain the full Shao table to check the adolescent's age, site, treatment, EWSR1 test and possible overlap with individual reports. Retrieve Boyd's test methods before treating a reported negative result as definitive. No diagnosis was changed by this AI-assisted reading. Independent clinical and pathology review is pending.

Run `python check.py` to check stored search and citation data. Add a directory of original files named by receipt key to verify the XML, abstracts, comparator tables and both PDFs with PyMuPDF. Raw responses are outside the repository. Live metadata and availability can change.
