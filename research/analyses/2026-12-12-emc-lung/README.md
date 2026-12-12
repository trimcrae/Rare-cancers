---
id: DOC-EMC-LUNG
title: EMC lung metastases and pazopanib response
kind: memo
status: live
date: 2026-12-12
last_verified: 2026-12-12
purpose: Distinguish the evidence for site, metastatic spread and treatment response.
scope: Public human data on biopsy location, metastasis and pazopanib response in sarcoma.
audience: [external reviewers, maintainers]
---

# What can lung metastases tell us about pazopanib response in EMC?

**Research update · 12 December 2026 · Exploratory results, unsuitable for treatment decisions**

The strongest lead is a broad pattern of gene activity that appears in lung biopsies and tracks outcomes in one other sarcoma study. **We cannot yet tell whether it reflects drug sensitivity, where tissue was sampled, or how well that tissue was measured.** The narrower group of genes involved in blood vessel growth behaves differently. It tracks cells lining blood vessels even among samples taken outside the lung.

That distinction matters for extraskeletal myxoid chondrosarcoma (EMC). Cancer in the lung, a biopsy taken from the lung, and a tumor that will later spread to the lung are three different observations. A tissue sample can include tumor cells, normal lung cells, blood vessels and immune cells. The RNA measurement combines their activity.

**Recommendation.** Keep the broad list fixed for the next independent test. Make measurement quality, biopsy location and blood vessel content explicit comparisons. Defer a prediction tool and a standalone treatment-response paper. The public evidence supports a research question, with no basis for choosing or withholding pazopanib.

## What the original trial tells us

In the [2019 phase 2 trial](https://pubmed.ncbi.nlm.nih.gov/31331701/), 26 people received pazopanib and four of 22 evaluable patients had a formal objective response. The [public supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf) contains a smaller RNA comparison. Five tumors shrank by some amount and five did not. One of the five that shrank still counted as stable disease under standard scan criteria.

I used all ten vascular signaling genes printed in Figure 2C to make a simple score. Each of the five tumors that shrank scored above every tumor that did not. The result held within the eight tumors with the more common EWSR1 fusion partner. FLT1 and FLT4 each separated the groups individually. **These genes were selected using the same ten tumors.** Even a perfect separation here gives no estimate of future performance. Using formal partial response versus all other outcomes gave 22 of 24 comparisons. [Case-level numbers, omissions and definitions](figure/README.md)

![One point per tumor in the original trial and the four separate EMC biopsies](site.png)

The key missing information is which tissue supplied the original RNA. The [protocol and evidence review](trial/geis-review.md) found that the study planned protein measurements in primary tumors. If all ten RNA samples came from primary tumors outside the lung, an imbalance in lung biopsies cannot explain the trial result. The public supplement does not settle this. Access to the complete subscription article was unresolved. The sponsor's stated five-year data-sharing window on the last page of the supplement has elapsed. This analysis does not challenge the clinical responses observed in the trial.

## Does the pattern follow the site of the biopsy?

The first four genes in Supplementary Table 2-1 help produce surfactant, which keeps air sacs in the lungs open. They prompted this analysis. Of 199 genes mapped to the GTEx normal tissue reference, 41 had their highest median activity in lung. Of those, 40 were higher in the trial group whose tumors shrank. Excluding those first four genes still left 36 of 37 pointing that way.

For each list, a higher score means the biopsy more closely matches the published direction of gene activity. The table counts how often a lung biopsy outscored a soft tissue biopsy. **Four EMC donors give four comparisons, and 40 other donors give 319 comparisons.** The pairs reuse people. These fractions are descriptive and do not measure prediction accuracy.

| Source in the same trial | Genes in MET500 | EMC, 2 lung × 2 soft tissue | Other SARC records, 11 lung × 29 soft tissue |
|---|---:|---:|---:|
| Table 2-1, broad gene list | 197/200 | 4/4 | 274/319 (85.9%) |
| Broad list after removing every normal lung peak | 156 | 4/4 | 272/319 (85.3%) |
| Table 2-4, blood vessel formation | 52/52 | 3/4 | 234/319 (73.4%) |
| Table 2-7, partial response versus progression | 159/200 | 3/4 | 256/319 (80.3%) |
| Figure 2C, ten vascular signaling genes | 10/10 | 2/4 | 219/319 (68.7%) |

The highest ten-gene score in EMC came from soft tissue. Both people sampled in soft tissue had lung involvement in their clinical histories. These four samples answer a question about specimen location. They have no linked pazopanib outcomes here. [Scores](results/EMC_scores.csv) · [Ten-gene scores](results/figure_EMC_scores.csv) · [Individual expression examples](results/four_EMC_examples.csv) · [Methods and checks](methods.md)

### Three ways the site hypothesis could be wrong or incomplete

* **Diagnosis and organ mix.** Across six diagnosis codes with both biopsy locations, five favored lung for the broad list. Only three favored lung for the 52-gene vascular list. This corrects an earlier pilot description of four. Across other cancer types, skin and marrow biopsies also often scored high. [Within-diagnosis checks](results/strata.csv) · [Other organs](results/organ_controls.csv)
* **Progression and tissue processing.** In [osteosarcoma](independent/README.md), all ten lung metastases scored above all 28 local specimens on the broad list, including four same-person comparisons. Yet local tumors from people with a history of lung spread were higher in just 100/196 comparisons with local tumors from people without recorded spread. In [breast cancer](results/paired.csv), 7/9 people had a higher broad score in lung than in their other metastases. This fell to 5/9 after removing normal lung peaks. Cancer evolution, treatment and processing could contribute.
* **Blood vessels and tumor cells.** In [normal single-cell data](cell/README.md), the broad pattern was strongest in cells lining lung air sacs. The ten-gene pattern favored blood vessel lining cells in 28/28 eligible tissue datasets. An independent set of genes chosen in 27 nonlung tissues tracked the ten-gene score even within 29 other soft tissue biopsies (rank correlation 0.81, versus 0.07 for the broad list). This cannot identify which cells produced the RNA in a patient's tumor. [Two EMC cultures](models/README.md) also expressed some vascular genes, including VEGFA and VEGFC, without a consistent four-gene surfactant pattern.

## Can primary EMC tumors tell us who will develop metastases?

[Hofvander and colleagues' public data](hofvander/README.md) yielded nine primary EMC tumors after overlap and recurrence checks. Six had follow-up and only two recorded later metastases. The metastatic organs were unspecified. The broad score was higher for the earlier event in six of eight usable comparisons, with the same patients counted repeatedly. Tumor size alone did almost as well where sizes were available. **Two events leave this question open.**

A [separate analysis of 75 EMC specimens](othersites/README.md) found lung sampling in 15/62 EWSR1 and 1/12 TAF15 cases with known tissue labels. This is too imprecise to establish a difference. These data supply no linked gene abundance or drug response. The review records additional screened cohorts and unresolved sample labels.

## Did either pattern carry over to other people taking pazopanib?

[One separate study](drug/README.md) provided expression data and outcome labels for 23 patients with other sarcomas. The study classified 13 as responders and ten as nonresponders. Its definition included six months without progression or a recorded maximum change in size of zero or less. Only 23 of 39 treated people yielded usable RNA. The study retained a larger proportion of responders, who also tended to be in better general health.

| Question in these same 23 people | Result |
|---|---:|
| Did the ten-gene score rank responders higher? Primary check | 56.5% of pairs |
| Did the broad list rank responders higher? Secondary check | 116/130 (89.2%) |
| After dropping genes that peak in normal lung | 111/130 (85.4%) |
| Restricting the broad list to probes detected above background in at least 80% of samples | 94/130 (72.3%) |
| Did the responder have fewer array signals above background? | 107/130 (82.3%) |

![Outcome groups, scores and array signal counts in 23 patients with other sarcomas](drug/quality.png)

The broad pattern held in 9/9 same-diagnosis pairs and 30/31 same-slide pairs, with just three pairs matching both. It weakened under several measurement checks and did little to distinguish 16 sensitive or resistant cell lines. The ten-gene pattern did better in those cell lines. [Full results including controls and discrepancies](drug/README.md)

This finding deserves a separate test with stronger information on how the samples were collected and processed. It might reflect technical differences, baseline disease behavior or genuine treatment-related biology. Both patient studies lack an untreated or alternative-treatment group. Another [trial in a different sarcoma](dfsp/README.md) supplied all ten genes for 20 baseline tumors without linked individual outcomes in the public deposit.

## What would change the decision?

1. **First priority for newly released public data.** Look for a patient-level link between pretreatment RNA, biopsy organ, specimen quality, diagnosis, fusion partner, performance status and outcome. Analyze every eligible EMC case separately. Compare the frozen broad and ten-gene scores against sample quality alone. Keep formal response, any shrinkage and time without progression separate. A treatment comparison is necessary to distinguish drug-specific benefit from a generally slower disease course.
2. **Resolve the original trial samples.** Even a count of lung versus other tissue by shrinkage group could rule out the simplest sampling explanation. If sites overlap, compare within site and check vessel content by an independent measurement. If site perfectly tracks response, these ten cases cannot disentangle them.
3. **Keep spread risk separate.** Reopen the primary-tumor question when more EMC cases have documented time to lung metastasis, follow-up, size and grade. Do not train an AI classifier on two observed events. Automated extraction can help find new specimen links, with human verification against the original records.

No new collaboration is needed to replay this work. [Reproduction guide and data sources](methods.md) · [Decision history](decisions.md) · [Study search log](trial/geis-search.json) · [Additional source checks](sources.json)
