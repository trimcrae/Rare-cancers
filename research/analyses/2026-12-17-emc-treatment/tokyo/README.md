---
id: DOC-EMC-TREATMENT-TOKYO-20261217
title: What can two Japanese registry studies tell us about EMC treatment and diagnosis?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Bound what can be inferred about treatment and test whether published histology and profiling counts agree.
scope: A whole-report audit of the earlier mixed C-CAT study and a partial audit of a second registration period.
audience: [external reviewers, maintainers]
---

# Four diagnoses do not establish that anyone received trabectedin

[Mochizuki et al.](https://doi.org/10.1111/cas.16050) report four Japanese patients with extraskeletal myxoid chondrosarcoma (EMC) in [Table S1, B20](https://pmc-oa-opendata.s3.amazonaws.com/PMC10859616.1/CAS-115-575-s001.xlsx). Two with mesenchymal chondrosarcoma have their own label. No treatment, lung outcome or survival interval can be linked to a particular EMC entry. This completes the public report review begun in [early-37 to early-47](../../2026-12-17-emc-eribulin/early/checks.csv). Those findings still apply. All readings here are AI work awaiting human review.

## How far the treatment table takes us

The [Methods on p. 577](https://pmc-oa-opendata.s3.amazonaws.com/PMC10859616.1/PMC10859616.1.pdf#page=3) place EMC in the translocation-related group (TRS). Five separate rows in [Tables 1–3](https://pmc-oa-opendata.s3.amazonaws.com/PMC10859616.1/PMC10859616.1.pdf#page=7) should be entirely within that group. They are alveolar soft part sarcoma, Ewing sarcoma of soft tissue, myxoid or round-cell liposarcoma, solitary fibrous tumor and synovial sarcoma. Subtract these from TRS, outcome by outcome. Keep the mixed rhabdomyosarcoma row out of the subtraction because only its alveolar subtype is named in the definition.

| First use of agent | TRS patients | Five rows | Remaining complete responses | Partial | Long stable | Other stable | Progressive |
|---|---:|---:|---:|---:|---:|---:|---:|
| Trabectedin | 43 | 40 | 0 | 0 | 0 | 0 | 3 |
| Eribulin | 53 | 47 | 0 | 1 | 1 | 2 | 2 |
| Pazopanib | 83 | 63 | 2 | 2 | 3 | 5 | 8 |

For trabectedin, the five counts are 3 + 1 + 18 + 3 + 15. They account for **all nine** patients with reported disease control in TRS. Under the printed definitions, the three remaining entries could include anywhere from zero to three EMC patients. If any were included, their recorded outcome would have to be progression. The 19 patients in the pooled other row include 13 with progression, leaving ample room for other diagnoses. There is no measured EMC response rate here. In particular **zero treated is possible**. These bounds cannot establish failure of a drug in EMC.

The other two drugs also have no confirmed EMC denominator. The paper assigns both remaining complete responses on pazopanib to desmoplastic small round cell tumor. At most one eribulin and two pazopanib objective responses in the remaining groups could belong to EMC if the prose and counts are correct. No drug counts should be added as distinct patients. First use of an agent need not be the second regimen. Stable disease with long treatment can count toward control even without an objective response.

These are consistency constraints on the report. They assume distinct patients within each drug, one histology and response per patient, and matching TRS membership across the grouped and individual rows. Local diagnoses were reviewed manually without central pathology confirmation. The [archived script](https://github.com/MANO-B/C-CAT_Soft_Tissue_Sarcoma/blob/9e5488ab06fdf68f6e32f22f13223b1df85e10d3/ccat_survival_20230828.Rmd#L773-L825) has a commented TRS list with additional labels. Other sections normalize EMC and can group it under other sarcoma. A comment cannot tell us which filters ran. A different grouping could invalidate subtraction. The existing 180-day boundary concern affects the definition of long stable disease. It cannot by itself turn any of the three reported progressions into stable disease.

## Checks outside the EMC rows

- [Figure 3, pp. 580–581](https://pmc-oa-opendata.s3.amazonaws.com/PMC10859616.1/PMC10859616.1.pdf#page=6) uses **KMT2D** in panel A and the caption for B. The abstract, Results and caption for A say **KDM2D**. The script and [HGNC 7133](https://rest.genenames.org/fetch/symbol/KMT2D) support KMT2D. The [other exact symbol](https://rest.genenames.org/fetch/symbol/KDM2D) gave no entry. The plotted subgroup is 13 of 802 and the modeled survival difference is −330 days with a 95% credible interval of −552 to −20. Only this row and TP53 exclude zero among the 30 marginal intervals. The actual fitted variables, selection rule and posterior draws need confirmation. There is no EMC-specific estimate.
- The follow-up clock matters. Registration ran June 1, 2019 to February 20, 2023, a span of 1,360 days. Survival begins at first survival-prolonging chemotherapy. Time to profiling and subsequent survival use separate distributions. Of 1,761 patients, 802 contributed survival information. Observed groups of 480, 274 and 48 reconcile. Each adjusted group begins at 802 in the simulation. The 7,000-day axis therefore offers no proof of 7,000 days of observation after testing.
- Methods name hierarchical HDBSCAN. The [full-matrix branch](https://github.com/MANO-B/C-CAT_Soft_Tissue_Sarcoma/blob/9e5488ab06fdf68f6e32f22f13223b1df85e10d3/ccat_survival_20230828.Rmd#L6545-L6636) calls DBSCAN at radius 1 and minimum three points. A later drug branch uses five points. The [cited package version](https://cran.r-project.org/src/contrib/Archive/dbscan/dbscan_1.1-11.tar.gz) has distinct functions. Whether any cluster assignment would change is unknown. No public crosswalk connects the fusion label in Figure 4 to a particular patient or drug.
- The apparent p-value issue for doxorubicin in rhabdomyosarcoma dissolves on recalculation. [Table S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC10859616.1/CAS-115-575-s007.docx) gives control for 10/20 versus 131/458 others. Two-sided Fisher p is 0.04727, displayed as 0.05. This is an unadjusted test in a separate diagnosis.
- [Responses](responses.csv) retains all 72 numeric rows. The individual histology rows sum correctly for every drug. [Survival](survival.csv) records days and counts. See the [correction table](checks.csv) and [coverage](coverage.csv) for the endpoint, pathway, recommendation and source comparisons.

## A second C-CAT report warrants its own review

[PMID 41128349](https://doi.org/10.1111/cas.70214) registered patients August 2023 through October 2024. The windows are disjoint. Repeat participation cannot be assessed. [Table 1 on p. 159](https://pmc-oa-opendata.s3.amazonaws.com/PMC12775561.1/PMC12775561.1.pdf#page=4) records two changes to EMC following FoundationOne CDx testing. One begins with desmoplastic small round cell tumor. The second prior diagnosis is blank in PDF and XML and may carry down an earlier label. Both destination entries count within a series of 16 reclassifications. Avoid adding them to the six EMC diagnoses in [S6](https://pmc-oa-opendata.s3.amazonaws.com/PMC12775561.1/CAS-117-156-s006.docx) and [S7](https://pmc-oa-opendata.s3.amazonaws.com/PMC12775561.1/CAS-117-156-s003.xlsx).

The EMC counts in [Table 3, p. 162](https://pmc-oa-opendata.s3.amazonaws.com/PMC12775561.1/PMC12775561.1.pdf#page=7) fit both supplements. Four FoundationOne CDx entries and one GenMineTOP entry show EWSR1::NR4A3. One additional FoundationOne entry shows NR4A3::EWSR1. Preserve the printed orders. A blank in the amino acid change sheet does not rule out a fusion.

**A different histology exposes a problem in that same table.** The GenMineTOP column gives 6 (7) for alveolar soft part sarcoma. Both supplements list only two such patients on this panel. Applying all 17 [S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12775561.1/CAS-117-156-s002.docx) translocation-related labels to S6, allowing for the hyphen in round-cell, gives 81 FoundationOne and 79 GenMineTOP patients. The Results split these 80 and 80. The overall 160 agrees.

The [printed numbers](linked.csv) in Table 3 sum to 31 (79) and 65 (85) respectively, versus 32/80 and 62/80 in §3.4. Blank cells, repeated diagnoses and two patients with multiple fusion events make simple addition an insufficient basis to revise the rates. They cannot explain seven distinct patients where both supplements allow two. Keep these as one linked panel-count concern. Also verify the evidence-tier totals and variant-list coverage in tokyo-26 to 28. The authors explicitly lacked sufficient data on clinical responses to matched therapies.

## Evidence and next step

[References](references.csv) maps all 57 citations by role. [Passages](passages.csv) separates 15 forward edges from six papers with available citation contexts. PubMed, OpenCitations, Semantic Scholar and OpenAlex returned 5, 7, 12 and 15 links. OpenAlex displayed 16 citations on the work record. One additional edge remains possible. [The later UPS analysis](https://pubmed.ncbi.nlm.nih.gov/42704833/) reuses the survival approach and narrows a gene-level finding to amplification. Figure 2 includes more than one alteration type. Retain the adverse direction and uncertainty while checking the narrower interpretation. No EMC treatment claim was found in the six inspected contexts. No linked notice surfaced in either PubMed record or Crossref updates query. These checks cannot rule out other corrections. Three linked PubMed searches returned 6, 5 and 0 records before deduplication. Full queries and retrieval failures are in [sources](sources.json).

Run `python -B check.py` in this directory for offline arithmetic. Supply the raw cache directory as the first argument with PyMuPDF and openpyxl installed to validate hashes and extract the original data again. Figures and cited interpretations require visual review. The source replay uses public articles and supplements and inspects deposited code without executing it. It does not reproduce private registry models.

Next, finish the second report including its survival and matched treatment figures, other supplements and forward citations. Independently compare Table 3 against the S1 classification, S6 counts and S7 panel field before citing any comparative test performance. For the first report, seek public aggregate TRS-by-histology results or an archived analysis configuration to test the assumptions behind the three remaining progressions. Human verification remains pending.
