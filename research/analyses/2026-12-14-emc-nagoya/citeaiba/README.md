---
id: DOC-EMC-AIBA-CITATIONS
title: How later papers used the pazopanib lung series
kind: memo
date: 2026-12-14
last_verified: 2026-12-14
status: live
audience: [external reviewers, maintainers]
scope: Twelve citing records with deposited references, update indexes and linked data.
purpose: Check whether later evidence resolves the diagnosis or event sequence for patient 8.
---

# What the 83% figure can tell us

**Five of the six people with a cavity in a lung tumor also had a collapsed lung.** One was 15. The [Aiba supplement](https://ndownloader.figshare.com/files/28867004) covers 20 people with different tumors treated with pazopanib. The 83% figure describes the small group with cavities. It cannot estimate the chance of lung collapse for a person with extraskeletal myxoid chondrosarcoma (EMC).

[Morakote et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10947454/) give 83% for adults with soft tissue sarcoma in a Discussion sentence about people with tumor cavitation. The grouped references are Interiano on pediatric and young adult tumors, Aiba (16) and Tian on osteosarcoma. The direction of the fraction fits Aiba. The age description needs care. Restricting Aiba to listed ages 18 and older gives **4/5** with a collapsed lung among those with cavities. The attribution is an inference from the grouped references and matching fraction. Morakote's own observation was 3/5.

- The [original Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC8284672/) describe cavities preceding collapse and state that no one without collapse developed a cavity. In S1, row 5 has a cavity and no recorded collapse. Row 2 had a pre-existing cavity. Row 4 lists both events at two weeks, which cannot order them within that interval. All five people with collapse have a cavity recorded somewhere in their histories. Neither fraction demonstrates the sequence.
- [Ohmura et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9807701/) repeat the reported association with an 800 mg daily dose. The [counts](strata.csv) agree with S1, with collapse recorded in 4/7 at 800 mg and 1/13 at lower listed doses. Differences in underlying disease, dosing over time and timing of events limit any causal interpretation. The [Japanese surgical case](https://www.jstage.jst.go.jp/article/jacsurg/38/1/38_50/_pdf) discusses drainage by depth. Aiba defines central lesions as more than 5 mm from the pleura. Avoid assigning lesions exactly 5 mm away to that group.
- The other four inspectable bodies discuss toxicity, potential mechanisms or clinical management. [Konstantinidou et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12076265/) cite Aiba for a comparison with other drugs. Aiba's pazopanib series alone cannot establish differences from sunitinib or sorafenib. No inspected citing context supplied patient 8's myxoid subtype, molecular confirmation, scan dates or a revised lung response. Keep the [earlier diagnostic and timing limits](../../2026-12-14-emc-interferon/phrase/README.md).

## Coverage and unresolved records

[All 12 DOI records](citations.csv) have Aiba's DOI in their Crossref references. OpenCitations (OC, 10) and Semantic Scholar (SS, 9) together yielded 12. Europe PMC (EP, 9) and PubMed cited-by links (PM, 6) added none. Crossref's total of 12 agrees numerically. OpenAlex merges the [earlier preprint](https://doi.org/10.21203/rs.3.rs-115852/v1) with the journal article and reports 13. Its citing list was rate limited. The discrepancy remains unresolved. Crossref, EP and OC returned no separate preprint citations. Exact-title searches in EP and PMC added no new citing work.

Only seven bodies were inspected. Four abstracts leave in-text usage unknown. Count the [Tamefusa preprint](https://doi.org/10.21203/rs.3.rs-6739188/v1) and [journal paper](https://doi.org/10.1093/jjco/hyaf191) as a likely overlapping series given matching lead author, center and all 21 diagnoses, none EMC. Their approximately three-month stable disease counts differ (eight versus seven). The [Reactions Weekly preview](https://link.springer.com/article/10.1007/s40278-023-31193-z) describes five cases with Aiba as sole reference. Treat as derivative pending full text. **Next priority** is to check that synopsis if openly released for any explicit subtype or timeline and trace any extra detail back to primary documentation.

[Crossmark](https://crossmark.crossref.org/dialog/?doi=10.1371%2Fjournal.pone.0254866), Crossref updates and PubMed linked comments yielded no correction. The DataCite related-identifier searches found no extra deposit. Figshare returned four figures, one table and S1. [S1 version 1](https://api.figshare.com/v2/articles/14996861/versions) was the only version listed and matched the PMC file byte for byte. These checks cannot rule out unindexed materials.

## Recheck

See [question](plan.txt) and [requests, UTC timestamps, hashes and access failures](sources.json). Run `python -B check.py` for offline count and provenance checks. With original response bytes stored under their manifest keys, `python -B check.py CACHE_DIR` also checks hashes, citation membership, selected passages and S1 counts using lxml and PyMuPDF. Count each person once for any recorded pneumothorax, including after cessation, treating a blank as no recorded event. Live metadata can change. AI extraction and Japanese interpretation await human review.
