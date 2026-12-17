---
id: DOC-EMC-REGISTRY-ITALIAN-20261217
title: What shrank during treatment and which survival comparison was significant?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Separate measured local response, symptom relief, lung findings and survival claims in a case and a citing review.
scope: Full AI audit of Filannino et al. and selected comparisons from Remiszewski et al. Human verification pending.
audience: [external reviewers, maintainers]
---

# What shrank during treatment and which survival comparison was significant?

**The clearest measured improvement was in a gluteal mass.** A person with metastatic extraskeletal myxoid chondrosarcoma (EMC) received four courses of radiation at different sites while taking trabectedin. The [2018 case, pp 954–956](https://zenodo.org/records/14456060/files/fulltext.pdf#page=2) describes a large local reduction and relief of breathlessness. The last dated scan describes stable lung nodules and larger lymph nodes in the chest. An additional survival claim in a [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) concerns a different, mixed study. It needs qualification.

[46 comparisons](checks.csv) · [Section coverage](coverage.csv) · [36 reference checks](references.csv) · [Versions and citing passages](passages.csv) · [Source log](sources.json)

## A treatment claim in the 2025 review

The **Systemic palliative therapy** paragraph citing Morioka twice (reference 76) and Filannino once (29) describes overall survival with supportive care as “significantly shorter.” The [2016 trial subgroup, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) shows shorter observed median survival. It gives no statistical test of that overall survival difference. Only two participants had EMC, both treated with trabectedin. The other six had mesenchymal chondrosarcoma, including **all three** who received supportive care alone.

| Endpoint in the mixed subgroup | Trabectedin median, 5 people | Supportive care median, 3 people | Reconstructed two-sided log-rank P |
|---|---:|---:|---:|
| Overall survival | 26.4 months | 6.4 months | 0.138 |
| Progression-free survival | 12.5 months | 1.0 month | 0.017 |

For the [eight published rows](survival.csv), T denotes trabectedin, B supportive care, EMCS extraskeletal myxoid and MCS mesenchymal disease. An event value of zero denotes a censored observation. The two treated survival observations at 19.2 and 23.0 months are censored. The supportive-care censoring at 0.5 months belongs only to progression-free survival. The ordinary log-rank calculation compares observed with expected events at each death or progression time using the risk sets immediately beforehand and the single-event hypergeometric variance. No event times tie within either endpoint.

We tried to overturn the result. Weighting by the size of the risk set gives P = 0.128 for overall survival. Reassigning the three labels among eight rows gives a statistic at least as large in 8 of 56 splits for survival and 2 of 56 for time without progression. This checks sensitivity to small samples. It assumes exchangeable labels for illustration and cannot recover the randomization scheme. Neither comparison estimates a treatment effect for EMC. A small group and subsequent treatment after the trial further limit interpretation.

Could the broader trial explain the sentence? Its [original analysis](https://pubmed.ncbi.nlm.nih.gov/25795406/) tests progression-free survival. The [updated comparative data, Results under Updated Data of Each Study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5553952/) give 17.7 versus 12.2 months overall survival, hazard ratio 0.74 (95% CI 0.41–1.31), P = 0.296. For progression-free survival P was below 0.0001. Those figures refer to the broader randomized comparison, separate from the single-arm study in the same paper.

**Suggested reading.** Median overall survival was shorter in the small supportive-care group. Statistical significance for that difference is unestablished. The authors might mean a large numerical difference. An alternative specified model or endpoint would prompt reassessment. The reconstructed tests are exploratory, unadjusted and conducted after observing the review claim. They cannot exclude a clinically important difference. A second AI calculation checked the survival table and ordinary log-rank arithmetic. Human review is pending.

Two other qualifications matter. The [European monotherapy dose](https://www.ema.europa.eu/en/documents/product-information/yondelis-epar-product-information_en.pdf) fits the general dosing description. The cited Japanese study used a different starting dose. Its single partial response was in mesenchymal disease. Both people with EMC had stable disease. The review faithfully repeats the study's wording about more than two years of treatment. Table 2 gives 22.8 months and mentions continuation in another study. See the [earlier assessment of observation windows](../../2026-12-17-emc-completion/trab2/README.md).

## What the full case changes

The recovered [archived PDF](https://zenodo.org/records/14456060) matches the September publisher checksum. We compared the [DOI HTML](https://doi.org/10.4172/clinical-practice.1000433), all nine pages and the six figures. Figure 3 is a scan comparison. Figures 2, 4, 5 and 6 are treatment plans. The case gives no independent control for an interaction between trabectedin and radiotherapy.

- **Local effect.** The largest reported gluteal dimension fell from 21 to 12 to 2 cm. The last measurement has only two axes. Treat the approximate 90% decrease as descriptive. No overall response category or change in lung diameter can be derived from it.
- **Stability and follow-up.** Treatment began in March 2016. The May 2017 account describes treatment after 15 cycles during stability. A new lesion appeared by August 2017. More than 12 months of control, as the later review suggests, is plausible. Exact dates of combination treatment and formal response assessments remain unknown. The reported 28 and 41 months fit July 2018 if counted from trabectedin and first systemic therapy respectively. The patient first noticed the new masses in November 2014. The date of biopsy confirmation is missing. Use alive at the reported follow-up.
- **Reversal.** The [2020 citing discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) says the case showed synergy. The [previous abstract comparison, leg-link-41](../../2026-12-17-emc-transfer/leg/passages.csv) suggested strengthening. The full 2018 Discussion on p 959 itself claims confirmation. Classify this as repetition of an inference unproven by the design.
- **Reference transfer.** On p 958 the case repeats the [earlier Ogura cohort discrepancy](../../2026-12-16-emc-systematic/antecedents/checks.csv). The updated reference points to the intended report. [23 patients were reviewed, 22 operated on](https://pubmed.ncbi.nlm.nih.gov/22678528/). The four without objective response on ifosfamide-based treatment are accurately reported. The text cannot establish how the repeated count arose.
- **Clinical context.** One citation supporting postoperative radiation concerns [mesenchymal disease](https://pubmed.ncbi.nlm.nih.gov/10626952/). One citation for lack of adjuvant benefit concerns [palliative treatment without a reported outcome](https://pmc.ncbi.nlm.nih.gov/articles/PMC4587080/). In [reference 30](https://pubmed.ncbi.nlm.nih.gov/9711893/), laser and forceps opened the airway 90% before irradiation of the remaining tumor. Keep the subsequent near-disappearance of the tumor separate from that initial relief.

## Two adjacent claims about metastasis

The 2025 section on metastatic or unresectable disease attributes a 50–90% **lung** figure to Filannino. The case gives that range for distant spread **anywhere**. The same review cites [Saleh et al.](https://pubmed.ncbi.nlm.nih.gov/1451062/) elsewhere. That small long-term series reports lung spread in nine of ten people. A high fraction is therefore possible in a particular cohort. It does not validate this attribution or provide a general probability.

The next survival statement calls 45 months after metastasis a median. [McGrory et al.](https://pubmed.ncbi.nlm.nih.gov/11153986/) report a mean. A second statistic could coincide numerically. The accessible abstract supports the mean. Seek the full study before claiming a different median or assigning its event-free percentages specifically to radical resection.

## Reproduction and remaining questions

Run `python -B check.py` with SciPy supporting logrank. An optional argument pointing to the original receipt directory adds PyMuPDF and lxml checks including the time columns and censoring marks, source hashes, passages and citation identifiers. Independently inspect the figures before accepting the visual comparisons. The script verifies selected claims and cannot substitute for source reading.

The [source log](sources.json) retains unsuccessful and nonmatching retrievals too. Public correction lookups did not identify a relevant notice. Cite the works by version and title as well as identifier. An unavailable citing passage and reference-specific limits are recorded separately. The 2025 review remains partial. Next check whether any separate statistical analysis was intended, verify case follow-up dates against another public report if found and adjudicate the source comparisons independently before synthesis.
