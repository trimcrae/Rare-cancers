---
id: DOC-EMC-OUTCOMES-LUNGSCORE-20261217
title: What can the lung nodule curves and the obstructed airway case tell us?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconstruct four diagnostic curves, time an airway response and separate canine evidence from human EMC.
scope: A mixed surgical cohort, one human airway case and three distinct nonhuman reports.
audience: [external reviewers, maintainers]
---

# What the lung reports can support

**The CT size threshold would miss many malignant nodules in this surgical series.** The denominator is critical. [Tetta et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7230600/#jcm-09-01209-t001) identifies five people with extraskeletal myxoid chondrosarcoma (EMC) among 71 operated patients. Table 2 counts 160 resected nodules across many sarcomas. No results link the five people to their own measurements. The study cannot estimate an EMC patient's chance that a newly found small nodule is malignant or the benefit of immediate surgery.

## A conditional reconstruction for the human reviewer

[Figure 3B, page 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC7230600.1/PMC7230600.1.pdf#page=8) labels 5.60 mm at specificity 0.81 and sensitivity 0.64. If these are ordinary full-sample proportions rounded to two decimals, enumeration gives only one table compatible with 139 malignant and 21 benign lesions.

|Side of size cutoff|Malignant by pathology|Benign by pathology|Total|
|---|---:|---:|---:|
|Positive|89|4|93|
|Negative|50|17|67|
|Total|139|21|160|

Fifty of those 67 negative calls would therefore be malignant. These counts are **derived**. The authors alternate between greater than and at least 5.6 mm. Raw diameters, equality handling, lesion clustering, missing values and actual weights matter. Table 2 independently gives 44 malignant among 59 nodules up to 5 mm, and 95 among 101 larger ones. That comparison gives 1.26 times the proportion malignant and 5.40 times the odds. Table 3's 9.22 is an adjusted odds ratio described per 5 mm in the prose, a different comparison. No risk multiplier or decision threshold for EMC follows.

### A third reading of the red curve

The [earlier report checks](../../2026-12-16-emc-safety/nodules/checks.csv) found a mismatch between CT-only labels. They remain part of this audit. We tested a possible resolution by measuring the drawn lines independently of the labels. Area under a receiver operating characteristic curve (AUC) measures discrimination. A perfect ranking scores 1, chance ranking averages 0.5.

|Page 8|Printed in plot|Area from trace|Caption|
|---|---:|---:|---:|
|A clinical only, blue|0.70|≈0.695|0.70|
|A CT only, red|0.75|≈0.783|0.81|
|A combined, green|0.92|≈0.919|0.92|
|B size, blue|0.759|≈0.759|No value|

**The two labels and red trace still disagree.** The Results also give 0.75. The drawn area lies within the printed 0.70–0.79 confidence interval. A validation adjustment or a different weighting or model specification could separate apparent and reported performance. These results do not identify which estimate to adopt. The combined model still ranks first on all readings. Count the discrepancy once under `nodule-auc`.

- [roc.csv](roc.csv) approximates each rising or horizontal segment from the native figure on a grid of 21 benign and 139 malignant nodules. FP and TP denote cumulative false and true positives. Vertical joins have zero width. Add trapezoids and divide by 21 × 139. This describes the drawing, without reconstructing individual risk scores.
- From the top left in the native PDF image, panel A spans x 159–927 and y 772–92. B spans x 255–820 and y 1601–1036, using the 1 and 0 specificity ticks. For each false-positive bin midpoint, a pixel of the correct dominant color appeared within one horizontal and three vertical pixels for all 84 samples. This checks alignment, without claiming exact breakpoints.
- A second integration uses only red pixels at columns 160–926. Exclude label space and columns with over four pixels of vertical extent. Across 749 readable columns, mean height divided by axis height is 0.782. Allowing two pixels of vertical shift and any values in the other 19 columns gives about 0.760–0.790 with this calibration. This is a sensitivity check, never a sampling interval.
- [interactions.csv](interactions.csv) transcribes Figure 4. All 24 points are inside their intervals. The high odds ratio 28.6 is for residual gross tumor and a new nodule. No pooled combination of growth and new onset was recovered. The reference to early thin-section CT in Discussion points to [primary tumor MRI after unplanned excision](https://pmc.ncbi.nlm.nih.gov/articles/PMC5180207/), a different question.

## The airway had already reopened before radiation

[Mizushima et al., pp 625–627](https://www.jstage.jst.go.jp/article/internalmedicine1992/37/7/37_7_625/_pdf) documents an untreated right lung mass for approximately five years before severe right main bronchial obstruction. The bronchial biopsy was reported as EMC. The original buttock histology appears in Figure 1. Molecular confirmation is unknown.

1. Three laser and forceps procedures opened approximately 90% of the lumen by September 1992. Forced vital capacity increased from 0.76 to 1.60 L and one-second forced expiratory volume from 0.60 to 1.30 L. Both changes come before irradiation. The October 10 bronchoscopy shows residual tumor.
2. The reported 78 Gy course ran from December 7, 1992 to February 9, 1993. Figure 3B is dated February 4, five days before completion. Comparing it to July conflates both treatments.
3. In 1997, Figures 2C, 3C and 4 support sustained right main bronchus control. The right upper branch remained closed, possibly from adhesion. A new left lesion was reported by imaging. Death in July was attributed to old age. The series of observations supports local benefit after combined care. It leaves the contribution of radiation alone uncertain.

The [later discussion on p 958](https://doi.org/10.4172/clinical-practice.1000433) compresses the airway sequence. This is the same passage as [italian-34](../../2026-12-17-emc-registry/italian/checks.csv). Keep the earlier mechanical relief visible when describing the later radiation result.

## Nonhuman reports kept separate

- [Kojima et al., p 1048 Table 2](https://www.jstage.jst.go.jp/article/jvms/74/8/74_11-0555/_pdf#page=4) groups three dogs under reference 19. The previous 11 average 8.11 years. Including the index puppy gives 7.47 years and reproduces the sex, breed and lung counts. Neither gives 7.8 years from displayed ages. The pulmonary origin was inferred. A separate human comparison on p 1046 quotes 65–78% ten-year survival. [Reference 12](https://pubmed.ncbi.nlm.nih.gov/12599237/) reports 88% ten-year overall survival. Verify the range's intended studies and endpoints.
- [Takayasu et al., pp 105–111](https://www.jstage.jst.go.jp/article/jjvd/22/2/22_16-005/_pdf) reports recurrence and pulmonary metastases at 15 months after cutaneous surgery. Table 2 assigns two positive markers to the 50–75% bin where prose says over 75%. Figure 5D depicts the junction referenced as 4D. The rat comparison points to the dog report instead of [the rat analogy](https://pubmed.ncbi.nlm.nih.gov/17676526/). The [IARC catalog](https://publications.iarc.who.int/Book-And-Report-Series/Who-Classification-Of-Tumours/WHO-Classification-Of-Tumours-Of-Soft-Tissue-And-Bone-2013) resolves edition numbering.
- [Cruz et al., pp S27–S29](https://pmc-oa-opendata.s3.amazonaws.com/PMC13666548.1/PMC13666548.1.pdf) includes an explicit **format update only** dated May 21, 2026. Keep that separate from scientific corrections. The reported canine diagnosis follows necropsy. The older dog source and a [feline mesenchymal case](https://pubmed.ncbi.nlm.nih.gov/15842543/) do not establish molecular confirmation for this animal.

## Scope and replay

This AI reading extended [the initial question](plan.txt) along the pulmonary case and veterinary citation chain. Human verification is pending for all five reports. [Coverage](coverage.csv) includes the earlier 24 nodule checks. [Checks](checks.csv) adds comparisons, [references](references.csv) maps bibliography positions, and [passages](passages.csv) separates retrieved text from citation edges. Underlying sources vary from full reports to abstracts and bibliographic context. Entries marked unresolved preserve those limits. No complete downstream search or independent pathology assessment is implied. No separate article supplements or linked trials were evident. Crossref update searches found no linked records, including for the inline format change.

Run `python -B check.py` here for offline ledger and calculation checks. Add the local raw directory as an argument for SHA-256, source text, PDF and curve checks using Poppler and Pillow. [Receipts](sources.json) give original URLs and hashes for retrieved files. Unsuccessful routes lack a hash. Raw source material stays outside the repository.

**Next step.** Independently trace Figure 3A blinded to the labels, then seek the model outputs or a validation description explaining the red trace. For the airway case verify dates against both the captions and the text and check the [whole lung report](https://pubmed.ncbi.nlm.nih.gov/36944557/) for subsequent treatment attribution when its full passage is available.
