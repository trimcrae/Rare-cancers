---
id: DOC-EMC-TABLES-SAMBA-20261216
title: How many patients with ultrarare sarcomas did SAMBA-102 study?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Distinguish patients, types of sarcoma and subgroup outcomes in a trial series and its cited classification.
scope: Targeted public source checks of ranks 157 and 135, plus related passages.
audience: [maintainers, external reviewers]
---

# How many patients with ultrarare sarcomas did SAMBA-102 study?

**106 patients, including three labelled with extraskeletal myxoid chondrosarcoma (EMC).** The abstract gives patient counts that correspond to numbers of disease types in a cited classification. The series provides no identifiable response result for those three people. The discrepancy matters for interpreting the mixed cohort. It does not establish a wrong EMC count.

## Patients, disease types and outcomes

Moyers and colleagues, SAMBA-102, [10.1158/1078-0432.CCR-22-2509](https://doi.org/10.1158/1078-0432.CCR-22-2509), studied early-phase trials at MD Anderson. The publisher PDF, PubMed abstract and Crossref abstract agree on the disputed language. The abstract's purpose on p 401 describes 56 soft tissue patients and 21 bone patients, implying 77. Three checks support a different reading.

- The methods include all patients treated during the stated interval. The Results on p 402 and Figure 1 on p 403 divide 587 people into 481 common and 106 ultrarare cases. Table 1 on p 403 divides the latter into **79 soft tissue and 27 bone patients**. No corresponding 77-person outcome subgroup is described.
- Table 2 on p 404 lists 21 diagnoses affecting 93 people plus 13 singletons. EMC occupies one row with three cases. Several other chondrosarcomas are separate. The resulting 34 labels match the stated total of types treated. The Results allocate seven to bone and 24 to soft tissue. Those counts leave three labels unaccounted for if the split is exhaustive. Some classifications span sites. A label-by-site crosswalk would be needed to resolve this.
- The introduction on p 401 attributes 56 and 21 **types** to reference 5. These match its abstract. This explains a plausible source of the numbers without establishing how they entered the patient statement.

The objective response rate of **14/106 (13.2%)** is internally consistent. Table 3 on p 405 gives eight responses among 33 molecularly matched patients and six among 73 unmatched patients. Clinical benefit also includes stable disease lasting at least six months. The published counts are 12 and 19. The number of trials per patient ranges from one to six. These counts cannot be used as numbers of independent treatment courses.

**What can be attributed to EMC?** Table 4 identifies all eight matched responses and four prolonged stable cases under other diagnoses. Its NTRK row has two responses. Supplementary Table S3 lists matched patients without benefit and has an incomplete row for sclerosing epithelioid fibrosarcoma. Table S4 accounts for the four responses and ten prolonged stable cases on immunotherapy. Neither names EMC. Immunotherapy and matching are different classifications, so their totals cannot simply be subtracted. There is no complete crosswalk to the six unmatched responses. Neither a response nor zero responses in EMC can be assigned. Table S1 describes the common cohort. The one NR4A3 entry in Table S2 lacks a patient link or partner. It cannot confirm any particular Table 2 diagnosis. The data availability statement directs further requests to the authors. No private data were sought.

## The cited classification and the archived version

Stacchiotti and colleagues, Connective Tissue Oncology Society (CTOS), [10.1002/cncr.33618](https://doi.org/10.1002/cncr.33618), list EMC once in the registry-based soft tissue column on p 2937. This supplies classification evidence. It gives no EMC trial count or outcome.

- **Threshold.** The [publisher PDF held at Leiden](https://scholarlypublications.universiteitleiden.nl/download/1887/3274150/1?col=81522199330002711) consistently uses approximately ≤1 per million per year on pp 2935, 2936 and 2939. The author manuscript uses ≤ in the abstract but ≥ in Results and Discussion. Both the Milan manuscript PDF and PMC manuscript text (P6, P22, P26) show this difference. It therefore extends beyond XML display. The conventional groups are generally above one. The Discussion describes two exceptions to the approximate cutoff across registries. Use the publisher definition. The evidence does not identify how the versions diverged or establish a formal correction.
- **Bone types.** The publisher abstract and Discussion give 21. The Results section on p 2936 gives 22. Table 2 on p 2938 lists 16 registry-based and six consensus-only labels. The intended grouping remains unclear. The difference persists in the manuscript. SAMBA-102 accurately reproduces the abstract count as types in its introduction.
- **Soft tissue types.** Table 1 has 46 registry-based and 13 consensus-only labels. Interdigitating dendritic cell sarcoma occurs in both. Counting once and treating the broad endometrial stromal and round cell categories as headings for finer subtypes would give the reported 56. This is a possible reconciliation only.

## Overlap and later use

SAMBA-101, [10.1158/1078-0432.CCR-22-3629](https://doi.org/10.1158/1078-0432.CCR-22-3629), also reports 587 patients at MD Anderson. Its Results match the reconstructed SAMBA-102 totals for tested patients (511), matched patients (221) and responses (47). The 122 bone cases also match. The 405 other soft tissue cases and 60 gastrointestinal stromal tumors together match the reconstructed 465 soft tissue cases. The date windows differ (May 2006 to July 2021 versus January 2013 to June 2021). SAMBA-101 describes 863 enrollments and rules for selecting trials. Neither its broad supplement groups nor its treatment mechanism figure resolves EMC identity. Keep possible reuse open without combining cases.

The later GENIE analysis [10.1158/1078-0432.CCR-23-0876](https://doi.org/10.1158/1078-0432.CCR-23-0876) describes 56 and 21 as types in its introduction. Its Results citing reference 6 correctly reuse the clinical denominator 106 and the two response fractions. This passage is secondary evidence. The separate genomic cohort cannot assign outcomes to the three patients.

## Coverage and reproducibility

AI review on 16 December 2026. The two target reports, SAMBA-102 Tables S1–S4 and the specified linked passages were evaluated for these checks. Both Figshare deposits (10.1158/1078-0432.22488492 and 10.1158/1078-0432.30705774) advertise the same file digest as the PMC supplement. CTOS supporting tables remain unavailable here. The PMC open bucket lists text and metadata only, PMC file links returned HTML, publisher attempts returned access errors and Europe PMC did not supply the files. Registry-specific EMC incidence and supporting table groupings remain unchecked.

PubMed records and title searches, Crossref relations, Crossmark and alternate copies revealed no linked public correction for either target. A quoted SAMBA title query was uninformative, so a broader title search and related-author search were also inspected. The exact routes and failures are in [sources.json](sources.json). This does not exclude other versions, later notices or further citations.

Run `python -B check.py` for the extracted numbers and `python -B check.py ../raw` with the local cache of public files and Poppler's `pdftotext` for hash, table, abstract, PDF and supplement checks. Figure 1 allocation was also checked by OCR of its embedded image. [checks.csv](checks.csv) records scope and status. This targeted check leaves other claims, full citation tracing, supplemental gaps and human review open. No study-wide error rate, treatment conclusion or standalone paper follows.
