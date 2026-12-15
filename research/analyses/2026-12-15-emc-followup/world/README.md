---
id: DOC-EMC-SUNITINIB-CORK
title: Local growth on sunitinib preceded the first reported lung nodules
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Determine which scans and treatments can be linked in individual EMC reports.
scope: Selected reports beyond the Italian series, Cleveland and Michigan.
audience: [external reviewers, maintainers]
---

# Which tumor grew on sunitinib?

**A molecularly confirmed EMC grew locally during six months of sunitinib. The first suspicious lung nodules appeared much later.** This adds an unfavorable local outcome to the [previous account of lung regression](../../2026-12-14-emc-mie/regression/README.md). The additional reports reviewed here supply no verified change in lung metastases on sunitinib alone.

[Carroll et al., Case description and Image 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12660641/) report an NR4A3 rearrangement. A March 2016 MRI showed a 2.5 cm recurrence in the left perineum. The only first-line drug named is sunitinib. After six months, MRI showed a mass of approximately 4.1 cm there. The authors called this local progression. The earlier resected primary cannot serve as a second baseline measurement of this recurrence. The exact start date, pretreatment growth rate and formal overall response are unavailable.

By November 2017, after another treatment, CT still showed no distant disease. New suspicious lung nodules appeared in May 2018 during trabectedin. They were described as stable in August, enlarging by August 2019 and resolved by May 2020 after surgery to reduce the pelvic tumor. The [timeline](cork.csv) separates these observations. Neither the later disappearance of the nodules nor its cause can be assigned to the earlier drug.

## What can be linked in other reports?

- [D’Alessandro et al., section 3.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11816224/) link EWSR1–NR4A3 EMC to targeted treatment and lung surgery. [Figure 1, patient 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11816224.1/cancers-17-00442-g001.jpg) shows three treatment markers and two operations. The legend groups targeted and immune drugs together. Neither the two sunitinib recipients among five patients nor their regimens are identified on that row. The absence of a progression symbol cannot establish stable lung lesions. A PubMed author and disease search returned the same report. The two citing records in PubMed concern [survivorship](https://pubmed.ncbi.nlm.nih.gov/42929982/) and [psychosocial outcomes](https://pubmed.ncbi.nlm.nih.gov/42412037/).
- [Bishop et al., Methods and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) report one first-line sunitinib course and lung involvement in 12 of 13 distant recurrences. The remaining bone recurrence means the one recipient could fall in either group. [George et al., Tables 1–4](https://europepmc.org/articles/PMC2716937?pdf=render) place one assessable EMC in group B. Other diagnoses account for the sole objective response and all four group B cases with stable disease at 16 weeks. The earlier outcome and individual lung changes remain unresolved.
- A separate AI check of the Ohio State article in HTML and PDF confirmed the [diagnosis and drug linkage problem](../switch/README.md). The [massive lung metastases report](https://pmc.ncbi.nlm.nih.gov/articles/PMC6280406/) discusses other investigators' sunitinib experience. The [Portuguese treatment options](https://pmc.ncbi.nlm.nih.gov/articles/PMC9693140/) and [nivolumab combination](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) provide no additional single-agent outcome.

## Search limits and checks

The [plan](plan.txt) preceded a 15 December 2026 search. [Search URLs and source receipts](sources.json) preserve aliases, limits, dates, failures and hashes. PMC returned 197 records. Of 122 Europe PMC hits, 119 had PMC identifiers, adding four. [Machine screening](screen.csv) of the 201 distinct identifiers used XML, article HTML or PDF text. Both term groups appeared in 150. These flags include unrelated mentions. Blank review labels indicate no recorded individual adjudication. PubMed returned five records. Crossref title searches covered English and six other languages with selective follow-up. Some DOI routes failed, including the Spanish and one Brazilian report. OpenAlex was rate limited.

The [Japanese report, pp. 26–27](https://www.jstage.jst.go.jp/article/nishiseisai/69/1/69_26/_pdf/-char/ja) names other drugs. A [Brazilian report](https://sistemas.uft.edu.br/periodicos/index.php/patologia/article/download/15028/21227) describes suspicious pulmonary nodules. Neither it nor the [French-language case](https://doi.org/10.11604/pamj.2015.20.360.6384) gives a sunitinib course. Text extraction even missed the EMC wording in [meeting poster P-2367, printed p. 1297](https://pmc-oa-opendata.s3.amazonaws.com/PMC12772631.1/PMC12772631.1.pdf#page=1380). Visual inspection showed a 12-case prognosis analysis without a drug outcome.

Run `python -B check.py` for offline consistency or `python -B check.py ../raw` with the original cache, lxml and pdftotext to verify hashes, regenerate flags and test source passages. Figure reading and translation were AI-assisted. Human verification remains open. Search limits, incomplete regimen detail and possible overlap preclude a pooled count. Prioritize a public patient-level treatment key for the Cincinnati series with dated scans around the lung operation.
