---
id: DOC-EMC-TRANSFER-EWS-20261217
title: What does a complete loss label mean for EMC?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Separate a background disease mention, general EMC evidence and pooled sarcoma findings.
scope: One laboratory report and two versions of one clinical and pathology review.
audience: [external reviewers, maintainers]
---

# What does a complete loss label mean for EMC?

**People with EMC can have tumors that retain INI1 protein.** A row under “Complete loss” in Parker's [first](https://pmc-oa-opendata.s3.amazonaws.com/PMC7968524.1/PMC7968524.1.pdf#page=2) and [revised](https://pmc-oa-opendata.s3.amazonaws.com/PMC7968524.2/PMC7968524.2.pdf#page=2) reviews could be read too broadly. The five-year survival estimate comes from general EMC reports. Survival specifically after confirmed loss remains unknown here. Two separate problems with counting in the same reviews concern other or mixed sarcomas. Neither supplies an EMC treatment estimate.

## Entry and versions

[Screen 108](../../2026-12-16-emc-landmarks/screen/decisions.csv) asked which disease was actually studied. [Ng et al.](https://link.springer.com/content/pdf/10.1007/s13238-010-0114-y.pdf) split EWS/TEC across the columns of p927 in a background list. The broad chondrosarcoma label has a genuine [historical EMC connection](https://pubmed.ncbi.nlm.nih.gov/9037350/), also consistent with [a comparison with skeletal tumors](https://pubmed.ncbi.nlm.nih.gov/9060841/). But the authors identify EWS/ATF1 with clear cell sarcoma. The abstract, Figures 1–4, Table 1 and results concern that context and related experimental models. No EMC-specific material or evidence was identified in the eight pages. Exclude even with nonclinical work in scope. Retain the two eligibility comparisons outside any tally of eligible findings.

Parker et al. provide actual EMC claims on pp2–3. Keep both versions eligible and partial. The [June 2020 article](https://doi.org/10.12688/f1000research.24808.1) and [December revision](https://doi.org/10.12688/f1000research.24808.2) count as one review for linked issues. Crossref labels the change a new version. The open review includes editorial suggestions. Reference 139, a duplicate of 127 in v1, is absent in v2. The bibliography drops from 141 to 140 entries. Only two non-EMC rows in Table 1 change wording or spacing. The three other table bodies agree cell by cell after whitespace normalization. Both preserve the findings below. No research figures or supplements identified in PMC's eight article files across the two versions. No Crossref reverse updates returned for the laboratory paper, v2 or references 25, 107 and 135 at retrieval. This cannot rule out notices elsewhere.

## The disease-specific evidence

* **Source of the survival estimate.** Table 1 row 8 sits within the 11-row complete loss label. [Paoluzzi, reference 25](https://pmc.ncbi.nlm.nih.gov/articles/PMC6280406/) supports under 3% of soft tissue sarcomas, median age 50 and male predominance. The cited survival range is 82–90%, compared with Parker's 80–90%. Rounding is plausible. The two endpoints agree with [82%](https://pubmed.ncbi.nlm.nih.gov/18951519/) and [90%](https://pubmed.ncbi.nlm.nih.gov/10366145/) in broader historical cohorts. No survival analysis by INI1 status is identified. Use this as a check on attribution, without adding another cohort or pooling survival.
* **Challenge to the strongest reading.** The Epidemiology paragraph can refer to rare examples. [Kohashi](https://pubmed.ncbi.nlm.nih.gov/18580682/) reports four tumors without expression among 24 labeled EMC in a 93-tumor series. Three had rhabdoid features, two had reported gene changes, and major fusion transcripts went undetected in the four. A [later intracranial case](https://pmc.ncbi.nlm.nih.gov/articles/PMC12750061/) also reports loss and explicitly lacks NR4A3 testing. Keep the diagnoses as reported and the molecular uncertainty visible.
* **Counterexamples.** [Results and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC4015728/) report retention in all five tested fusion-positive cases from a 26-case series. Results specify four with rhabdoid features. Discussion uses broader language. Other evidence includes [7/7 positive](https://pubmed.ncbi.nlm.nih.gov/26791550/), [16/16 retained](https://doi.org/10.4172/2157-2518.1000280), a [variant fusion](https://pubmed.ncbi.nlm.nih.gov/34124809/), a [pediatric case](https://pubmed.ncbi.nlm.nih.gov/40704268/) and a [Chinese series](https://pubmed.ncbi.nlm.nih.gov/41644428/) describing retained expression without a clear tested denominator in its abstract. A [separate review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7993547/) also leaves the relationship to fusion status open. Do not pool overlapping or differently defined samples. A gene change and loss of detectable protein are different observations.

## Two checks outside an EMC-specific estimate

**One adult represented twice.** The Challenges section and Table 3 on pp3 and 5 give 25 cases from 18 reports. Their row summaries reproduce. [Sigauke, reference 107](https://www.nature.com/articles/3800581.pdf#page=2), Methods p718, Table 3 p720 and Discussion p723 establish that primary and metastatic epithelioid sarcoma specimens form two pairs in two people. Only one pair is adult. Parker numbers its sites as two cases. Separate specimens are legitimate observations, but counting both weights one person twice in patient demographics.

| Counting rule | Entries | Median age | Male | Head or neck |
|---|---:|---:|---:|---:|
| Printed rows | 25 | 36 | 14/25 (56%) | 6/25 (24%) |
| Collapse the adult pair only | 24 | 38.5 | 13/24 (54.2%) | 6/24 (25%) |

This sensitivity calculation retains oral as head or neck and leaves other sites unchanged. It cannot establish 24 distinct eligible adults. Table 3 specifies greater than 18 but includes an age of 18. Table 2 excludes under 18. Completed years may conceal exact age. [Reference 95](https://doi.org/10.4103/ASJO.ASJO_113_16) could only be checked through metadata and an abstract. Publisher paths returned an interstitial. The 450 cases on p3 reproduce from the two excluded blocks on p4. Reason 3, missing documentation, applies to 28 of 39 reports including joint reasons and to 168 of 450 entries. The statement about most **reports** holds. An overall unique screened denominator cannot be recovered.

**Stable disease changes the response numerator.** [Table 4 p6](https://pmc-oa-opendata.s3.amazonaws.com/PMC7968524.2/PMC7968524.2.pdf#page=6) gives 58.6% overall response for gemcitabine and docetaxel. [GeDDiS, reference 135, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5622179/) defines objective response as complete plus partial. Zero complete plus 25 partial among 128 randomized gives 19.5%, printed as 20%. Removing all 26 unevaluable gives 24.5%. Including 50 stable yields 75/128 or 58.6%. The numerical match does not establish the authors' calculation. Retain 23.7 and 67.3 weeks as the primary survival medians. No single weeks-to-months factor reproduces both review values even allowing one-decimal rounding. The [previous trial audit](../../2026-12-16-emc-safety/geddis/checks.csv) resolved eligibility versus central reclassification and confirmed Table 2 against the registry. One participant was reclassified as EMC. The response is pooled. This check concerns later reporting of a correct primary numerator.

[Treatment rows](treatments.csv) compare all 12 entries against cited PubMed abstracts and available full reports. They do not establish approval. In particular [Tap](https://pmc.ncbi.nlm.nih.gov/articles/PMC5647653/) gives the cited phase 2 point estimates. Its independent response interval in PMC excludes its estimate. The [erratum](https://pubmed.ncbi.nlm.nih.gov/27507758/) has no detail there. Full notice and Table S3 still needed. Do not infer what the notice addressed. [ANNOUNCE](https://pubmed.ncbi.nlm.nih.gov/32259228/) failed to confirm the overall survival advantage. [EMA](https://www.ema.europa.eu/en/medicines/human/EPAR/lartruvo) records withdrawal in July 2019. The drug binds PDGFR alpha. The initial tissue assay also detected beta.

## Citation tracing and verification

OpenAlex returned 40 citing records for the combined review record and three for Ng, against PubMed links of 24 and two respectively. The OpenAlex Ng record displayed four citations, one more than the results retrieved. No counts were summed. Search of 24 available PMC bodies among 34 PubMed records for disease names, identifiers or 58.6% produced [five passages](passages.csv). [One](https://pmc.ncbi.nlm.nih.gov/articles/PMC11741094/) expressly cites Parker for a qualified list. Another reports zero gene alterations among [15 sequenced cases](https://pmc.ncbi.nlm.nih.gov/articles/PMC9712236/) excluded from that series. No demonstrated repetition of 58.6% in these passages. Other phrasing, inaccessible text, image tables and additional languages remain open.

Run `python -B check.py` here for the arithmetic and register checks. With the receipt-keyed files and pdftotext, run `python -B check.py /workspace/scratch/emc-1217-0027/ews/raw` for hashes, PDF locations, XML counts, version comparisons and the downstream search. [Receipts](sources.json) include failed access attempts. [Coverage](coverage.csv) records gaps. [Comparisons](checks.csv) distinguish secondary evidence from mixed context. These are AI checks with human verification pending.

Next, independently trace the row 8 survival denominator and the Table 4 numerator. Verify all remaining Table 3 patient links and age boundaries, then obtain reference 112 Table S3 and its correction. Leave both versions partial pending these and remaining non-EMC rows, sections, references and treatment cells.
