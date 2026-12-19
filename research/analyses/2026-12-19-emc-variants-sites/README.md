---
id: DOC-EMC-VARIANTS-SITES-20261219
title: Do six reported recurrences refer to the same patients?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Distinguish residual disease from recurrence and test clinical interpretations of rare variants and sites.
scope: Packet 57. Six existing Tier 1 records through 15 December 2026.
audience: [maintainers, external reviewers]
---

# Do six reported recurrences refer to the same patients?

**Five histories match. The sixth differs.** In two intracranial reviews, reaching the same total can conceal different definitions of recurrence or different periods of observation. Combining these reports as independent events would count the same patients twice.

[Ten comparisons](evidence.csv) · [Challenge readings](challenge.csv) · [Impact](impact.csv) · [Coverage](coverage.csv) · [Report decisions](decisions.csv) · [Tracker](../../emc-review-progress/README.md)

## Check the individuals before interpreting the proportions

[Shi, Table 1](https://link.springer.com/article/10.1007/s10072-025-08362-w/tables/1) abbreviates **mesenchymal** disease as IEMC. Its **myxoid** column is IEMYC. The table reviews historical reports. Keep its two mesenchymal and one myxoid index cases separate. Compare [Narayanan, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11226283/) by first author and source.

| Narayanan case | Shi reference | What can be linked |
|---|---|---|
| 3, 4, 6, 11, 15 | 75, 76, 77, 81, 12 respectively | Both lists count Salcman, Sato, González-Lois, Dulou and Akakın as recurrent. |
| 5, Sala | 84 | Narayanan reports five resections and recurrence over seven years. Shi lists the posterior fossa case without a positive recurrence citation. The [abstract](https://pubmed.ncbi.nlm.nih.gov/10192057/) does not settle the outcome. |
| 10, Sorimachi | 78 | Shi counts recurrence. Narayanan reports no recurrence over seven months following subtotal then gross total resection. The [original abstract](https://pubmed.ncbi.nlm.nih.gov/18976082/) describes residual tumor enlargement with another hemorrhage before complete removal, 14 months from symptom onset. Both accounts could hold. |

A missing positive citation can mean an unevaluable patient. The recurrence fractions are 6/14 myxoid and 26/66 mesenchymal. The difference is +3.46 percentage points. If reference 78 alone were unevaluable, it would be −0.93 points. If coded negative instead, it would be −3.68 points. Exchanging one positive for another would leave 6/14 unchanged. These are sensitivity checks. No alternative count has been established.

Only [Sato](https://pubmed.ncbi.nlm.nih.gov/8310804/) supports the myxoid metastasis entry by citation. [Wang, Table I](https://pmc.ncbi.nlm.nih.gov/articles/PMC12750061/) uses that same case. With seven myxoid observations missing, three additional events would take the proportion from 1/13 to 4/20, exceeding the observed 13/67 mesenchymal fraction. Fifteen mesenchymal observations are also missing. No events have been imputed. Retain the separate [earlier Major finding](../2026-12-17-emc-checkpoint/cranialaudit/README.md) about comparisons that used percentages.

## What can be assigned to a fusion?

- [Gjeorgjievski et al.](https://pubmed.ncbi.nlm.nih.gov/39828007/) report three selected cases. Two had purely round or epithelioid morphology, two had NR4A3 fusions and two developed metastases. Each pair of groups must intersect. The number meeting all three criteria could be zero, one or two. The figures and supplementary image do not supply an outcome key. The separate search of 43 cellular tumors supplies no population prevalence.
- [Chen et al.](https://pubmed.ncbi.nlm.nih.gov/41755350/) report five variants including one FUS::NR4A2. Restricting to the four reported NR4A3 fusions retains at least three morphological patterns and no reported local or distant events. Individual follow-up durations are unavailable. This check does not reclassify the NR4A2 case or compare prognosis between studies.

## Sites, imaging and treatment

[Oike](https://pubmed.ncbi.nlm.nih.gov/24818862/) reports resection of a femoral vein without reconstruction, preservation of the femoral artery, 60 Gy postoperative radiation and no evident local or metastatic disease at eight months. All six publisher images and captions were examined.

| Display | Supported interpretation | Limit |
|---|---|---|
| [1](https://link.springer.com/article/10.1007/s00256-014-1897-3/figures/1), [2](https://link.springer.com/article/10.1007/s00256-014-1897-3/figures/2), [3](https://link.springer.com/article/10.1007/s00256-014-1897-3/figures/3) | Both an enhancing mass and thrombosis extending to the popliteal vein are described. MRI shows the mass within the vein. | The original sequence of image interpretation and composition of the clot are unknown. |
| [4](https://link.springer.com/article/10.1007/s00256-014-1897-3/figures/4), [5](https://link.springer.com/article/10.1007/s00256-014-1897-3/figures/5) | Apparent origin in the wall and no intervening capsule support the authors’ account. | Branch labels cannot establish the fate of the main artery. Short follow-up leaves comparative safety and venous function unresolved. |
| [6](https://link.springer.com/article/10.1007/s00256-014-1897-3/figures/6) | The caption identifies EWSR1 break-apart testing and reports a split signal. | The rearrangement alone cannot identify a partner or establish an NR4A3 fusion. |

The [1985 cord report](https://pubmed.ncbi.nlm.nih.gov/4035849/) describes two lung lesions in one person. Its eleven years from diagnosis do not date the first lung lesion. The [2010 review, pp. E109–111](https://cuaj.ca/index.php/journal/article/download/893/703) groups scrotal cases. Its index patient had an uninvolved cord. The 1977 and 1985 reports lack enough linkage for deduplication.

[Güler Çekiç](https://pubmed.ncbi.nlm.nih.gov/39924782/) describes pelvic recurrence resembling ovarian cancer. Neither surgery of the leg after chemotherapy nor the narrative order of PET and surgery establishes progression on treatment. Keep the [separate PET case](https://pubmed.ncbi.nlm.nih.gov/38271245/) and [earlier Rabat observation](../2026-12-19-emc-pelvic-prognosis/README.md) distinct.

## Audit trail

Run `python -B research/analyses/2026-12-19-emc-variants-sites/replay.py` for the bounds and public manifest checks. With a local cache root it also verifies [31 versions](versions.csv), source responses, captions and the recurrence lists. [33 distinct routes](sources.json) returned 32 stored responses and one denial. The writer repeated six image requests to store the files as attachments and verified byte identity against the initial digests. A discovery reader separately queried [15 metadata routes](discovery.csv) without preserving responses. Some may repeat prior queries. These probes were excluded from the evidence and independent decisions. Subsequent discovery assignments were restricted to offline URL suggestions.

[Run log](run.csv) · Five disjoint primary AI readers and the lead reviewed six reports. Separate AI readers challenged all ten comparisons and six access decisions. The vascular report moved from pending to eligible. Six access closures, no new full text, full audit or Major finding. Next verify the perioperative cohort and cemiplimab trial, including who actually had EMC and which outcomes the reports support.
