---
id: DOC-EMC-RECURRENCE-LINKS-20261216
title: Which results changed between an abstract, an article and a synthesis?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Separate interim data, final analyses, unsupported comparisons and actual downstream reuse.
scope: Selected clinical comparisons linked to the table screen, prior IMMUNOSARC analysis and two forward searches.
audience: [external reviewers, maintainers]
---

# Why a review can have the right number for a different analysis

## One row combines values from different stages of the same trial

The [meta-analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC12578506/) cites the full 2020 study as reference 38. Its Table 1 row for Broto reproduces the **entire** earlier diagnostic breakdown in the [indexed 2019 abstract](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1093/annonc/mdz283.002?fields=title,abstract). The age and both endpoints of its range also match. The [earlier check](../../2026-12-16-emc-tables/response/README.md) left the origin of 50 open. These matches supply direct evidence for an interim population. They cannot establish how the reviewers constructed the row.

| Measure | [2019 1669O](https://doi.org/10.1093/annonc/mdz283.002) | [Investigator review Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7669707/) | [Final phase II paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) | Meta-analysis |
|---|---|---|---|---|
| Population | 50 eligible included | 50 accrued | 52 enrolled | 50 |
| Median age and range | 45 (19–77) | Unspecified in row | 43 (19–77), see earlier unit check | 45 (19–77) |
| Central complete, partial, stable, progressive | 1, 3, 26, 13 | Reports 11%, 61% and 28% for response, stable and progressive | 1, 5, 33, 7 | No matching distribution |
| Overall response, all subtypes | 4/43 (9.3%) | 5/46 (11%) | 6/46 (13%) | Figure 3 has 6/50 (12%). Table 1 has 11.7% |
| Median progression-free survival, months | 5.9 (2.7–9.1) | 5.9 | 5.6 (3.0–8.1) central, 6.0 (3.1–9.0) local | 5.9 (3.0–8.1) |
| Median overall survival, months | Unreached | Unreached in prose | 24 | 24 |

In order, the earlier and meta-analysis counts are 9 synovial, 7 clear cell, 7 solitary fibrous, 6 undifferentiated pleomorphic, 6 epithelioid sarcomas, 5 angiosarcomas, 4 EMC, 3 alveolar soft part and 3 other. The final report has 8 undifferentiated pleomorphic, 7 epithelioid and 4 alveolar soft part. Those three increases alone sum to four with a net population increase of two. Keep definitions, central review and eligibility changes open. The counts do not identify any individual reclassification.

**Use the final 6/46 for centrally evaluated response across diagnoses.** Six out of 50 does not correspond to any of the above central assessments. The 11.7 and its limits match time in months among responders in final Table 3. The reported 5.9 and its limits split across versions. Neither observation proves copying. Only one central partial response is documented in EMC among four enrolled. Individual evaluability of all four and lung-specific change remain open. The [previous pooling sensitivity checks](../../2026-12-16-emc-tables/pool/README.md) still apply.

Five of 46 could resemble partial responses alone in the final report. That explanation fails for the stable and progressive percentages. Obtain the meeting slides, especially the central review date, to check for an intermediate update. The newly retrieved indexed text matches the exact SHA-256 in the [earlier meeting analysis](../../2026-12-15-emc-linkage/interim/README.md). The full presentation remains unavailable here. Husain Table 2 uses the earlier 9.3% correctly for the mixed population.

## Actual reuse and counterexamples

* [Husain p. e235, ref 55](https://pmc.ncbi.nlm.nih.gov/articles/PMC10166169/) calls [Pollack](https://pmc.ncbi.nlm.nih.gov/articles/PMC7489365/) randomized, gives 78% complete responses and says median survival was unreached. Pollack describes a nonrandomized study. The response table contains seven partial responses, 22 stable, seven progressing and one unevaluable, exhausting 37. There are two numerical paths to 78%, disease control and progression-free survival events. Neither establishes the origin. See [prior trial and registry checks](../../2026-12-15-emc-linkage/companion/README.md).
* The [Bochtler dissertation](https://kups.ub.uni-koeln.de/80470/) p. 25, PDF page 26, section 2.6.4 cites Husain for combinations. Its next example cites Pollack and again describes randomization. It accurately reproduces both survival medians and confidence intervals, without the 78% complete-response claim in that passage. Link the design error once. The citation sequence does not establish transmission from Husain. Treat the thesis as linked scholarly reporting pending eligibility review.
* [Dang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8756232/) Discussion ref 30 cites [Endo](https://pmc.ncbi.nlm.nih.gov/articles/PMC7286446/) for 45% lower risk with trabectedin compared with doxorubicin. Endo supplies no such comparison. The exact reduction and p-value occur in [ref 21](https://pubmed.ncbi.nlm.nih.gov/26371143/) against **dacarbazine** in two different diagnoses. Independently, Table 1 labels the experimental arm of [ref 20](https://pubmed.ncbi.nlm.nih.gov/26378637/) trabectedin when the trial used aldoxorubicin. The [linked commentary](https://pmc.ncbi.nlm.nih.gov/articles/PMC9073773/) does not supply a public correction for those comparisons. These observations concern mixed sarcoma evidence and confer no comparative EMC benefit. Check forest plot arm identities before estimating consequences.
* A [public correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC12249201/) restored Table 3 and citations in the [surgical review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11816134/). All 39 cells match, ignoring whitespace. That repair concerns margin classification, separate from the correct use of Park at ref 111 in [ultrasound](../ultrasound/README.md). The notice describes the earlier omission. We did not obtain a superseded PDF.

## Limits and replay

The [forward ledger](citations.csv) retains 11 citing records for Endo and eight for Husain from OpenAlex. PubMed Citedin returned seven and five, all included. OpenAlex listed 12 for Endo on its work page but both result queries returned 11. Do not infer an identity for the gap. Dates in the ledger are index dates, sometimes year placeholders. Thirteen XML bodies, one HTML article and the thesis PDF were accessible. Four had no full text on the attempted routes. One XML cited reference could not be placed in the body. Compressed citation ranges include Endo at 15 within 13–16 and Husain at 210 within 209–211. These are targeted context readings. Unchecked passages, languages, papers outside the two indexes, earlier and later versions and grouped references remain open. The [comparisons](checks.csv) include selected backward checks outside that forward set. A citation by itself contributes no evidence of repeating a claim.

Run `python -B check.py` offline. With originals named by [receipt keys](sources.json), `python -B check.py ../raw` adds digest checks, XML comparisons, independent enumeration of links and PDF extraction with Poppler. Figure 3 counts in the meta-analysis use the [prior figure check](../../2026-12-16-emc-tables/response/README.md). These are AI checks pending human review.
