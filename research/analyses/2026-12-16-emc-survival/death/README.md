---
id: DOC-EMC-SURVIVAL-DEATH-20261216
title: How many deaths in the low-grade sarcoma cohort were attributed to EMC?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Reconcile subgroup counts with competing causes of death, survival graphs and published versions.
scope: Canter and colleagues, recurrence screen rank 46, and selected later uses.
audience: [external reviewers, maintainers]
---

# Seven reported EMC deaths survive a check of the larger cohort

**The authors list 33 people with extraskeletal myxoid chondrosarcoma (EMC) and seven deaths attributed to EMC.** [Table 1, footnote d](https://link.springer.com/article/10.1245/s10434-008-0163-0/tables/1) separates one additional mesenchymal case. [Table 2, footnote c](https://link.springer.com/article/10.1245/s10434-008-0163-0/tables/2) assigns all seven chondrosarcoma deaths to EMC. Seven of 33 is 21.2% during available follow-up. There is no common time horizon or EMC survival curve. A discrepancy in the pooled count alone gives no reason to remove an EMC death.

The [journal abstract](https://link.springer.com/article/10.1245/s10434-008-0163-0) says EMC accounted for 10% of the 59 deaths due to distant disease. This is the fraction of a cause-of-death group. Six would be the only integer consistent with either conventional rounding or truncation. The cross-tabulation is unavailable. The seventh death might be local or unclassified. Neither the number of patients with lung metastases nor deaths due to lung disease can be inferred.

## A one-death discrepancy and a two-case discrepancy

Canter and colleagues reviewed a prospectively maintained Memorial Sloan-Kettering database. The [author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC2605207/) describes inpatient treatment in July 1982 through June 2006, age at least 16, binary low grade, no metastases at presentation and resection with curative intent. It includes 376 patients presenting with local recurrence. Histology followed contemporary pathology criteria. Molecular confirmation for EMC was not reported.

| Where to look | Printed values and independent checks | Reader interpretation |
|---|---|---|
| Table 1 and Methods | 2,265 minus 222 initial exclusions gives 2,043. Two retrospective gastrointestinal stromal tumor exclusions leave 2,041. The ten histology rows sum to **2,043** in both versions. | A count from before the final exclusions is plausible. Which rows differ and why remain unknown. |
| Table 1 status and manuscript Results | 1,486 free of disease, 135 alive with disease, 239 other deaths and 181 sarcoma deaths sum to 2,041. The two death categories give 420. Results say 421. | Use 420 for the table. No patient-level reconciliation. |
| Table 2 and abstract | Title 181, header 182. The sex, site, histology, size, margin and death mechanism partitions each sum to **181**. Local 105, distant 59, mechanism unknown 17. | The abstract and subdivisions support 181. The alternative 182 changes 8.87% to 8.92%, both 9% when rounded. |
| Manuscript high-grade recurrence and Discussion | 106 local deaths, 59 distant and 17 unclassified would give 182. The reported 29/106 local high-grade recurrences round to 27%. Using 105 instead yields 28%. | Keep both denominators visible. The analysis file might use different case sets. |
| Table 1 margin status | R1 and R2 sum to 568, versus 569 in manuscript Results. The graph counts support 568. | Use 463 and 105 with 82 unknown margins. |

All percentages tested for Table 1 round appropriately from the listed counts. In Table 2, four percentages miss nearest rounding at each of the two candidate denominators. Even within that table, identical counts of 97 are called 53% and 54%. Truncation can explain some differences. The two death totals, cause breakdown and derived percentages are related checks. The unverified mechanism category includes people who died of sarcoma.

## Which apparent errors change on reading the journal version?

* The [publisher's Table 3](https://link.springer.com/article/10.1245/s10434-008-0163-0/tables/3), [Table 4](https://link.springer.com/article/10.1245/s10434-008-0163-0/tables/4) and [Table 5](https://link.springer.com/article/10.1245/s10434-008-0163-0/tables/5) use 0.05 for univariate screening, agreeing with the manuscript Methods. The manuscript table notes use 0.10. All 22 nonreference estimates and intervals match across the tables. These labels do not reveal which model was fitted.
* The manuscript Results give limits 1.55–4.63 for a hazard ratio of 4.62 for tumors above 5 through 10 cm. Both versions of Table 3 give 2.26–9.43. Only the latter permits symmetry around the estimate on a log scale within rounding. The manuscript also labels 10.23 for tumors above 10 cm as a disease-death estimate in the local death paragraph. The tables assign that value to local deaths and give 5.56 for all sarcoma deaths. The journal prose beyond the abstract was unavailable.
* [Figure 1](https://link.springer.com/article/10.1245/s10434-008-0163-0/figures/1) retains Kaplan–Meier disease-specific survival with 99 at risk at 20 years. The [site, size and margin panels](https://link.springer.com/article/10.1245/s10434-008-0163-0/figures/2) and the [site](https://link.springer.com/article/10.1245/s10434-008-0163-0/figures/3) and [margin](https://link.springer.com/article/10.1245/s10434-008-0163-0/figures/4) cause-specific panels change to cumulative incidence through ten years. Site counts agree at common time points. In the manuscript, the local margin comparison refers to Figure 3B, while 4A shows those strata.
* [Figure 5](https://link.springer.com/article/10.1245/s10434-008-0163-0/figures/5) classifies recurrence by two years from diagnosis. The earlier graphic starts with 528 and 1,134 people, the journal version with 285 and 1,322. The latter's 1,607 could be a subset of 1,623 at two years in Figure 2A. But two more plotted years give 1,261 versus 1,260 in Figure 2A at year four. This matters only under a strict common origin, risk definition and boundary convention. The manuscript counts survival from diagnosis and freedom from local recurrence from resection. The landmark clock, enrollment of those presenting with recurrence and exact risk-set rules require confirmation.
* The plotted direction at ten years agrees with the reported association between local recurrence and distant death. The reported 1.90 (1.26–2.87) would imply a log standard error at most about 0.2115 under a symmetric 95% Wald interval, allowing for rounding. In an ordinary unweighted Cox model each untied event contributes at most 0.25 information for a binary factor. Even 59 events give a model-based standard error of at least 0.260. This stress test **does not invalidate the reported competing-risk analysis**. A different estimator or robust variance need not obey this bound. Ask for model details before using the precision.

## Overlap, later reporting and limits

[Drilon and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) include the same center from 1975–2006. A [pathology series](https://pmc.ncbi.nlm.nih.gov/articles/PMC4015728/) draws from the institution in 2000–2013. Both could overlap. Do not add these cohorts. [Chiusole, ref 22](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/), invokes Canter for the direction of a primary-site comparison without repeating the conflicting total. Canter supplies mixed population context. [Aiba, ref 23](https://pmc.ncbi.nlm.nih.gov/articles/PMC13303568/), repeats 181, 105, 59 and 32%, but gives 3% for extremity among local deaths where both original abstracts give 2%. Different rounding of three among 105 could yield both figures. [Crago, ref 39](https://pmc.ncbi.nlm.nih.gov/articles/PMC4574518/), describes late recurrence more broadly than can be established from the inspected recurrence medians.

The [citation ledger](links.csv) records 73 OpenAlex entries plus one additional PubMed identifier in the Citedin set of 25. Identity across indexes can still be incomplete. Seventeen XML reports and three HTML reports had verifiable citing passages. The 54 remaining records are leads. Most passages concern other sarcomas. No linked correction to Canter surfaced in PubMed or Crossref. The journal table and figure pages were accessible. The PDF route returned the abstract page. No supplement link surfaced in the manuscript XML. Europe PMC timed out. A version difference alone is not a public correction.

[Checks](checks.csv) · [Count rows](counts.csv) · [Intervals](models.csv) · [Graph labels](risk.csv) · [Receipts](sources.json). Run `python -B check.py` and optionally pass a directory of receipt-keyed originals with lxml, Pillow and NumPy installed. Table rows use the publisher HTML order, header zero. The graph labels were transcribed by AI across all panels with repeated site and margin rows stored once per version. The script checks sums and two graphics by pixels, allowing two pixels of uncertainty. Independent human readers should verify both footnotes, risk labels, competing event coding and the journal narrative before promotion. These checks cannot recover individual event histories.
