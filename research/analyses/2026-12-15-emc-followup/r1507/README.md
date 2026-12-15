---
id: DOC-EMC-R1507-CROSSCHECK
title: R1507 trial linkage and response counts across diagnoses
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Test whether the R1507 results resolve a Michigan treatment history or an ambiguous EMC denominator.
scope: Davis Supplementary File 1, SARC011, companion studies and non-Ewing cohorts 4 through 8.
audience: [external reviewers, maintainers]
---

# Can the R1507 trial explain one enlarging nodule?

**The trial reported zero confirmed responses in 11 participants with extraskeletal myxoid chondrosarcoma (EMC). We cannot assign the Michigan history to that group.** [Davis, Supplementary File 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC5400622.1/oncotarget-08-21770-s002.docx) gives 265 days between starting R1507 and leaving the study after one nodule enlarged (MO_1222). Its location, size change, best response and protocol identifier are missing. The [trial](https://clinicaltrials.gov/study/NCT00642941?tab=results) lists Michigan and fits the dates. Keep overlap unresolved. Neither 265 days of control nor a lung response follows.

## Four responses in both sources, distributed differently

[Pappo et al., Results and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7009782/) report four partial responses among 163 eligible non-Ewing participants. In the US posting, the WHO response percentages imply four confirmed complete or partial responses among 186 across cohorts 4–8. Each percentage allows just one integer numerator given the posted denominator.

| Diagnosis | Paper, partial responses | Registry, confirmed responses |
|---|---:|---:|
| Osteosarcoma | 2/38 | 1/40 |
| Synovial sarcoma | 0/23 | 1/25 |
| Rhabdomyosarcoma | 1/36 | 2/41 |
| Remaining sarcomas | 1/66, in alveolar soft part sarcoma | 0/80, including 0/23 alveolar soft part and 0/11 EMC |

Removing participants alone cannot increase the osteosarcoma or alveolar counts. Diagnosis review, assessment rules, data cutoffs or reporting differences could matter. The registry requires consecutive assessments at least four weeks apart. [Figure 1](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/8a75/7009782/aded97f6f612/nihms-1021580-f0001.jpg) shows 22 exclusions including eight for subtype after central review, plus one untreated participant. Even the [interim abstract](https://doi.org/10.1200/jco.2009.27.15_suppl.10503) lists 43 osteosarcomas versus 40 in the later registry. Its verified subtype counts sum to 192 of 203 eligible. It does not specify the remaining 11. That gap cannot be assigned to EMC. The sources cannot establish which participants or assessments differ.

## Can the paper's 32% stable disease in EMC be recovered?

The accepted manuscript's Table 1 lists Other 22, ASPS 9, CCS 12, DSRCT 11 and EMC/MLS 12. Clear cell sarcoma (CCS) alone exceeds the nine starters in both [EU](https://www.clinicaltrialsregister.eu/ctr-search/trial/2007-003940-30/results) and US postings. These are two records of one trial.

An exploratory test treats Other as a heading and the five counts as separate subtypes. Assuming unchanged diagnoses, no contributions from cohort 8 and exclusions only, just **one of 60** distinct assignments fits.

| Subtype in paper's Methods order | Registry starters | Hypothetical eligible count |
|---|---:|---:|
| Alveolar soft part | 23 | 22 |
| Clear cell | 9 | 9 |
| Desmoplastic small round cell | 14 | 12 |
| EMC | 11 | 11 |
| Myxoid liposarcoma | 12 | 12 |

This possible label shift still cannot yield 32% of 11 by ordinary or upward rounding. The response differences above undermine the assumptions. **No replacement counts.** Keep the [earlier stable disease analysis](../../2026-12-13-emc-audit/r1507/README.md) and its sensitivity analysis. No additional EMC outcome or change to the clinical letter. The retrieval paper can illustrate why checking the total alone misses discordant subgroups. Before promotion, verify the typeset table and obtain an aggregate crosswalk of initial and reviewed diagnoses, inclusion, confirmation and stable disease counts.

## Coverage and replay

On December 15 we traced R1507, RG1507, teprotumumab, RO4858696, SARC011, NO21157 and linked identifiers through ClinicalTrials.gov, PubMed, Europe PMC including citations, Crossref and DataCite. [Queries and hashes](sources.json) accompany the [plan](plan.txt).

- The [biobanking study](https://clinicaltrials.gov/study/NCT00923325) allowed SARC011 participants and enrolled eight overall. No posted results or EMC count. The [enrollment survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC5650232/) gives 323 across SARC011 versus 317 registry starters, without resolving diagnoses.
- The [Ewing report](https://pmc.ncbi.nlm.nih.gov/articles/PMC3236654/), [imaging analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC5065114/), [PET study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5548359/) and [supplement](https://jnm.snmjournals.org/highwire/filestream/94875/field_highwire_adjunct_files/0/162412_Supplemental_Data.pdf) concern Ewing sarcoma. The [pooled Ewing analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC7408058/) includes [individual outcomes](https://pmc-oa-opendata.s3.amazonaws.com/PMC7408058.1/cancers-12-01768-s001.pdf) without EMC attribution. The [drug concentration study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8332554/) and supplement provide no EMC response.
- [Asmane et al.](https://pubmed.ncbi.nlm.nih.gov/22682017/) pooled four antibodies. Its abstract cannot assign EMC outcomes. Full text and the typeset Pappo table were inaccessible. These checks remain AI-assisted, pending human review.

Run `python -B check.py` on [counts](counts.json). For source checks save exact snapshots under their receipt keys and run `python -B check.py ../raw` with lxml. This verifies hashes, key text and table extraction. The figure and supplemental PDFs require visual or text review. Live records can change.
