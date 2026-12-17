---
id: DOC-EMC-GUIDANCE-MORPHOLOGY-20261217
title: Which drug, which diagnosis and how many changes?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Compare treatment labels, diagnoses and reported findings with case evidence, tables and linked materials.
scope: Nine case reports plus the outstanding supplement for one series.
audience: [external reviewers, maintainers]
---

# Which drug, which diagnosis and how many changes?

A treatment index built from these papers could put the wrong drug in a class, pool different sarcomas or count changes in the same gene as one event. The [correction table](checks.csv) preserves the positive findings, reader guidance and limits alongside the discrepancies. These are AI assessments of public reports. No author or editor confirmation is implied. Each still needs independent human verification.

## Two changes that matter to treatment searches

- In the [axillary case](https://pmc.ncbi.nlm.nih.gov/articles/PMC5351361/) the paragraph beginning “Initial computed tomography” calls PF-02341066 a CDK inhibitor. The [original drug report](https://pubmed.ncbi.nlm.nih.gov/21812414/) identifies this code as crizotinib, a MET and ALK inhibitor. The [registry title](https://clinicaltrials.gov/study/NCT00585195) also specifies MET. If the code is accurate, correct the drug class. This link establishes neither this patient's enrollment nor which drug was actually dispensed. The report cannot establish failure of CDK inhibition. Figures 1–3 illustrate bilateral pulmonary disease. Reported symptomatic improvement and slower growth on vorinostat have no paired lesion measurements here.
- The [pediatric thigh case](https://pmc.ncbi.nlm.nih.gov/articles/PMC12285907/) places EMC in the Ewing family in the first paragraph. Its cited [reference 3](https://pubmed.ncbi.nlm.nih.gov/28383167/) describes shared use of a gene partner. [WHO classification review Tables XI and XII](https://pmc.ncbi.nlm.nih.gov/articles/PMC8167394/) separate these entities, as does the [NCI childhood sarcoma summary](https://www.cancer.gov/types/soft-tissue-sarcoma/hp/child-soft-tissue-treatment-pdq). Keep the diagnoses separate. This child had a histologically reported lung metastasis removed and later a local relapse. NR4A3 status was explicitly untested. A second radiation course was planned before follow-up was lost. There is no measured drug response in the lung.

## Counting changes within one person

In the [genome report](https://pmc.ncbi.nlm.nih.gov/articles/PMC11285543/), Figure 2 and the [study record](https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs003305.v1.p1) place lung surgery 1.11 years and pelvic surgery 2.81 years after initial diagnosis. The figure already shows evidence of local recurrence at 2.21 years. Discussion mentions it at 2.70 years. These are compatible if the later description does not imply first onset. Different disease sites and times are intertwined.

|Count from Supplementary Table S1|Primary|Lung|Pelvis|
|---|---:|---:|---:|
|Rows with sample labels|12|11|27|
|Missense changes|11|10|16|
|Distinct genes|12|10|25|
|Genes found only at this site|6|3|24|
|Distinct changes found only at this site|6|4|26|

Section 3.2 assigns 16 and 11 missense changes to the primary. Sixteen exceeds the entire primary total. S1 resolves this to the pelvic sample. The printed unique variant counts match **genes** exclusive to each site. For the last row, matching instead uses chromosome, start, end, reference and alternate allele as printed. This counts a second lung MYO18B change and distinct paired frameshifts within two genes in the pelvic sample. The six shared primary and lung changes include the MYO18B change described separately before the list of five. Figure 4 and the Discussion support six genes.

A proposed challenge to the second-most-common substitution was withdrawn. The T-to-C bar in Figure 3C is second. Its axis reaches 2,230 while S1 has only 38 single-base calls. The subset cannot settle which broader set supplied this plot. Likewise the overlapping counts in section 3.1 make sense if the two-way counts exclude three-way overlap. Request the precise counting conventions before quotation.

The chromosome 2 fractions in section 3.4 check out. In S3 the 11 qualifying destination positions span only five bases. Count these as records. Their clustering and repeats warrant review before claiming multiple independent insertions. The study itself flags coverage and the single participant as limitations. No driver, immunotherapy marker or new treatment effect follows. The article's study link led to a generic page when the slash after the accession was retained. Removing it recovered the matching record. All four experiment, sample and run triplets check against public metadata. No controlled reads were requested.

## Diagnosis and reproduction checks

|Report|What a reviewer should compare|
|---|---|
|[High-grade flank case](https://pmc.ncbi.nlm.nih.gov/articles/PMC3177793/)|Figures 1–3 and the January margin. Changing morphology could also reflect sampling. Earlier and later descriptions use different spellings of EWSR1. The rare partner in the [original report](https://pubmed.ncbi.nlm.nih.gov/15188455/) is TFG. Three similar spelling issues share one group pending provenance.|
|[Orbit](https://pmc.ncbi.nlm.nih.gov/articles/PMC4845627/)|Figure 2 illustrates only part of the marker profile. EWSR1 positivity leaves the partner open. Follow reference 10 back to [Oliveira](https://pubmed.ncbi.nlm.nih.gov/10955458/) for inclusive cutoffs.|
|[Thigh aspiration](https://pmc.ncbi.nlm.nih.gov/articles/PMC3167989/)|Figures 1–3 and final Discussion. The aspirate favored EMC. Histology followed. In reference 12, S100 and EMA were present in minorities.|
|[Large thigh lesion](https://pmc.ncbi.nlm.nih.gov/articles/PMC5105269/)|Figure 5 shows two separate rearrangement assessments. The cited 62% in classical cases repeats the source phrasing. The reproducible fraction uses the entire series.|
|[Myoepithelial mimic](https://pmc.ncbi.nlm.nih.gov/articles/PMC13136674/)|Abstract and Discussion include EMA and p63 under diffuse staining. Case and Figure 4G label both focal. Figure 5 supports the diagnostic revision.|
|[Pleural metastases](https://pmc.ncbi.nlm.nih.gov/articles/PMC9527174/)|The case immunostain paragraph gives different clone numbers for one negative stain. Retain 4 mutations/Mb despite the abstract's wording. Reference 5 resolves to [JCO abstract 11561](https://doi.org/10.1200/jco.2018.36.15_suppl.11561).|
|[Agaram series](https://pmc.ncbi.nlm.nih.gov/articles/PMC4015728/)|[Prior review](../../2026-12-17-emc-sunitinib/reviewfig/README.md) plus [recovered attachment](https://www.ebi.ac.uk/biostudies/files/S-EPMC4015728/NIHMS562122-supplement-01.docx). Manuscript filename and [BioStudies manifest](https://www.ebi.ac.uk/biostudies/api/v1/studies/S-EPMC4015728) match. The first TFG row differs from the [UCSC hg19 map](https://hgdownload.soe.ucsc.edu/goldenPath/hg19/database/cytoBand.txt.gz). We tested interval overlap, allowing two boundary-spanning entries. Confirm historical annotation before changing any label. No patient outcome data in the supplement.|

## Limits and replay

[Coverage](coverage.csv) records all sections, figures, tables, results and attachments in the reviewed versions. The [reference inventory](references.csv) maps all 160 entries in the nine case reports to their printed references and linked PubMed titles where available. Checks of secondary assertions used accessible source text and abstracts. Some originals or underlying data remain unavailable. Image review checks labels and consistency without reinterpreting clinical scans or slides. Crossref update checks for the ten articles returned no matches in this snapshot. That does not rule out other notices.

[Passages](passages.csv) records 15 PubMed cited-in links plus one independent AI comparison of [Table I](https://pmc.ncbi.nlm.nih.gov/articles/PMC6449903/) with [Jeh cases 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3784128/). The intervals match. The cited report explicitly expands EMC as mesenchymal. Preserve the earlier discrepancy once. The [new citing lead](https://pubmed.ncbi.nlm.nih.gov/40960554/) remains unresolved for subtype and passage.

Run `python -B check.py` here for the ledger and arithmetic. With the [receipted files](sources.json) named by key, `python -B check.py /path/to/raw` adds hash, source, spreadsheet, map and metadata checks using openpyxl and pdftotext. Failed retrievals are listed separately by error in the same manifest. The previously sampled genome study is revisited here across all supplemental sheets. These targeted reports cannot estimate error frequency.

Next, independently verify the drug code against the medication history if publicly documented, and reconstruct the last two rows of the count table from S1 without reading our calculations. Resolve Figure 3C's denominator before citing it. Investigate original survival times in the high-grade series and the indirect core biopsy citation in the passage ledger.
