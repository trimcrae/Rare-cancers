---
id: DOC-EMC-REGISTRY-JSERIES-20261217
title: What the Japanese registry and its cited sources can establish
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Complete the 171-person registry audit, test the supplement and trace recurrence and treatment claims.
scope: Masunaga 2025, its 37 references and selected passages in the 2021 ESMO guideline. AI only.
audience: [external reviewers, maintainers]
---

# What did the 171-person registry measure?

**Among 29 people who presented with distant spread, 27 had lung involvement.** This means at least 14 of the 16 who received drugs for advanced disease and at least 11 of the 13 others had lung metastases. [Masunaga et al., pp 6–7](https://link.springer.com/content/pdf/10.1186/s13018-025-06245-6.pdf) report six people with lung metastasectomy. There are no separate lung measurements or treatment outcomes for those six. Survival from diagnosis cannot tell us whether the drugs shrank the lung lesions or how patients would have fared without surgery.

[New comparisons](checks.csv) · [Coverage](coverage.csv) · [References](references.csv) · [Earlier 28 checks](../../2026-12-16-emc-systematic/registry/checks.csv) · [Source receipts](sources.json)

## What needs changing in summaries of local recurrence?

- **Trunk location.** [Discussion, p 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC12398172/) cites references 13, 21 and 29 for a greater chance of local recurrence in the trunk. [Oliveira, reference 29](https://www.nature.com/articles/3880161.pdf), explicitly excluded local recurrence from survival analysis because only three events occurred (p 903). Table 2 on p 901 and Results on p 905 place those events in thigh or knee tumors. Keep this source for its separate finding on size. [Drilon, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) compares extremity to all other sites. The [Ogura abstract](https://pubmed.ncbi.nlm.nih.gov/22678528/) does not resolve the more specific claim. This is a citation problem. The registry's own site association concerns death from EMC.
- **A five-year risk as high as 59% after wide resection.** The low end of the recurrence-free range in the Background appears consistent with rounding [Gusho's 41.4% recurrence-free survival](https://pubmed.ncbi.nlm.nih.gov/35962783/). The abstract gives 25 tumor relapses and 18 locoregional recurrences among 60 people. It leaves unclear whether 41.4% refers to local relapse alone or pertains specifically to wide resection. Withhold the upper risk bound until the method, patients and curve are available. The comparison with other soft-tissue sarcomas also needs a comparable group.
- **Radiation comparisons that check out.** Drilon Table 2 gives nine local recurrences in 22 with radiation and 18 in 51 without. Two-sided Fisher testing gives P = 0.792. [Bishop's report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) gives ten-year local control of 100% versus 63% with P = 0.004. A crude recurrence fraction and a ten-year survival calculation address different questions. Selection and follow-up may differ. See [the independent margin analysis](../margins/README.md).
- **Guideline context.** [ESMO 2021, p 1351](https://scholarlypublications.universiteitleiden.nl/download/1887/3274148/1?col=81522199330002711) includes EMC among cancers gaining the greatest benefit from radiation. [Reference 25](https://pubmed.ncbi.nlm.nih.gov/30384013/) highlights myxoid liposarcoma, vascular sarcoma and myxofibrosarcoma in its abstract. [Reference 26](https://pmc.ncbi.nlm.nih.gov/articles/PMC7318349/) studied solitary fibrous tumors. The comparative ranking for EMC is unverified. Seek the complete reference 25 subgroup analysis. Page 1356 also describes pazopanib use from first line. [The cited EMC trial](https://pubmed.ncbi.nlm.nih.gov/31331701/) shows activity. Verify actual prior lines before describing its participants as uniformly untreated. The guideline predates the Japanese paper.

## The supplementary results can be reproduced under a plausible model

[Supplementary Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12398172.1/13018_2025_6245_MOESM1_ESM.docx) relates deaths from EMC to primary site and development of metastases in 134 people who had surgery without initial distant spread. The latter event can happen after diagnosis. This analysis cannot provide a prediction using only information known at diagnosis.

We looked for a counterexample to the concern that a printed zero for upper limb invalidates the other two odds ratios. **A compatible set of aggregate counts exists.** The following hypothetical totals were chosen after seeing the estimates. They are a mathematical check and must never be extracted as observed data.

Assume ordinary unweighted logistic regression with an intercept and the terms shown, no interaction, model-based errors and a two-sided normal interval. Let the upper-limb coefficient tend to minus infinity, as it could with no upper-limb disease deaths. Those observations then contribute vanishing information to the remaining coefficients.

- Assign the 39 subsequent metastases across the 79 lower-limb, 14 upper-limb and 41 trunk cases as 21, four and 14. Suppose seven of the nine deaths involved trunk disease and eight involved later spread. Two distinct sets of cell counts obey those margins. No unique joint distribution follows.
- Fitting the remaining score equations reproduces the reported trunk odds ratio of 8.52 (95% interval 1.50–48.36, P = 0.016) and distant spread odds ratio of 26.26 (2.99–231.04, P = 0.003). This does not validate the printed upper-limb P, convergence, variable selection or the interpretation of a variable omitted from the table.
- Changing one hypothetical surviving lower-limb case without spread to a death changes the two fitted odds ratios to 5.18 and 12.24. This illustrates sensitivity to sparse outcomes. No missing death is alleged.

## What the three figures can and cannot resolve

[Figure 2 on p 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC12398172.1/13018_2025_6245_Fig2_HTML.jpg) shows time since surgery. The treated red curve has one visible fall around 91 months to about 67%. A single event among three people at risk would give this drop. Two tied events among six would also work. Under logit-transformed Greenwood limits, the first gives approximately 15–96% and the second 27–92%. The first fits the shading to within eight pixels in the PDF image. A second recurrence could then lie beyond the ten years displayed. The authors do not specify the shading method or provide risk tables. The graph P = 0.356 and regression P = 0.365 need not coincide.

We also challenged [the earlier reading of Figures 1 and 3](../../2026-12-13-emc-trials/japan/README.md). Assume ordinary Kaplan–Meier from diagnosis without delayed entry, one event at each distinct visible fall, and no missed steps during the first five years. Condition on the late fall near month 99 representing one death among six, three at risk per group, as compatible with both plots. Use logit Greenwood intervals and nearest rounding to one decimal percent. The paper does not specify all these conventions.

1. At the first six deaths in the metastatic group, the treatment curve falls first, second, third and fifth. Enumerating strictly decreasing integer risk counts for those four falls gives 16, 15, 13 and 10 as the only match to the five-year estimate and both confidence limits. The corresponding untreated pair is 12 and seven.
2. The total number at risk at the third death can then be at most 13 + 13. At the fourth it can be at most 12 + 12. Of two pooled sequences matching the printed estimate and limits, one needs 27 at the third and the other 25 at the fourth.
3. This very small difference is sensitive to precision. Hypothetical risk counts of 29, 28, 26, 24, 21 and 14 give 75.87% (54.79–89.08%) versus the printed 75.8% (54.7–89.1%). Extending this example through the plotted later falls with an untreated death outside the display after the treated risk set is empty gives a log-rank P within 0.001 of Figure 3. No material change or substitute estimate follows. Ties, a different estimation method or a different event interpretation require a new test.

## Coverage and replay

The earlier count, model, reference and version checks stand with the limitations recorded there. The registry's inclusion rule excluding short follow-up could affect early survival. The handling of early deaths remains unknown. The [WHO contents](https://publications.iarc.who.int/download/ToC_STB5.pdf) support the chapter at pp 303–305. No relevant entry was identified in the [posted corrigenda](https://publications.iarc.who.int/download/STB5%20Corrigenda%20doc_2024-07-08.pdf). PubMed and Crossref checks identified no linked update to the registry paper. One [later reference](https://pubmed.ncbi.nlm.nih.gov/41930936/) was identifiable in Crossref, but its use in the text remains [unavailable](passages.csv). No inference of repetition.

Run `python -B check.py` with NumPy and SciPy. Add the local receipt directory as the first argument to verify hashes, figures, primary table comparisons, source text and bibliography with PyMuPDF. When run inside the research collection this also calls the earlier registry checker. The source log combines December 16 cached material with December 17 retrievals. The numeric PMC link attempted for ref 9 was malformed in the metadata. The publisher PDF route yielded HTML. Verify intervals and article references independently. No human verification yet. Clarify the treatment categories, plot risk sets and model handling before any clinical synthesis.
