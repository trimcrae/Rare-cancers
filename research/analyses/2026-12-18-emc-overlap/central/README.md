---
id: DOC-EMC-CORE28-20261218
title: What does the 2025 EMC review establish?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Consolidate earlier comparisons and test remaining diagnostic and clinical claims.
scope: Tier 1 partial AI audit. Independent human review pending.
audience: [external reviewers, maintainers]
---

# What does the 2025 EMC review establish?

**Withhold the five-year recurrence range.** The [graphic](https://pmc-oa-opendata.s3.amazonaws.com/PMC12504171.1/432_2025_6316_Figa_HTML.jpg) attaches five years to 30–50%. The [text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) omits that horizon. Forty of 83 patients recurring over observation cannot establish cumulative incidence at five years. In the 41-person Bishop series, the ten-year local control estimates of 63% and 100% compare surgery alone with combined therapy. Selection and few events limit causal interpretation, particularly for distant spread.

- The [scapular case](https://pmc.ncbi.nlm.nih.gov/articles/PMC9052449/) cited for location is also a useful exception to Table 2. Focal desmin, absent INSM1 and positive CD117 occurred with EWSR1-NR4A3. Figure 3C labels TAF15 17q12, whereas the text gives 17q11.2. See the independent locus check below.
- Keep pazopanib response and median progression-free survival at trial level. The [earlier review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) describes an exploratory partner association. The [nivolumab combination study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) includes an EMC response. The contribution of each drug remains unknown.
- Retain the earlier cautions about repeated radiotherapy cases, chemotherapy courses versus patients, the trabectedin dose and absence of EMC controls, and discordant metastatic survival clocks. The 17.8 months cannot serve as an individual expected lifespan.

## Prior comparisons for this report

The 101 PMID and 28 DOI rows below count as prior checks once. Overlapping comparisons can concern the same underlying issue. Related entries under other reports, including record-57 and dosecheck-23, supply context only.

| Prior packet | IDs | Main coverage |
|---|---|---|
| [Review figures](../../2026-12-17-emc-sunitinib/reviewfig/checks.csv) | reviewfig-38–61, 72 | Figures, histology, genetics, local treatment and RT |
| [Panels](../../2026-12-17-emc-panels/review/checks.csv) | panrev-12–29, 32–41 | Presentation, prognosis, spread, biomarkers, trials and toxicity |
| [RT cases](../../2026-12-17-emc-outcomes/rtcases/checks.csv) | rtcases-01–34, 39–44 | Cases, differential, molecular claims, risk, guidelines and systemic outcomes |
| [Guidance](../../2026-12-17-emc-guidance/dosecheck/checks.csv) | dosecheck-41–44, 52–54 | Sites, sex and Table 4 designs |
| [Protocols](../../2026-12-18-emc-durations/protocols/checks.csv) | durations-14 | Response interval |
| [Courses](../../2026-12-16-emc-combination/courses/checks.csv) and [downstream](../../2026-12-16-emc-systematic/downstream/checks.csv) | courses-16, downstream-05 | Stability units and line of treatment |
| [Wounds](../../2026-12-16-emc-landmarks/wounds/checks.csv), [lung](../../2026-12-16-emc-safety/lung/checks.csv) and [spine](../../2026-12-16-emc-safety/spine/checks.csv) | wounds-28, thorax-02 and 11, spine-43 | Sites and metastasectomy |
| [Local](../../2026-12-17-emc-local/record/checks.csv) and [registry](../../2026-12-17-emc-registry/italian/checks.csv) | record-15–16, italian-38–46 | Margins, metastatic outcomes and trabectedin |
| [Reuse](../../2026-12-17-emc-treatment/reuse/checks.csv) and [trials](../../2026-12-17-emc-treatment/trials/checks.csv) | routebr-54, trials-38–47 | Regimens, series, lines and ablation |

[Additional checks](checks.csv) · [Remaining gaps](coverage.csv) · [Receipts](sources.json). Run `python -B check.py` with optional cached response directory. Full reading of the review leaves supporting studies and comparator details open. Revisit with primary tables, trial appendices, original image labels or corrected material.

## Which location should a reader use for TAF15?

[HGNC:11547](https://www.genenames.org/data/gene-symbol-report/#!/hgnc_id/HGNC:11547) lists **17q12**, the location shown in Figure 3C. The text and Table 3 reflect historically reported translocation bands. The [hg38](https://hgdownload.soe.ucsc.edu/goldenPath/hg38/database/cytoBand.txt.gz) and [hg19](https://hgdownload.soe.ucsc.edu/goldenPath/hg19/database/cytoBand.txt.gz) tables both place 35,822,833 in q12, matching the Swedish S3 coordinate for this partner. These checks do not refine any original karyotype. Preserve historic notation in quotations, identify the gene in searches and distinguish a modern locus from a reported breakpoint. The within-review difference remains provisional. See [receipts](../geis/sources.json).
