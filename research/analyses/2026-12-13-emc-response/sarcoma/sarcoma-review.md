---
id: DOC-EMC-PZ-SARCOMA-SCREEN
title: Public sarcoma studies with RNA and pazopanib outcomes
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Identify an independent check of the fixed gene lists.
scope: Human sarcoma cohorts outside the original EMC trial and DFSP.
audience: [maintainers, external reviewers]
---

# Which public data can test the gene lists?

**One additional series has both pretreatment counts and measured outcomes.** Everyone in it received pazopanib with durvalumab, an immune therapy. This can test whether a pattern recurs under a different regimen. It cannot separate the effects of either drug from diagnosis or disease course. No EMC diagnosis appears in the published breakdown of evaluable patients.

## Verified linkage in the Korean trial

[The phase II report](https://doi.org/10.1038/s41467-024-44875-2) describes 47 participants, 46 evaluable for response, 33 optional pretreatment biopsies and 28 passing RNA quality checks. The [protocol and supplementary tables](https://pmc-oa-opendata.s3.amazonaws.com/PMC10806253.1/41467_2024_44875_MOESM1_ESM.pdf) describe sequencing and diagnoses. The RNA subset is selected. Response here means confirmed complete or partial response under RECIST 1.1. The previous 23-sample Japanese study used a broader rule.

1. Read [Supplementary Data 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10806253.1/41467_2024_44875_MOESM5_ESM.xlsx), sheet SD2, header row 2. There are 32,738 gene rows and 28 sample columns. These are counts. The original authors used log-transformed TPM for expression analyses.
2. Join the columns to [Source Data](https://pmc-oa-opendata.s3.amazonaws.com/PMC10806253.1/41467_2024_44875_MOESM7_ESM.xlsx), sheet `Fig3B-C+FigS5+FigS6A`, using the numeric portion of the YCC labels to reconcile zero padding. All 28 match uniquely. Nine responders and 19 nonresponders agree with the repeated labels in Fig1B, which give one complete response, eight partial responses, 16 stable and three progressing. All 25 also represented in `Fig4+FigS8A+S9+S12` agree on binary response. Fig1A provides size change and `Fig2A-B+FigS2` provides progression-free survival in days. Keep these outcomes separate.
3. [Earlier Korean Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10101793.1/crt-2022-251-Supplementary-Table-1.xlsx) includes 17 combination recipients from [the same trial](https://clinicaltrials.gov/study/NCT03798106). Every identifier links to this RNA subset with matching response. The sequencing specimens include ten primary tumors (five partial responses, five stable) and seven metastases (two partial responses, five stable). The organ of metastatic sampling is unresolved. The primary tumor location does not establish it. The [earlier paper](https://doi.org/10.4143/crt.2022.251) also has 18 monotherapy patients. Its other four supplementary spreadsheets contain mutations, group comparisons and purity estimates, without the necessary individual expression matrix. Never double-count the 17.

## Where better comparisons might come from

- [PALETTE](https://clinicaltrials.gov/study/NCT00753688) randomized 246 to pazopanib and 123 to placebo. The [publication](https://pubmed.ncbi.nlm.nih.gov/22595799/) reports median progression-free survival of 4.6 versus 1.6 months. The posted outcomes lack a matched pretreatment expression matrix. [EORTC](https://www.eortc.org/data-sharing/) evaluates requests from qualified researchers. Confirm tissue and RNA availability before relying on this route.
- [ARST1321](https://clinicaltrials.gov/study/NCT02180867) tested adding pazopanib to chemoradiation. The [interim analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC7745646/) found at least 90% pathological response in 14/24 versus 4/18. In the [later 85-person analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC10852395/), three-year event-free survival was 52.5% versus 50.6% (P = 0.8677). Individual data require review. Neither endpoint substitutes for RNA-linked radiological response.
- [NCT05679921](https://clinicaltrials.gov/study/NCT05679921) compares pazopanib with or without pembrolizumab. The registry showed no results and a July 2025 update. This comparison would address adding immunotherapy.
- [DKTK MASTER](https://doi.org/10.1016/j.ejca.2022.05.025) reported a three-gene association in 62 pretreatment cases, tested in 43 additional treated patients with 97 and 256 untreated comparators. The comparator cohorts were observational. Individual data access remains unresolved. A [2026 MASTER report](https://doi.org/10.1038/s41467-026-71636-0) includes nine selected pazopanib recipients with desmoplastic small round cell tumor. Three had partial responses, two stable disease and four progression. The supplementary spreadsheets cover treatment history, recommendations and selected measurements. Underlying sequencing is controlled. Overlap remains possible.
- [GISG-04/NOPASS](https://doi.org/10.3390/biology10070639) reports 30 samples from 18 people assessed by targeted DNA sequencing. In [another 11-patient paired RNA study](https://doi.org/10.1177/17588359261474856), only three pairs came from the same site. A change in sampled tissue can mimic a treatment effect. The authors restrict individual data.
- The [2025 GEIS-32 conference abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11540) and [SIGNIOS](https://doi.org/10.1158/1078-0432.CCR-25-2580) describe solitary fibrous tumor samples. The three SIGNIOS supplementary tables provide cutoffs, univariate analyses and aggregate characteristics for 40 GEIS patients. No linked count matrix was verified. These series may overlap.

[Retrieval log](sarcoma-search.json) covers literature, supplements, trial records, BioProject, SRA, ENA, ArrayExpress, DataCite, Figshare, cBioPortal and dbGaP searches. Queries include NEOPAZ, NOPASS, PALETTE, PASART and GEIS. Results overlap and some searches were capped. EGA, Zenodo and some publisher and supplement lookups were inconclusive. This search did not establish a public randomized cohort with the required matched measurements. Recheck before manuscript promotion. No treatment-specific or EMC prediction claim is supported.
