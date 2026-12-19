---
id: DOC-EMC-RANKED-DIAGNOSTICS-20261219
title: Can other positive stains rule out extraskeletal myxoid chondrosarcoma?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Test a diagnostic exclusion claim and resolve the remaining unassessed top 100 access decisions.
scope: Packet 73 reviews 19 existing ranked reports using amendments 4 through 8.
audience: [maintainers, external reviewers]
---

# Can other positive stains rule out EMC?

**No.** The [2008 Encyclopedia of Cancer entry, p 1086, Definition, sentence 3](https://doi.org/10.1007/978-3-540-47648-1_2079) says the cells are “only positive for vimentin.” A pathologist following that wording literally could discard a documented pattern of EMC. This is one new **Major** interpretation change in a secondary reference. No specific patient misdiagnosis, harm or public correction was established.

| Question | Findings in the sources | What to retain |
|---|---|---|
| Could the entry mean that vimentin is commonly positive? | In [Oliveira et al., Table 3, p 905](https://www.nature.com/articles/3880161.pdf), 16/18 tested tumors showed vimentin. Thirteen showed synaptophysin including focal staining, five EMA and three S100. Case 3 showed both vimentin and S100. Case 13 showed S100 without vimentin. The whole series contained 23 cases. | Common vimentin staining is defensible. Exclusivity and mandatory positivity are unsafe. Preserve the 18 examined for these markers as the denominator. |
| Could the other stains come solely from older diagnoses or weak focal signals? | Before the entry appeared, [Sjögren et al., Table 1 and Fig 1F–G](https://pmc.ncbi.nlm.nih.gov/articles/PMC1868116/) illustrated both chromogranin and synaptophysin in case 6. [Agaram et al., Fig 2G and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4015728/) later showed strong S100 expression in TAF15–NR4A3 case 17. | Even a single reliable counterexample contradicts the exclusive rule. These cases do not establish how often another marker is positive. |
| How should the definition change? | The visible wording specifies no restricted panel. [Fletcher et al.](https://pubmed.ncbi.nlm.nih.gov/3522393/) describe nine selected tumors with S100 staining in all nine. Other series show much lower frequencies. | EMC can express vimentin and additional markers. Interpret the staining pattern with morphology and appropriate molecular evidence. No individual stain here establishes or excludes the diagnosis alone. |

The public definition, publisher PDF route and alternative PDF route were compared. All show the same subscription preview. The conclusion applies to the visible definition. Reopen on an original page, qualifying context, public correction or consequential downstream use. The antibody findings above are multiple checks of one claim. Earlier observations about a different comparator or a named case do not add another root.

## Other results and limits

- [Suzuki et al.](https://pubmed.ncbi.nlm.nih.gov/3193302/) describe recurrence and lung metastases in **one** patient, moving rank 89 to Tier 1. Primary, recurrent and pulmonary specimens are linked. Autopsy material does not establish cause of death. No survival time, treatment response or interval can be derived.
- [Noguchi et al.](https://pubmed.ncbi.nlm.nih.gov/19775727/) report 13/18 and 11/18 probe findings with 15/18 positive by either. In a common paired set that gives nine positive on both, four on EWSR1 alone, two on NR4A3 alone and three on neither. Detection increases by 11.1 percentage points relative to the first probe. There is no subgroup denominator to show equal performance by morphology. This supports the paper’s limited ancillary role.
- [Wei et al.](https://pubmed.ncbi.nlm.nih.gov/34124809/) list five previously described partners. [HSPA8 was reported in 2017](https://pubmed.ncbi.nlm.nih.gov/28383167/). The omission does not change the named result in the index tumor. RNA supplies the specific partner evidence. The additional break-apart result confirms disruption of the locus alone. The wider list and test interpretation are recorded as Not major.
- [Harris](https://pubmed.ncbi.nlm.nih.gov/10895826/) and [Attwooll](https://pubmed.ncbi.nlm.nih.gov/10602520/) share six investigators, a Manchester service and a matching unusual event. [Bjerkehagen](https://pubmed.ncbi.nlm.nih.gov/10592057/) and [Panagopoulos](https://pubmed.ncbi.nlm.nih.gov/10602519/) may share two tumors. Retain the papers separately and withhold claims of independent patients. A public accession description cannot establish a patient link.
- [Hisaoka et al.](https://pubmed.ncbi.nlm.nih.gov/15262426/) describe one index tumor and another 18. Two coexpressors and fourteen with detectable fusion leave three unclassified in that contrast. Neither universal opposition nor an additional three negative cases follows.

## How the checkpoint was verified

[Source comparisons](evidence.csv) include 71 new checks, with [15 consequence decisions](judgments.csv). The [comparison by record](decisions.csv), [coverage limits](coverage.csv), [independent challenges](challenge.csv) and [access decisions](reports.csv) retain negative and unresolved findings. The [extra reading](rechecks.csv) resolved the scope of the 39-case Dei Tos paper. Its identified pathology question is eligible for research. Direct results remain inaccessible. Four indirect checks cannot supply a marker rate, a count of unique patients or a full audit.

The 19 matched [screen pairs](screen_links.csv) were reused. Five readers handled two records apiece, then nine in a second wave, with independent challenge reserved. Of 54 routed tasks, 36 checked claims and 18 checked access. [Prior routes](prior_routes.csv), [cached versions](versions.csv), [indexed records](records.json) and [175 new locations](sources.json) support the decisions. Five preview images were retrieved twice to save byte-matched copies. Of 175 distinct locations, 162 returned retained bytes with 145 distinct digests. Five additional responses were empty 202s. No new complete report was verified. No technical refusal alone closed access.

Eighteen access decisions reduce unfinished work from 71 to 53. For HSPA8, an archived Wiley page labels access but displays only the abstract. The journal-level open link and closed institutional listings do not resolve that label. Among the top 100, 35 texts are on hand and 62 more have an access decision. Three specific unresolved records remain at ranks 27, 48 and 52. Continue at rank 113 with the next ten existing priorities, revisiting those three on new evidence.

See [run log](run.csv). No new full audits, available-only decisions, exclusions, merges or additions. The preceding five runs averaged 0.2 full audits with a different case mix from the 27.2 historical baseline. No attributable cost data. Run `python -B replay.py` here, optionally adding the scratch parent directory to verify cached bytes.
