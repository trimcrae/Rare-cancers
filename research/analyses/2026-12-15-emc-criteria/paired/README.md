---
id: DOC-EMC-AXI-STS-PAIRED
title: An axitinib exposure and a reversed response caption
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check whether another trial classified the same EMC case by RECIST and Choi and trace exclusions after treatment.
scope: Axi-STS, GeDDiS and selected leads involving Choi criteria outside nivolumab.
audience: [external reviewers, maintainers]
---

# An axitinib exposure and a reversed response caption

**One person later diagnosed with extraskeletal myxoid chondrosarcoma (EMC) appears to have started axitinib.** We found no linked pair of scan responses. The [earlier reading](../../2026-12-13-emc-validation/reread/assessments.csv) already identified the exclusion. The new evidence comes from reconciling treatment starts and later exclusions with the European results record. A separate discrepancy in the published caption could lead readers to interpret growth as shrinkage.

## What happened to the participant?

[Woll et al., PDF p. 3 and Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10628187.1/PMC10628187.1.pdf#page=3) describe a change from the angiosarcoma category to EMC after local review including molecular information. One **different** person in the same group lacked measurable nodal disease. The flow diagram separates both from the one person who did not start treatment because of deteriorating health, described as coughing up blood in the text.

| Population | Angiosarcoma stratum as assigned | All four strata |
|---|---:|---:|
| Registered in Results and Table 1 | 39 | 145 |
| Started treatment | 38 | 138 |
| Eligible starters in safety analysis | 36 | 136 |
| Included for the primary 12-week endpoint | 31 | 121 |

[Supplementary appendix 2, PDF p. 48](https://pmc-oa-opendata.s3.amazonaws.com/PMC10628187.1/41416_2023_2416_MOESM1_ESM.pdf#page=48) and the [European results, period 1 and endpoints](https://www.clinicaltrialsregister.eu/ctr-search/trial/2008-006007-23/results) give the same 38 starters and 138 total. The article describes 15 people stopping during cycle 1 and two further exclusions among the 138. The European table records 33 completing in this stratum, then 31 analysed for the primary endpoint. The two-count difference is consistent with those exclusions. This supports an **inference of exposure**, without a named dose record. The 136 in the article's adverse event paragraph fit the safety population. Do not attribute any side effect, diagnosis-specific response, treatment duration or lung finding to this person. The one new lung lesion in this stratum in supplementary Table S3A has no patient key.

The [US registration](https://clinicaltrials.gov/study/NCT01140737) has no posted results. The European record lists the addition of a Choi endpoint on 30 September 2011. The [article Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC10628187/) describes retrospective assessment of just 25 people and says the data were not presented. Their diagnoses and the EMC participant's inclusion remain unknown. The article describes data access by request.

## Which threshold means shrinkage?

Compare the [publisher's Figure 2](https://www.nature.com/articles/s41416-023-02416-6/figures/2) and [typeset caption, PDF p. 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC10628187.1/PMC10628187.1.pdf#page=6) with [protocol Appendix 3, PDF p. 43](https://pmc-oa-opendata.s3.amazonaws.com/PMC10628187.1/41416_2023_2416_MOESM1_ESM.pdf#page=43). The caption associates partial response with **20%** and progression with **−30%**. The protocol gives the reverse for target lesions.

- Partial response requires at least a 30% decrease in summed diameters from baseline.
- Progression by target growth requires at least a 20% increase from the smallest sum observed, including baseline, and at least 5 mm absolute growth. New lesions can also establish progression.

The [chart](https://pmc-oa-opendata.s3.amazonaws.com/PMC10628187.1/41416_2023_2416_Fig2_HTML.jpg) shows green partial responses below zero. A percentage change alone cannot recover the overall category. **Verify the caption independently.** There is no evidence here that investigators actually applied reversed criteria. No linked correction surfaced in the checked publisher, PubMed, Europe PMC or Crossref records.

Other figures warrant clarification. The abstract counts 38 angiosarcomas and 37 leiomyosarcomas versus 39 and 36 in Results and the European record. On PDF p. 5 the angiosarcoma 12-week subgroup fractions by primary site sum to 11/33 (4/7, 2/9 and 5/17) versus 13/31 in Table 2 and European results. Adding two patients alone cannot reduce 13 successes to 11. The European 12-week response denominator for the separate Other stratum is 26 versus 27 in Table 2. Population differences remain possible. No replacement patient-level categories follow.

## Two more reasons to keep treatment and assessment separate

- [GeDDiS, Figure 1 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC5622179/) explicitly retains a treated EMC case on gemcitabine plus docetaxel. [Appendix Table 3, PDF pp. 4–5](https://pmc-oa-opendata.s3.amazonaws.com/PMC5622179.1/mmc1.pdf#page=4) shows that the original diagnosis was malignant solitary fibrous tumour. The primary report defers Choi outcomes to a separate publication. We could not verify an individual pair. The trial excluded known EMC at entry.
- [SARC007](https://sarctrials.org/clinical-trials/sarc007/) has an explicit [perifosine group C](https://clinicaltrials.gov/study/NCT00401388), requiring prior progression by Choi. The 72 actual participants are across diagnoses. The [2009 discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) and [later trial inventory](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) do not demonstrate EMC accrual. The [SARC inventory](https://sarctrials.org/research/clinical-data-repository/) lists data by application. The [form, p. 1](https://sarctrials.org/app/uploads/2026/08/SARC-Data-Access-Application-Form_2026-2027.pdf) specifies institutional review documentation and potential fees. No public outcome table was retrieved. Do not count a treated EMC case.

## Limits and reproduction

[Plan](plan.txt) · [Receipts](sources.json) · [Screen](screen.csv). Two Europe PMC searches gave 19 and 23 records, 28 distinct. Twenty XML bodies or tables were screened. Five meeting collections remain unassessed and three XML records unavailable. A [mixed preoperative series](https://pmc.ncbi.nlm.nih.gov/articles/PMC8534061/) lists myxoid chondrosarcoma with no linked classification or confirmed extraskeletal subtype. Reuse the [pazopanib cohort distinction](../../2026-12-13-emc-pazopanib-stability/delay/README.md). A broader 180-hit search, Crossref and registry results were discovery leads, incompletely assessed. Two trial-specific Europe PMC searches timed out and ISRCTN pages returned access challenges. PubMed, Crossref, DataCite, SARC and registry checks did not resolve the missing individual endpoints. No comprehensive absence claim.

Run `python -B check.py` for counts or add a source directory as the first argument to verify hashes and passages with lxml and PyMuPDF. AI-assisted, pending independent human review. Keep the fixed five groups unchanged. Seek the Axi-STS Choi subset breakdown and the deferred GeDDiS analysis if a public report becomes available.
