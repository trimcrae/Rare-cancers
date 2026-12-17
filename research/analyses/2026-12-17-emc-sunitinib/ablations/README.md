---
id: DOC-EMC-SUNITINIB-ABLATIONS-20261217
title: Pulmonary case counting, surgical death and survival after sarcoma ablation
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile primary pulmonary reports with secondary extraction and test survival and safety figures in overlapping ablation studies.
scope: One historical pulmonary EMC case, one pulmonary review and two mixed series with unresolved eligibility.
audience: [external reviewers, maintainers]
---

# Which lung cases belong together?

A lung tumor can originate in the lung or arrive from a tumor elsewhere. This distinction matters for both prognosis and treatment. Here the primary case has a historical diagnosis of extraskeletal myxoid chondrosarcoma (EMC), the review mixes different tumors, and the ablation studies concern metastatic disease with no verified EMC subgroup. All comparisons are AI-assisted and await human review.

## One surgical death can be misread as improvement

[Yasin et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7049877/) describe an index case of low-grade pulmonary chondrosarcoma. The relevant EMC material is in **Table 1**, including Endicott and Balanzá. The first two pages and Figure 3 describe a different patient with no established EMC diagnosis.

| What the review says | Source comparison | Use in the evidence table |
|---|---|---|
| Table 1, Kalhor case 2, myxoid. The outcome reads “Decreased, 45 days post-operative”. | [Kalhor abstract](https://pubmed.ncbi.nlm.nih.gov/21496864/) reports one myxoid patient **died from surgical complications 45 days after diagnosis**. All four patients had surgery, despite missing treatment entries in the review. | Record the death at the level supported by the source. Verify individual linkage and dates. Do not code tumor shrinkage or 45 days from surgery. |
| Page 2 excludes bronchial tumors. Table 1 includes Jiang and Stanfield. | [Jiang](https://doi.org/10.21037/jtd.2016.09.18) calls the myxoid tumor tracheobronchial. [Stanfield](https://pubmed.ncbi.nlm.nih.gov/1935523/) reports bronchial origin on lobectomy. Both can also have an upper lobe location. | Flag both under the printed rule. Check for a narrower intended definition before changing totals. |
| Table 1, Li, myxoid, anemia and 32 months. | The [cited 2011 Chinese paper](https://pubmed.ncbi.nlm.nih.gov/21426817/) is indexed as dedifferentiated. The uncited [Zhou 2012 case](https://pmc.ncbi.nlm.nih.gov/articles/PMC3487864/) matches age, sex, anemia, site, subtype, operation with nodes, discharge without anemia at two weeks, three-monthly surveillance and 32 months without abnormality. | Strong alternative source, pending Li pp127–128. Neither a citation substitution nor a duplicate patient is proven. A shared surname among authors cannot resolve this. |
| Table 1, Boueiz myxoid and Steurer male. | [Boueiz](https://pubmed.ncbi.nlm.nih.gov/19593290/) describes dedifferentiation. [Steurer](https://pubmed.ncbi.nlm.nih.gov/17681099/) describes a woman. | A component could differ from the final classification. Use female for Steurer pending full-text confirmation. |
| Figure 3 identifies panels a and b as gross specimens. | The PDF and separate figure show the gross photographs in a and d. Panels b, c, e and f are microscopic. The caption provides a 5 cm specimen size missing in a [later Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12722692/). | Preserve the size with its source and specimen qualifier. |

**The arithmetic checks out before eligibility review.** Fourteen studies plus ten from references correspond to 24 rows. Twenty-two single cases, four from Kalhor and two from Jazy give 28 cases before the index case. Nine entries use myxoid alone and two use mixed myxoid/hyaline. Removing only the two bronchial rows would leave 26 entries, ten with any myxoid term. This sensitivity analysis gives no count of molecularly verified EMC cases.

A [later report](https://doi.org/10.25259/icaj_13_2023) cites Yasin first in its Introduction and counts 29 lung cases and four bronchial cases, excluding its own. Its four bronchial references in Discussion name other authors. This is a reason to recheck the grouping. The citation group cannot establish whether the paper carried over individual entries or counted anyone twice.

## One primary lung case, three measurements

[Endicott, Barak and Mortman, pp18–20](https://www.sciedu.ca/journal/index.php/jst/article/download/7923/5020) appeared online in 2015 and in the 2016 issue. CT dimensions changed from 4.8 × 2.5 to 6.8 × 4.6 cm before surgery. That is a **41.7% increase** in the larger reported dimension. The four months refer to referral timing. Figure 1 shows two CT windows without serial labels. Gross dimensions of 4.8 × 3.5 × 3 cm do not demonstrate treatment response.

The diagnostic revision came after resection. Negative EWSR1 studies leave the molecular basis open. Page 20 spells CREB1 correctly in the discussion and CRB1 in reference 3. The [cited original](https://pubmed.ncbi.nlm.nih.gov/23252871/) describes a pulmonary mimic with CREB1. Keep this separate from both the index tumor and metastatic EMC. The apparently uninvolved parenchymal margin and six months without recurrence support a qualified account of local surgery. The subsequent review states completeness more strongly. Reference 8 is [laboratory evidence](https://pubmed.ncbi.nlm.nih.gov/22112972/), and the [rib series abstract](https://pubmed.ncbi.nlm.nih.gov/26498768/) gives five-year outcomes by presentation. Neither supplies an estimate of drug benefit or ten-year survival for pulmonary EMC.

## Testing the lung ablation figures

The [previous comparisons](../../2026-12-17-emc-panels/forearm/README.md) identified mixed histology, incomplete treatment, discrepant denominators and a hazard ratio outside its interval in [Nakamura et al. 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13017976/). Here the survival figures themselves **pass a consistency test**. In Figures 1–2, the counts still observed at five years are 13 and two. A survival estimate uses earlier information from people whose later outcome was unknown.

| Treatment achieved | Printed survival at three and five years | One compatible order of observations |
|---|---:|---|
| Complete, 27 | 55.3%, 51.4% | Eleven deaths, one censor and one more death by year three, another death by year five |
| Incomplete, 25 | 16%, 10.7% | Twenty-one deaths by year three, one censor and one additional death by year five |
| Combined, 52 | 36.4%, 32.2% | Thirty-two deaths, one censor and one death by year three, one censor and two further deaths by five |

Multiplying the survival fractions at each death and using Greenwood variance with log-log intervals reproduces all six estimates and twelve interval limits within 0.1 percentage point. The order is an illustration. Many timelines could fit. The groups depend on whether disease progressed during planned treatment. Comparing survival from initial ablation by eventual completion cannot establish treatment benefit. The [commentary](https://doi.org/10.1007/s10147-026-02992-6) cites methods papers relevant to this concern. Only a preview and reference list were available.

- **Recurrence.** Figure 3 assigns 21 relapses to lung, one to brain and one to kidney. Use 23/27 for any reported relapse and retain 21 explicitly assigned to lung. Simultaneous sites and local progression need clarification before repeating the abstract's narrower wording.
- **Statistics.** All six binary Table 2 comparisons reproduce to three decimals using two-sided Fisher tests. None reproduce with uncorrected Pearson chi-square. The classifications at 0.05 agree. Table 3 interval checks support the other eleven estimates around the previously flagged disease-free interval. Size-stratified local progression remains associated under several simple tests. Treating tumors within one person as independent remains a limitation.
- **Safety downstream.** The results report 137 pneumothoraces in 209 sessions, or 65.55% by division. Of those, 75 required drainage, or 54.7%. An [indexed passage](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s10147-026-02975-7/citations?fields=title,externalIds,contexts&limit=500) repeats both the printed 64% and the compatible 54.7%. The [publisher bibliography](https://doi.org/10.1007/s11912-026-01865-5) confirms reference 26. Verify the full citing text before grading propagation. Keep one root discrepancy, forearm-rfa-air.
- **Earlier observations.** The [2009 abstract](https://pubmed.ncbi.nlm.nih.gov/19514086/) reports tube placement in 24/63 sessions. With 59 sessions shared, at most four such events could be outside the overlap in the earlier series. If the sessions and coding match exactly, 51–55 of the later 75 events fall in the 150 additional sessions. These are conditional bounds. The [erratum](https://doi.org/10.1002/cncr.24640) matches the PubMed notice page. Publisher access to both texts failed. No correction to any particular result is established.

## Verification and next step

See [scope](plan.txt), [claim comparisons](checks.csv), [coverage](coverage.csv), [reference checks](references.csv), [linked passages](passages.csv), [citation retrieval](discovery.csv) and [receipts](sources.json). The citation records are 195 index rows mapping to 110 candidate keys. Repeated retrievals, background articles and multiple versions need reconciliation. Crossref update filters returned zero for the four reports, letter and notice. PubMed's independent erratum link shows why this cannot establish absence. The PMC manifests include only article formats and the three figures for each of Yasin and Nakamura 2026. No supplement was identified for Endicott. Source limitations are retained by section.

Run `python -B check.py` here. To verify downloads, run `python -B check.py /path/to/receipts` with Poppler and the 108 downloaded objects named by successful key. The program compares hashes, selected original passages, table cells, links and calculations. Image assignments require visual review. Full report coverage applies to Endicott and Yasin only. The mixed series remain partial and eligibility is pending.

Prioritize an independent reading of Li and Kalhor to resolve attribution, clinical outcome and time origin. Then compare the original ablation erratum and commentary against the full articles and seek explicit subtype evidence before including any ablation outcomes in an EMC synthesis.
