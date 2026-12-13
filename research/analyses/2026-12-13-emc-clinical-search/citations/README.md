---
id: DOC-EMC-ONE-STEP-CITATIONS
title: Could a reader find these outcomes by following references?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Compare full article searching with reading the articles flagged by their abstracts and following direct citations.
scope: Direct citations within the previously fixed search of 659 publications.
audience: [external reviewers, maintainers]
---

# What a reader can find through references

**Both partial responses were reachable from three search hits and their references.** The two further results found by searching inside articles were stable disease. This changes what we should expect full-text searching to add in this example.

The original exercise counted what someone could extract **from** the abstract. A person searching **by** title and abstract can still read the full article. We compared four routes to the [same five trial groups](../../2026-12-13-emc-validation/README.md) after learning their identities. Each had one qualifying paper in this set.

| Route within the 659 reports | Papers selected | Known groups reached | Excluding the chart assignment |
|---|---:|---:|---:|
| Read the three reports flagged by title or abstract | 3 | 2 | 2 |
| Also open the papers those three cited | 12 | 3 | 3 |
| Also open papers citing any of the original three | 13 | 3 | 3 |
| Search inside articles for disease terms and examine all hits | 44 | 5 | 4 |

The first three hits were [Morioka](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/), [a review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) and [the cabozantinib study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/). Reference 55 of the last paper is the [sunitinib and nivolumab trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/). Reading those linked reports reaches both partial responses and the Japanese stable outcomes. Full article searching further identifies a [sorafenib appendix](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716936/) restricted to participants with long control and an [anlotinib chart](https://pmc.ncbi.nlm.nih.gov/articles/PMC11443219/). The results cannot supply treatment probabilities.

## Scope and checks

This exploratory comparison was planned after seeing the five results. We used the [original article list and source hashes](../../2026-12-13-emc-trials/survey/frame.csv), [PubMed receipts](../../2026-12-13-emc-trials/survey/queries.json) and [revised decisions](../../2026-12-13-emc-validation/reread/assessments.csv). We looked for each of the three articles in structured reference lists across the 659, and for each of the 659 in the three lists. We used any match by PubMed identifier, DOI or normalized title of more than 26 characters. All eleven detected links matched by all three. Four papers lacked a DOI from their PubMed metadata. Seven files lacked a parseable structured reference list. The [link table](links.csv) records those gaps alongside the reference positions.

The three citation starting points and all five outcome papers had parseable references. Missing lists in other papers could change the number of forward citations. The table measures routes to known papers. We did not adjudicate every cited paper anew. Citations beyond one step, papers outside the 659, citations to conference versions, registry searches, author searches or other term sets could change the comparison. The sets overlap. Selection counts do not measure review time or sensitivity. More extensive citation searches can reach additional groups.

Run `python check.py` here to check saved results. With lxml, pass the original `core/raw` directory as an argument to verify source hashes and extract links again. The local raw archive is not distributed.
