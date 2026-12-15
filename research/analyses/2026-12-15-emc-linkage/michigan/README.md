---
id: DOC-EMC-MICHIGAN-PAIR-RECHECK
title: Can two chondrosarcomas in a review be the two Michigan EMC cases?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Check whether a study exclusion separates diagnoses within a mixed trial.
scope: Michigan sirolimus trial, Maki sorafenib study and secondary reports.
audience: [external reviewers, maintainers]
---

# What “two chondrosarcomas” can hide

**The Michigan cases remain unresolved. We found a concrete reason to distrust a match based on counts.** [Yang, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3342254/) shows two people with extraskeletal myxoid chondrosarcoma (EMC) in the treatment cohort. [Van Maldegem, Table 2](https://link.springer.com/article/10.1186/2045-3329-4-11/tables/2) lists two people with chondrosarcoma in the [Schuetze trial](https://clinicaltrials.gov/study/NCT00743509) with one stable case. The authors excluded studies devoted to EMC. That does not guarantee removal of each EMC participant from a mixed study.

## A direct test in the same table

For [Maki's sorafenib study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716936/#T1), the review reports two chondrosarcomas and calls the outcome “Not mentioned”.

| Source | What a reader can recover |
|---|---|
| [Eight-page article PDF](https://europepmc.org/articles/PMC2716936?pdf=render), pp. 3–4 | Table 1 says two chondrosarcomas. The text directs readers to an online-only appendix for the diagnoses in the group still on study at six months or longer. |
| [Full HTML, Appendix Table A3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716936/#TA3) | **One EMC and one conventional chondrosarcoma**, both with stable disease as best result among 25 people in the selected group. Neither a lung measurement nor a causal treatment effect is established. Subtypes were assigned locally. |
| [Registry, protocol 7060](https://clinicaltrials.gov/study/NCT00245102?tab=results) | The same overall complete and partial response totals as Table 3, one and five among 122 evaluable. No chondrosarcoma label in the checked record. |
| [Earlier synthesis, references 40–41](https://pmc.ncbi.nlm.nih.gov/articles/PMC3345255/) | Both long stable cases again reported simply as chondrosarcomas. Its other sorafenib case comes from Pacey. The available secondary accounts do not establish that person's subtype. |

This is evidence of information lost between formats. It cannot reveal which version the review authors used. The [retrieval analysis](../../2026-12-13-emc-validation/README.md) already counted the Maki observation. Keep its five groups and specify which version contains the decisive table.

## Can the review totals settle the issue?

[All 30 rows](rows.csv) were checked against the [published PDF](https://link.springer.com/content/pdf/10.1186/2045-3329-4-11.pdf), the three publisher web tables and [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4131227/). Figure 1 ends at 30 reports and the yearly bars in Figure 2 match the tables. The abstract and Results each say 31. Their component counts sum to 28 and 30 respectively.

* The eleven phase II rows reproduce 156 chondrosarcomas. Six explicit stable disease counts add to 19. Results says 21. Adding Maki's two would fit but does not prove how the authors counted. Across all tables the displayed numbers sum to 1,888 people including at least 817 chondrosarcomas, versus 1,927 and 855 in the text. Five phase I counts are minima. These are sums of rows with different definitions. Do not derive a new rate.
* [Schwartz, Tables 1 and 2 and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC3766955/) screened 388 people including 38 with chondrosarcoma, the numbers in the review. Of 174 treated, 17 had chondrosarcoma. One had a partial response. The review gives “Not mentioned”. No explicit EMC attribution.
* The Italiano row matches the [2012 interim abstract](https://doi.org/10.1200/jco.2012.30.15_suppl.10005) with 40 enrolled and four stable in the first 17. Its cited [final paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3811907/) gives 45 enrolled and ten stable at six months among 39 evaluable. The report concerns bone disease. As a positive control, [Fox](https://pmc.ncbi.nlm.nih.gov/articles/PMC3316916/) confirms both partial responses among 25 in its chondrosarcoma group.

## Rechecking the Michigan diagnosis conflict

[The earlier feasibility check](../../2026-12-15-emc-followup/ocrtrial/README.md) flags four osteosarcomas in Yang versus five in [Xie 2018, Table 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5889565/). Five also appears in [Xie 2017, Table III, printed p. 630](https://www.spandidos-publications.com/10.3892/or.2017.5735/download). The 2017 row points to reference 82, a different study of imatinib. The matching Michigan paper is reference 71. The 2018 table has overlapping authors and no direct citation on that row. Do not count these as two independent confirmations. The 2012 Michigan article's complete histology and outcome tables remain inaccessible. Neither review resolves whether one EMC participant was stable.

## Verification and next step

[Plan](plan.txt) · [Source receipts](sources.json) · [Citation screen](citations.csv). On December 15, 2026, Europe PMC and Semantic Scholar returned 45 and 52 citations of Schuetze respectively, with overlap. Across 27 distinct supplied PMC identifiers, six texts contained the stem “chondrosarc”. Checking those passages and references did not tie a diagnosis to an individual outcome. This literal screen can miss abbreviations, unindexed appendices and figures. Other leads included OpenAIRE, DataCite and a registry search. All 22 phase I and II PubMed records were retrieved. Only selected full reports were verified. No linked correction surfaced for Van Maldegem in PubMed or Crossref updates or for Xie 2017 in Crossref updates.

Run `python -B check.py` to check arithmetic and `python -B check.py ../raw` with retained public files, lxml and pdftotext for source hashes and selected passages. Figure counts were transcribed by AI. No human verification. Prioritize the Michigan full report or an author-provided public breakdown. Verify the subtype of the stable case and distinguish the six-month outcome from best response. Keep these observations separate from the clinical letter.
