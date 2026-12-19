---
id: DOC-EMC-MARKER-COMPARISONS-20261219
title: Do published responses support a claim of uniform treatment resistance in EMC?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Reassess a disease-wide statement against prepublication reports and preserve diagnostic comparisons.
scope: Packet 74 covers ten priority reports under amendments 4 through 8.
audience: [maintainers, external reviewers]
---

# Do the reports support uniform resistance?

**No.** [Boyd, 2012, abstract sentence 3](https://pubmed.ncbi.nlm.nih.gov/22804337/) says “EMC is uniformly resistant to chemotherapy and radiation therapy.” This statement precedes the discussion of children. It applies to the disease as a whole. A reader could wrongly dismiss any possibility of response. The public record supports a narrower interpretation. **Responses have been reported, but the likelihood and duration of benefit remain uncertain.**

| Claim | Evidence available before the article | Limit |
|---|---|---|
| Uniform chemotherapy resistance | [McGrory, Results, Response to Chemotherapy](https://web.archive.org/web/20231205072048/https://journals.lww.com/clinorthop/fulltext/2001/01000/extraskeletal_myxoid_chondrosarcoma.25.aspx) reports four nonresponses, one partial response followed by relapse and one complete response among six treated for systemic disease. [Drilon, Results and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) found no objective responses in 32 courses among 21 people and specifically discussed those two earlier responders. | Count those two once. Generally poor activity is compatible with exceptions. Older diagnoses and response criteria may differ. |
| Uniform radiation resistance | In a [two-case report, last two abstract sentences](https://pubmed.ncbi.nlm.nih.gov/12909830/), curative surgery was impossible. Both received radiation and one tumor regressed. In a [bronchial case, pp 625–627, Figs 2–3](https://www.jstage.jst.go.jp/article/internalmedicine1992/37/7/37_7_625/_pdf), mechanical treatment had already reopened most of the airway before irradiation. Subsequent shrinkage involved residual disease. | The first abstract does not specify which case regressed. The second cannot isolate radiation effects. Neither establishes a survival benefit or a whole-patient response. |

The [archived publisher abstract and bibliography](https://web.archive.org/web/20250106204423/https://onlinelibrary.wiley.com/doi/10.1111/j.1600-0560.2012.01943.x) include Drilon and McGrory. Without the article body we cannot place the citations precisely or assess qualifications there. The radiation comparisons are independent evidence. Later [Table 2 in the anthracycline series](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) records four partial responses among ten evaluable patients, with one additional unevaluable patient. That later series informs present interpretation only.

The clinical assertion moves Boyd into Tier 1. Identity and follow-up of the reported adolescent case remain unresolved. No treatment choice or benefit for this patient can be inferred. The prior root `boyd-resistance` now qualifies as **Major** after eligibility review. Both clauses support one regraded finding. The initial radiation reading emphasized debulking. An independent review identified the separate two-case report, and a further reader confirmed the comparison. No new discovery, patient harm or publisher correction is counted.

## Diagnostic and research findings

* [Lenz](https://pubmed.ncbi.nlm.nih.gov/36563884/) reports 17 tumors, 16 stained and 12 with successful molecular testing. Between eight and twelve molecular successes could be among the 13 stain positives. Marginal totals do not identify the intersection. Five met a stricter staining rule.
* [Filion and Labelle](https://pubmed.ncbi.nlm.nih.gov/22592656/) has two accessible figure previews and three supplements. Each spreadsheet contains 47,323 distinct probes. Requiring a fold change above two and nominal P below 0.05 reproduces 317 and 41 probe rows with 11 in common. The 317 include 272 distinct nonblank symbols. This reconstruction concerns the model and does not establish clinical targets. Keep the later wording under the existing marker comparison.
* Scope for three indexed works was resolved separately from their unverified findings. A Japanese dissertation and a journal entry grouped by the index cannot establish two distinct models. The SAGE free label, OUP or repository article and NDL item remain open.

## Verification

[Decisions](decisions.csv) link the [31 checks](evidence.csv), [coverage](coverage.csv), [public versions](versions.csv), [prior routes](prior_routes.csv), [new requests](sources.json) and [reused screens](screen_links.csv). No new screens. [Independent checks](challenge.csv), [report reviews](reports.csv), [rechecks](rechecks.csv) and [six root decisions](judgments.csv) record the disagreements. Seven access closures reduce unfinished priorities from 53 to 46. None earns a full audit. [Run log](run.csv) separates reclassification from throughput. Actual usage is unavailable.

Run `python -B replay.py` here for public ledger checks. Add `/workspace/scratch` with the saved sources and xlrd to check file hashes, the original passages and the two spreadsheets. Next verify the available meeting reports, including the diagnostic comparison against the inaccessible Vargas letter. Reopen these records only on the listed triggers.
