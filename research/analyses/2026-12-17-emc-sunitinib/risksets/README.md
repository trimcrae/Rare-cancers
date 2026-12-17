---
id: DOC-EMC-SUNITINIB-RISKSETS-20261217
title: Can the published three-gene score perfectly rank survival?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Verify the clinical models, ranking claim and external comparisons using public study materials.
scope: Full public report audit of Chaiboonchoe and colleagues with all nine supplements and the sequence archive metadata.
audience: [external reviewers, maintainers]
---

# Can the published three-gene score perfectly rank survival?

**No, given the posted expression values and the order of outcomes displayed in the supplement.** Of 37 patient pairs that can be compared, the plotted scores order 35 correctly. Changing the three weights could reach 36 at most. This concerns the apparent performance in the same twelve people used to develop the model. We cannot infer accuracy in another group. The authors explicitly describe overfitting and caution against clinical use.

This is an AI review of the [published study](https://doi.org/10.7717/peerj.21497), [PubMed record](https://pubmed.ncbi.nlm.nih.gov/42465974/) and [complete text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374579/). Independent human verification is pending. The [coverage record](coverage.csv) includes all public sections and components, with unresolved claims retained. The [comparison table](checks.csv) extends the [33 prior comparisons](../../2026-12-16-emc-systematic/biomarkers/checks.csv), [eight clinical checks](../../2026-12-16-emc-recurrence/prognosis/checks.csv) and [array access check](../../2026-12-16-emc-landmarks/arrays/checks.csv) on this article. Repeated evidence for a single problem retains a common issue identifier.

## Two ways to check the ranking

1. Inspect [Figure S3C](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s005.png) vertically, matching each score to its survival dot and event strip. Count a pair only when the earlier observation ends in a death. There are 12, 11, 10, 5 and 4 people still under observation at the five deaths. Removing the person who died at each step gives 11 + 10 + 9 + 4 + 3 = 37 comparisons. Reading score order directly gives 35/37, about 0.946. The ordering of the two earliest deaths alone contradicts perfect ranking. The log-rank p value of 0.0099 compares groups, a different question.
2. Match [Data S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s009.xlsx) to those columns by published alias. In PXN, H1FX and TYMS space the first death sits inside the tetrahedron formed by four later observations. More simply, its three measurements are a weighted average of their measurements. Any linear score must also be a weighted average of their scores. It cannot exceed all four. A tied solution with no losses would tie all four, which also falls short using half-credit for ties.

The [four differences](contrasts.csv) use the tenth plotted column minus columns 6, 8, 11 and 12, counting from one. Signed determinants yield positive weights of approximately 0.109765, 0.115311, 0.529980 and 0.244943. Their weighted sum of the differences is zero using exact rational arithmetic on the displayed workbook values. The [replay](check.py) also verifies that a test vector reaches 36/37. It was constructed to test the bound and has no predictive interpretation. Centering or rescaling the genes and coefficient rounding cannot restore a perfect ordering.

**Scope of the test.** Assume ordinary Harrell concordance, no tied observation times, the same endpoint, a common linear predictor and correct alignment of the public matrix with Figure S3C. Using a different matrix, a different fit for the performance paragraph, a nonlinear transformation, or another event series could change the result. Preserve that uncertainty, including the possibility of a plotting error. Withhold both the perfect ranking and a replacement clinical estimate pending reconciliation.

## Which results can be recovered?

The [public project](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1357027) links [twelve sequence records](https://trace.ncbi.nlm.nih.gov/Traces/sra-db-be/runinfo?acc=PRJNA1357027) to twelve columns. BioSample and SRA copies agree on relevant attributes. These are two copies of the same metadata. The field named Time plus collection year equals 2020 in all twelve records, consistent with block age. Using it as survival time would change the endpoint. We found no explicit event dates, death flag, margin or metastasis timing in those attributes.

* **All seven ordinary clinical models reproduce.** The [estimates](estimates.csv) recover the hazard ratios, 14 confidence limits and seven p values in [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s001.docx). Use age and size as continuous variables. Binary indicators are Asian, EWSR1 positive, nonclassical cellularity, thigh and block age of at least ten years. These are compatible codings. Sex is present and permits a finite estimate but has no row in the table.
* **Spread at diagnosis needs qualification.** Treating all ten records labeled Met as positive gives a penalized hazard ratio of 5.277 and p of 0.179. The conditional profile interval extends from 0.536 to about 710 and includes equal hazards. Exponentiating the lower limit a second time gives 1.71 as printed. This supports the [earlier feasibility analysis](../../2026-12-16-emc-recurrence/prognosis/README.md) with a specific deposited label. Timing at diagnosis remains unverified. There is no basis to replace the published interval officially.
* **The counts need checking.** [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374579/#table-1) reports three tumors below 5 cm, one from 5 to 10 and eight over 10. The public labels give two, two and eight. [Figure 1A](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374579/#fig-1) implies six blocks on each side of the ten-year boundary. Metadata give seven newer and five older. Four collection years fall outside the stated 2008–2018 interval. Verify collection, retrieval, coding and reference dates separately.
* **Some gene results are sensitive to the inputs.** Ten of fourteen symbols in [Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s002.docx) match the workbook. Ordinary univariate Cox fits preserve every direction and the nominal associations for the three selected genes. Four other Wald p values cross above 0.05. The input matrix and statistic used by the authors remain uncertain. Fitting a combined model on the posted standardized values also gives different weights. No impact on treatment can be deduced.

In [Figure S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC13374579.1/peerj-14-21497-s007.pdf) the year-three panel contains more blue area than six markers of the size seen in other panels could cover. Six isolated symbols would occupy 7,344 pixels, versus 8,438 observed even with overlap. The check is stable at three thresholds. Ask whether the colors denote the same split, whether each point represents one person and whether marker sizes vary. No group size was estimated from that image.

## Other consequences for readers

* The [Figure 4A](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374579/#fig-4) labels use response. The caption identifies prognosis. These are two illustrated specimens, with no linked assessment of tumor response to a drug.
* The [Möller article](https://pubmed.ncbi.nlm.nih.gov/21536545/) is about another sarcoma. Its [GSE24369](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE24369) design explicitly includes the six EMC comparator biopsies. Keep the article and array analysis linked. The [other named series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE6481) lacks EMC labels. A post hoc challenge to the earlier discrepancy used the 19 myxoid liposarcomas and all ten selections of whole histology groups totaling 59 others, also the full 86. No selection reproduced all three pairs of reported log2 mean differences and asymptotic two-sided rank tests using individual annotated probes. Other transformations remain possible. No sample reassignment is justified.
* [Davis and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/) describe metastatic material in Methods, five samples passing all quality checks and all six people alive with disease at original reporting. Confirm the expression inputs and dates for six reused cases. The later article explicitly declined survival analysis. An expression comparison cannot show clinical validation.
* [Cellosaurus](https://www.cellosaurus.org/CVCL_1238) flags the proposed future model. [Gartrell, Figure 2A](https://pmc.ncbi.nlm.nih.gov/articles/PMC8571037/#F2) reports no detected EWSR1 translocation. Other fusion partners remain possible. These records cannot determine a substitute diagnosis.

## Audit trail and next checks

[References](references.csv) maps 69 citations to their locations. A receipt indicates the available source, with some comparisons confined to abstracts, metadata or the cited passage. The [component ledger](exclusions.csv) connects 14 Crossref objects to their matching article elements. None is a separate report. The [source archive manifest](sources.json) retains successful checks and failures. Crossref and PubMed yielded no linked public correction. Europe PMC, Semantic Scholar and OpenCitations yielded no citing records, with no incoming count in Crossref. OpenAlex returned 429 and the publisher review page returned 403. These are bounded checks. Recheck at synthesis.

Run `python -B check.py` offline for ledger and aggregate checks. Run `python -B check.py /path/to/raw` with the receipt-keyed archive, NumPy, SciPy, Pillow, openpyxl, python-docx and Poppler pdfimages to verify hashes and replay extraction, Cox likelihoods, figure measurements and comparator checks. No patient records are copied into this packet.

**Next verification.** Independently transcribe the score order, event strip and workbook alignment first. Then verify the seven clinical fits as a positive control and establish whether the Met labels refer to baseline disease. Seek the original input matrix, survival coding, score vector, calibration grouping and confidence-interval output through public releases. The panel remains exploratory.
