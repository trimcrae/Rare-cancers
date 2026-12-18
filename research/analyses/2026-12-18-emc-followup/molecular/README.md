---
id: DOC-EMC-MOL32-20261218
title: Which findings support the EMC diagnoses?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Separate observed clinical events, imaging labels and the molecular evidence for three EMC reports.
scope: One complete AI report audit and two partial AI audits. Independent human verification pending.
audience: [external reviewers, maintainers]
---

# Which findings support the EMC diagnoses?

[Guo et al., pp. 2–6](https://link.springer.com/content/pdf/10.1007/s12672-026-05818-z.pdf) report two positive NR4A3 break-apart assays. Neither assay identifies a partner. The woman treated with wide excision and radiation had no documented recurrence or metastasis at 15 months. After simple excision with indeterminate margins, the man had **two events at six months**. Pathology supported local recurrence and a separate ipsilateral thigh metastasis. His 27 months of follow-up start after repeat surgery. Feeling well on a later call cannot establish disease control. The authors appropriately avoid attributing the difference to radiotherapy.

The [publisher image](https://media.springernature.com/lw685/springer-static/image/art%3A10.1007%2Fs12672-026-05818-z/MediaObjects/12672_2026_5818_Fig1_HTML.png) shows a darker knee mass in C and a bright one in D. [Figure 1](https://link.springer.com/article/10.1007/s12672-026-05818-z) describes C as high signal and D as relatively low signal. The fat and marrow appearance also suggests a possible reversal. Reference tissues and windowing matter. Obtain a radiologist's assessment and original sequence labels before changing a panel assignment.

## Two different HSPA8 fusions

[Urbini et al.](https://pubmed.ncbi.nlm.nih.gov/28383167/) report HSPA8–NR4A3 with FISH confirmation. [Barresi et al.](https://link.springer.com/article/10.1007/s00428-025-04352-7) report a methylation classifier score of 0.99 for EMC and [HSPA8–NR4A2](https://link.springer.com/article/10.1007/s00428-025-04352-7/figures/2). Retain the latter as an author-classified exception outside a strict NR4A3-positive set. Shared HSPA8 cannot establish patient overlap. No clinical timeline could be recovered for either report.

**Barresi's [Figure 1](https://link.springer.com/article/10.1007/s00428-025-04352-7/figures/1) assigns B to both H&E and synaptophysin.** D could be the intended panel. The [antibody list](https://static-content.springer.com/esm/art%3A10.1007%2Fs00428-025-04352-7/MediaObjects/428_2025_4352_MOESM1_ESM.docx) does not settle that assignment. Check the original stain key before citing a specific panel. The discrepancy affects illustration of the phenotype and leaves the RNA finding intact.

[Figure 3](https://link.springer.com/article/10.1007/s00428-025-04352-7/figures/3) shows 41% of variance across two axes. [GSE98894](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE98nnn/GSE98894/matrix/GSE98894_series_matrix.txt.gz) identifies nearby AC277 as a small-intestinal tumor sampled in the liver. The comparator file has 212 samples across nine site and specimen groups. The plot permits a qualitative resemblance to pancreatic tumors but leaves the distance metric, index expression data and comparative class assignment unresolved.

## Coverage and next step

The [checks](checks.csv) and [coverage](coverage.csv) extend [link28-07–09](../../2026-12-18-emc-overlap/geis/checks.csv). Prior comparisons include [Flucke and Agaram](../../2026-12-17-emc-sunitinib/reviewfig/checks.csv), [imaging](../../2026-12-17-emc-completion/images/README.md), [variants](../../2026-12-18-emc-precision/variants/README.md) and [Fice](../../2026-12-17-emc-local/fice/checks.csv). [Fice](https://pmc.ncbi.nlm.nih.gov/articles/PMC8891938/) and the [ESMO guideline](https://ora.ox.ac.uk/objects/uuid:fc4deac2-fbe3-4778-810e-cd7de0be73c7/files/m9575d62de056fb6cea68e826bd95ae79) were also examined directly. Guo's ref 21, [NCCN Insights](https://doi.org/10.6004/jnccn.2025.0058), is a possible additional contextual lead for synthesis. The abstract alone cannot settle its EMC relevance.

Crossref update queries returned zero on 18 December 2026. [Receipts](sources.json) distinguish publisher previews, blocked pages and original files. The original Guo PDF includes the full table and caption despite later standalone page failures. Run `python check.py` offline or supply the retained raw directory as its argument to validate file hashes and comparator metadata. Keep both HSPA8 audits open for full texts, linked passages, quantitative assays and outcome data. No standalone paper is warranted by these checks. Reassess the teaching implications if original panel keys or public corrections become available.
