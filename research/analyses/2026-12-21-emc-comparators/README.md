---
id: DOC-EMC-COMPARATORS-20261221
title: Which comparison could validate an EMC biomarker?
kind: memo
status: live
date: 2026-12-21
last_verified: 2026-12-21
purpose: Check the choice of control tumors and whether Brenca RNA libraries can be tied to published cases.
scope: Retrospective public data feasibility review. AI-only analysis.
audience: [maintainers, external reviewers]
---

# Which comparison could validate an EMC biomarker?

**Choose the comparison by the intended use.** Conventional chondrosarcoma has a narrow role in revisiting [PeerJ Figure S6B](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374579/). For treatment research, prioritize differences **within molecularly confirmed extraskeletal myxoid chondrosarcoma (EMC)**. Neither dataset below establishes a treatment biomarker.

The [WHO classification review, Table XI](https://pmc.ncbi.nlm.nih.gov/articles/PMC8167394/) places EMC among soft tissue tumors of uncertain differentiation. The [EMC review, Introduction and Histopathology](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) explains why the historical name persists despite the lack of true cartilage differentiation. NR4A3 rearrangement is characteristic. A myxoid appearance describes the material between cells and does not establish cartilage lineage.

| Question | Appropriate evidence | Decision |
| --- | --- | --- |
| Can the published panel show that H1FX is higher in EMC than in cartilage tumors? | Actual identities of the samples behind the plotted points | [The points reproduce myxoid liposarcomas versus other sarcomas](../2026-12-21-emc-s6b/README.md). No replacement cohort is needed to establish this limitation. The true contrast remains unknown. |
| Does the marker aid diagnosis? | EMC and lesions that pathologists must distinguish in the same setting, assessed alongside morphology and molecular testing | [Cellular EMC and soft tissue myoepithelial carcinoma](https://pmc.ncbi.nlm.nih.gov/articles/PMC3371325/) overlap. Test whether a marker adds value beyond NR4A3 testing. A difference from a cartilage-forming bone tumor alone cannot answer this. |
| Can H1FX, PXN or TYMS help choose therapy? | Verified pretreatment EMC specimens linked to regimen, line of therapy and outcomes, with a credible comparison of treatment effects by marker status | A survival association could be prognostic. It cannot by itself show which treatment works better. The Brenca records do not support this linkage. |

The PeerJ Discussion acknowledges the distinction between EMC and cartilage tumors. Its specific H1FX claim motivated the search. The panel problem leaves the separate primary-cohort analysis to be judged on its own evidence.

## A useful reference series with a design limit

[Meijer et al., GSE299759](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE299759) has 54 profiled samples. The [roster](leiden.tsv) keeps every column in raw-count order. Join by sample title because the order of records in the GEO series matrix differs. The conservative selection includes 29 grade 2 and 18 grade 3 conventional central chondrosarcomas. Keep three atypical cartilaginous tumors, one ungraded phalangeal sample and three dedifferentiated samples separate. The flag makes no assumption about prior treatment. All three markers occur once each among 62,703 rows, with 54 integer counts per marker. [HGNC 4722](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:4722) links the old H1FX symbol to H1-10.

All 47 selected conventional samples would come from Leiden and all 13 EMC samples from [Hofvander et al., Lund](https://pmc.ncbi.nlm.nih.gov/articles/PMC13133608/). The two studies supply different units and processing pipelines. Even if they were reprocessed identically, the disease and study indicators in this comparison would be identical. No statistical adjustment can separately estimate both effects from this design. Seek both diagnoses processed across the same sites before attempting that narrow contrast. The Lund series has six original synovial chondromatosis labels, a different diagnosis. [GSE30835](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE30835), [GSE12475](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE12475) and [E-MTAB-7264](https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-7264) did not establish a shared assay and reference with the EMC array series we checked.

In Lund, [the earlier analysis](../../autonomy/fresh-discovery-2026-10-04-round2/h1fx/RESULTS.txt) gives median H1-10 expression of 82.05 TPM in nine selected primary EMC specimens and 82.17 TPM across 635 mixed primary non-EMC specimens. We reproduced these medians with the original grouping. They establish neither equivalence nor diagnostic accuracy. Only two specimens carry the broad myoepithelial tumor label. The [limited metastasis follow-up](../2026-12-18-emc-overlap/swedish/README.md) also constrains outcome analyses.

## Brenca library identity

The [23-row map](brenca.csv) joins the original paired filenames, library, experiment, run, BioSample and numeric alias in [PRJNA692081](https://www.ncbi.nlm.nih.gov/bioproject/692081). **Zero runs can be assigned confidently to a numbered tumor from these records.** The blank case fields are intentional.

* [Brenca et al., Table 1 and Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6766969/) identify cases 1–7 as EWSR1 and 8–12 as TAF15 partners of NR4A3. Five frozen profiles are paired with fixed specimens. They add no patients. The text, supplementary methods and 17 worksheets in Tables S1 and S2 yielded no run key. S1h reports group means and standard errors. Figure 1 uses case labels.
* The [access correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC8451045/) directs readers to raw reads after the original repository closed. All 23 BioSamples say EMC, including eight model libraries. The numeric submitter labels 0–22 follow sorted aliases and include models. The filenames supply barcodes and aliases.
* [DElite](https://pmc.ncbi.nlm.nih.gov/articles/PMC11614847/) and [Supplementary File 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11614847.1/DataSheet2.zip) explicitly identify EN samples S315, S316, S317, S363 and TN samples S367, S385, S386, S318 as engineered cell models. The join removes only the S prefix. It reproduces the [earlier identity assessment](../../autonomy/fresh-discovery-2026-10-05-round9/clinical_measurements/brenca_native_metadata_review/REPORT.txt).
* The other 15 aliases remain unresolved. There are too few slots for all 12 fixed and five paired frozen profiles to have separate runs among those 15. The fit of 12 tumors plus three further controls does not establish any individual identity. Even if all 12 tumor libraries and their partner groups were known, group membership alone permits 7! × 5! = 604,800 assignments to numbered cases. Engineered cells can express the same fusions.

**What would change this decision?** Obtain a deidentified key with one row per library, its run or alias, Table 1 case number or model condition, preservation, replicate and inclusion in Figure 1. Check that paired preparations count once per tumor and verify fusion concordance. If only group labels are recovered, keep analyses at group level. A key alone would not supply treatment outcomes.

## Reproduction and limits

Run `python -B verify.py /path/to/cache --fetch` with Python 3.10+ in a full checkout. Omit `--fetch` for offline replay. [Sources](sources.json) contains the URLs, hashes and supplementary member path. The verifier checks the dated inputs, both rosters and the existing Lund matrix and manifest. A changed release needs comparison before reuse. Archive inputs stay outside Git. No raw reads, new expression tests or survival fits were needed.

Publication and metadata searches included project, study, original repository and run identifiers. The Wayback availability lookup returned no snapshot for the queried original handle. Zenodo blocked the query. An alternate deposit or an additional case key could exist. This is a feasibility decision based on public evidence, with no clinical recommendation or new standalone biomarker paper.
