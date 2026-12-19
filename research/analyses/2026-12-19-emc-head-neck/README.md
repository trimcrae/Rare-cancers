---
id: DOC-EMC-HEAD-NECK-20261219
title: Which intracranial EMC cases support the reported marker pattern?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Test attribution in a diagnostic comparison and separate case evidence from later summaries of treatment and spread.
scope: Packet 60. Nine existing Tier 1 records, through 15 December 2026.
audience: [maintainers, external reviewers]
---

# Which intracranial EMC cases support the reported marker pattern?

**One example disappears.** [Wang et al., Table II, p 8, ref 26](https://pmc.ncbi.nlm.nih.gov/articles/PMC12750061/) gives Park’s tumor as positive for both cytokeratin and S-100. In [Park’s Case Report, p 247 and Fig 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3483328/) both are explicitly negative. The focal strong signal belongs to epithelial membrane antigen (EMA). Vimentin was positive. The review discusses the index tumor in relation to these historical profiles and uses epithelial markers in the differential diagnosis. Park provides no support for the sole example of the combined positive pattern in that comparison.

| Prior cases with a result | Printed in Wang | Substituting Park’s report alone |
|---|---:|---:|
| Cytokeratin positive | 2/10 | 1/10 |
| S-100 positive | 7/10 | 6/10 |
| Both positive | 1/9 | 0/9 |
| Both negative | 3/9 | 4/9 |
| Vimentin positive | 7/8 | 8/9 |

This is **one Major attribution finding** under [amendment 8](../2026-12-16-emc-systematic/protocol.md). A column shift could explain it. Cause is unknown. The paper’s PDF and XML agree. [Hong, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8561226/), leaves Park’s cytokeratin cell blank but assigns the other three markers consistently with Park. We excluded the index case and omitted blanks by marker across 12 historical rows, retaining focal and weak positives. The earlier [printed S-100 tally](../2026-12-17-emc-checkpoint/evidence.csv) still reproduces and the majority remains positive. These counts cannot establish diagnostic accuracy, exclude coexpression in other patients or change the teenager’s own results.

**Why reopen the full audit?** Wang’s remaining cytokeratin-positive row is [Dulou](https://pubmed.ncbi.nlm.nih.gov/22426765/). Hong also records positive keratin staining but differs on intensity and marker placement. Neither that abstract nor [González-Lois](https://pubmed.ncbi.nlm.nih.gov/12181708/) resolves the only two positive GFAP entries. The sole prior vimentin negative is [O’Brien](https://pubmed.ncbi.nlm.nih.gov/18568733/), whose abstract lacks a panel. A blank supplies no contradictory sign. Restoring the separately documented [Qin Fig 3C](https://pmc.ncbi.nlm.nih.gov/articles/PMC5708947/) omission as well as Park would give 9/10 positive vimentin. [Im](https://pmc.ncbi.nlm.nih.gov/articles/PMC3055022/) supports the weak S-100 result. Review of all remaining rows found no further demonstrated Major discrepancy.

We retained the [earlier coverage](../2026-12-17-emc-checkpoint/cranialaudit/coverage.csv), checked the newly material comparisons and withdrew one earlier full credit. The review remains **Blocked and audited to available evidence**. All feasible work on the available original is complete. Reopen on an original stain panel, a correction or material new use. No third-party confirmation is implied.

## Clinical checks

- [Englert](https://pubmed.ncbi.nlm.nih.gov/273676/) describes spread from foot to jaw. The stated remission under six years cannot date jaw involvement. [Takeda](https://pubmed.ncbi.nlm.nih.gov/10982652/) reports lung and bone detection 20 months after primary resection, one fracture and two stabilized sites. These are distinct quantities.
- The [ankle report](https://pubmed.ncbi.nlm.nih.gov/22438126/) has seven publicly visible panels across three figures. They support local destruction. Curative intent supplies no post-amputation outcome. O’Brien’s 20 weeks describes presentation in pregnancy. Neither treatment timing nor fetal safety follows. Dulou’s general management discussion cannot establish an individual regimen.
- Later reviews repeat one history each for [Jawad](https://pubmed.ncbi.nlm.nih.gov/1919329/) and [Ceylan](https://pubmed.ncbi.nlm.nih.gov/16816935/). Withhold their secondary follow-up intervals from original-only estimates. In [Hu](https://doi.org/10.1093/ajcp/112.2.189), the two EMC samples and four of six chordomas account for six dual-positive tumors among 25. The proposed skull-base comparison involves chordoma and myxoid chondrosarcoma of bone. No validated EMC test follows. The readers differed on priority. Retain provisional assignment pending methods.

## Access, verification and next step

[Decisions](decisions.csv) identify the independent readers, versions, access routes, gaps and triggers. Seven reports had no identifiable free original after independent access checks. Each remains partial. For example the [May 1978 issue](https://archive.org/metadata/sim_journal-of-oral-and-maxillofacial-surgery_1978-05_36_5) has restricted files. We inspected public metadata only. [Hu’s publisher page](https://academic.oup.com/ajcp/article/112/2/189/1758044) identifies a PDF also indexed as open. The archived redirect delivered no article. Keep the access question open for a stable public version. Do not replay the expiring route. [Two other searches](access_leads.csv) changed no dispositions.

The [50 distinct requests](sources.json) yielded 47 response bodies, including index errors and previews, and no new full original. Four local staging failures preceded requests and did not count. Resumed with a single writer and rechecked stored digests. [Reused receipts](versions.csv) include batch responses indexed by individual MED identifiers. All nine previously paired screens were retained. Independent AI challenge covered the 18 routed tasks and all remaining [checks](evidence.csv), including the [reversal](corrections.csv). The [challenge log](challenge.csv), [coverage](coverage.csv) and [binary decision](impact.csv) distinguish demonstrated consequences from unresolved claims. No shortcut provided scientific decisions. The earlier review missed Park’s reversal when counting the printed cells. We rechecked the whole marker comparison and dependent tallies. Future comparisons of rare marker patterns should check every contributing positive and negative exception against accessible originals.

Run `python -B research/analyses/2026-12-19-emc-head-neck/replay.py` from the repository root. Append the scratch root to verify local source hashes and reconstruct the table directly from the articles. [Run log](run.csv) records the prior five net full counts of 0, 0, 0, 0 and 1. The earlier 27.2 average covered a different mix. Attributable usage and cost unavailable. The priority backlog fell from 224 to 217 by access decisions alone. Next check existing Tier 1 reports with distinct public routes, including the metastatic Histopathology report and the liver case. Skip exhausted paths.
