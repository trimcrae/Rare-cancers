---
id: DOC-EMC-DENOMINATORS-MODELS-20261217
title: Which diagnostic results belong to EMC?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Distinguish EMC specimens, people, images, molecular calls and reader assessments in mixed series.
scope: Twelve reports selected from the existing inventory, with focused source and citation checks.
audience: [external reviewers, maintainers]
---

# Which diagnostic results belong to EMC?

A five-class histology model identified 1,609 of 1,620 images labeled extraskeletal myxoid chondrosarcoma (EMC). The number of independent patients behind those images remains unknown. A different study recorded three negative MRI readings on each of five EMC controls. Those readings concern just five people.

This is an AI review. Human review remains **Pending** throughout. [Checks](checks.csv) separate mixed results from EMC observations. [Coverage](coverage.csv) maps sections to tests, including uncertainties, and [passages](passages.csv) records selected later uses. Counts across these studies should remain separate.

## Slides and images

[Five-class study, Figs 1–5 and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC9051062/) describes NR4A3 break-apart evidence for EMC in its imaging material. Development at Queen Mary used 134,217 training and 14,913 validation images. Testing used 7,238 images from United Christian. The pathologists read whole slides with limited clinical context. The investigators sampled more images from less common diagnoses, including EMC.

| Figure 1 matrix | EMC correct / actual | EMC correct / predicted | F1 | All correct |
|---|---:|---:|---:|---:|
| A, pooled slide entries | 42/50 | 42/43 | 0.903 | 244/350 |
| B, DenseNet-121 images | 1,611/1,620 | 1,611/1,629 | 0.992 | 6,790/7,238 |
| C, EfficientNet B3 images | 1,609/1,620 | 1,609/1,609 | 0.997 | 7,023/7,238 |

Both image recalls round to 0.99. EfficientNet made two more EMC misses but avoided the 18 false EMC calls in DenseNet. Its relative reduction in **overall** error against the slide matrix is about 90%. The nominal chi-square P values are small. The matrices cannot establish superiority over each individual reader or performance per patient. In Fig 3A the EMC biopsy recall bar appears slightly above excision. The claim about worse biopsy accuracy needs a definition and subgroup counts. Fig 4B reports an EMC ROC area of 1.0000 at displayed precision. A threshold error remains possible. Fig 5I–J illustrates activation without establishing the biological feature responsible.

The [ref 11 abstract](https://pubmed.ncbi.nlm.nih.gov/15998372/) supports the fusion family and uncertain differentiation. A [separate series, molecular findings](https://pmc.ncbi.nlm.nih.gov/articles/PMC4015728/) supports EWSR1 as a frequent partner. No partner can be assigned from the first study’s break-apart evidence alone.

## Imaging and diagnosis

| Report and location | What can be carried forward |
|---|---|
| [Indeterminate biopsy, Tables 2–3 and Fig 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11789853/) | Among 235 biopsied people, 66 had indeterminate preoperative findings. Four final resections in that group showed EMC. The seven preoperative label counts add to 65. The final labels and combinations of biopsy methods each account for 66. There is no allocation of missed treatments or local failures to those four. |
| [Optical coherence tomography, Tables 1–2 and Fig 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13781665/) | One named EMC in 20 specimens. Panel C says chondrosarcoma. Two further cases have only a generic extraskeletal label. The XML machine description adds retinal anatomy to A and B, absent from the authors’ caption. Table 1 has 13 primary presentations versus ten in Results. Three without residual neoplasia might explain a subset difference. |
| [MRI tail sign, Tables 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4082187/) | Each reader found zero tails among five EMC controls. The thirteen control rows reconcile to 11, nine and five positive readings. All six printed sensitivity and specificity intervals match the normal approximation at two decimals despite the exact binomial language. For reader C, 47/52 specificity gives 0.79–0.97 by equal-tail exact inversion against 0.82–0.98 printed. |
| [Diffusion texture, Study subjects, Table 4 and S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5510859/) | Two malignant EMC among 40 subjects. The released features identify malignancy only. Contrast at 57.199 captured 16 of 17 malignancies, so at least one of two EMC was detected. AUC 0.923 reproduces. Rounding inputs to four decimals before ranking resolves small energy and correlation differences. The [later nomogram, Methods ref 26 and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6427044/) reports 40 overlapping subjects and lists three ESMC across its two cohorts. Individual split assignments remain unknown. |
| [Two-class radiomics, Background and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6694512/) | EMC appears in the malignant differential and broad marker claim. Myxomas and myxofibrosarcomas account for all 56 participants. The [cited review abstract](https://pubmed.ncbi.nlm.nih.gov/25615761/) does not establish universal marker performance. [A FISH comparison](https://pubmed.ncbi.nlm.nih.gov/19775727/) reports detectable split signals with either probe in 15 of 18. |
| [Morphology, Results and Fig 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC12255337/) | Three EMC reported. Panels B and C illustrate cords and rhabdoid morphology. The NSE inset belongs to C. D shows myoepithelial carcinoma. The benign list sums to 67 and malignant entries to 44, versus 43 malignancies and 110 total. No evidence singles out the EMC count for correction. [Ref 15, Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC3362353/) supports diagnostic overlap. [Comparative pathology](https://pmc.ncbi.nlm.nih.gov/articles/PMC3371325/) cautions against relying on overlapping stains alone. |

For optical imaging the planned 28 videos plus two stills include mirrored material. Seven observers would give 210 ratings. The published 203 fit 13 positive and 16 negative items per reader, with 76 true positives and 86 true negatives overall. This reproduces the four diagnostic percentages and 162 correct ratings. Seven true negatives out of 17 versus 16 would also explain the first novice’s 41.2% versus 43.8% specificities. The reason for a possible omission remains unknown.

## Molecular observations

[TERT promoter study, Results, Table 1 and additional file S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4022359/) reports **zero of eight EMC** with either hotspot. Workbook rows 282–289 agree. The workbook has 343 keyed observations against 341 reported. Two other histologies each have one extra record. The first sheet lacks the described fusion column and S2 describes myxoid liposarcoma.

The mixed cohort has 36 mutations. The opening text gives 32 C228T and three C250T. The subsequent diagnostic breakdown implies 34 and two. Table 1 and S1 agree on 33 and three, including C250T for the only positive synovial sarcoma. These comparisons exclude cell lines. Retain the concordant tabulations provisionally and confirm the analysis export.

A [later review, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5977181/) groups 12 EMC observations below 5%. The eight above, three in [ref 49, Table 1 footnote](https://pmc.ncbi.nlm.nih.gov/articles/PMC3625331/?report=classic) and one in [ref 53, Table I](https://www.spandidos-publications.com/10.3892/mco.2015.674) all tested negative. This reconciles the review. Cross-archive independence remains uncertain.

## Four existing partial audits

- [Postoperative MRI, Tables 2–3 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC10119252/) has four EMC patients, including two with postoperative thigh disease under a combined residual or recurrent endpoint. The 33/64 composition statistic and the lesion exclusions have different units. Discussion refs 18 and 26 share a [notice of redundant publication](https://pubmed.ncbi.nlm.nih.gov/25763749/). Treat those reviews as linked background. Retain [the earlier diffusion checks](../../2026-12-16-emc-recurrence/diffusion/checks.csv).
- [MRI and RNA, Table 1 and Fig 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11161510/) places all six EMC in training and four in the paired RNA sample. The two illustrated outcomes concern other histologies. See [cohorts](../../2026-12-17-emc-checkpoint/hucohorts/checks.csv), [validation](../../2026-12-17-emc-guidance/huvalidation/checks.csv) and [composition](../../2026-12-17-emc-intervals/radiation/checks.csv).
- [Early-phase trials, Table 1 and Study population](https://pmc.ncbi.nlm.nih.gov/articles/PMC10150251/) names one EMC in 75 people with no prior systemic therapy. The subgroup medians cannot be attached to that entrant. Four generic extraskeletal diagnoses in the footnote supply no further confirmation. Preserve possible overlap with other trial reports in [smart](../../2026-12-16-emc-safety/smart/checks.csv) and [phase](../../2026-12-16-emc-safety/phase/checks.csv).
- [GENIE, section 4.2.1 and Supplementary Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9890057/) lists one NTRK-positive EMC in the bone group. Its gene and sample origin cannot be resolved from totals. Sixteen EMC samples do not establish sixteen patients. Separately the ten soft-tissue histology counts add to 34 for 28 NTRK-positive people. The underlying patient and sample crosswalk remains unverified.

## Limits and replay

The public material was examined for EMC claims. The remaining mixed analyses were checked where needed for interpretation. No linked correction surfaced in Europe PMC core metadata for the twelve main articles. Citation lists were compared with available archived full texts by cited identifiers. [Passages](passages.csv) represents that subset. Notice and citation coverage remain incomplete. Source abstracts remain the limit for the Hisaoka and Baheti references. The five-class study, two-class background claim and GENIE analysis need further source checks. Public metadata, archived versions, supplements and image hashes appear in [sources.json](sources.json).

Run `python -B check.py` for ledger and arithmetic checks. With a local cache named by the receipt keys, run `python -B check.py /path/to/raw` to verify hashes and replay the XML and workbook checks. Figure matrices were transcribed manually. No participant identifiers or source images are included here.

For independent review, first compare the original confusion matrices and reader allocation with case-level counts if available. Then reconcile the promoter variant export and eligibility of the two additional records against Table 1. Keep human verification pending.
