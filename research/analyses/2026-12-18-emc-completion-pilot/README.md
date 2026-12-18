---
id: DOC-EMC-COMPLETION-PILOT
title: How many metastases first appeared after surgery?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Separate existing metastatic disease from postoperative observations and document retrieval of priority sources.
scope: Packet 35 under amendment 3. Public reports to 15 December 2026. Independent human verification pending.
audience: [external reviewers, maintainers]
---

# How many metastases first appeared after surgery?

**The surgical series cannot tell us.** In [Minami et al., Table III](https://ar.iiarjournals.org/content/anticanres/40/2/1035/T3.medium.gif), all ten patients whose tumors invaded an anatomical barrier were recorded as having metastasis after surgery. Two already had metastatic disease at the first visit. The eight initially classified M0 all had a positive postoperative observation. Even for those eight, we lack the dates needed to place first spread relative to surgery. Across the 25 without invasion, the margins allow one to seven positive postoperative observations among 19 initially M0.

The published counts support a descriptive association. They cannot quantify the chance that an individual will develop new metastases after surgery. This distinction holds independently of the three printed table problems.

| Original claim or comparison | Best-supported reading | What remains unknown and why it matters |
|---|---|---|
| [Minami, Tables I–III](prior/README.md) give 9.3% and 8.5% for three local recurrences | Three of 35 is 8.57%, or 8.6% to one decimal | This is a crude count. A time-specific recurrence probability needs follow-up data. |
| Table III gives 8 (51.4%) higher-grade patients without invasion | Both margins give 18 if the other cells stand. 18/35 gives 51.4% | Verify the original cell before comparing subgroups. |
| [Table II](https://ar.iiarjournals.org/content/anticanres/40/2/1035/T2.medium.gif) gives 89.2% five-year survival among seven trunk cases | Under ordinary Kaplan–Meier estimation, no death gives 100% and a first death leaves at most 6/7 or 85.7%. Earlier censoring can only lower that bound. | A label swap could explain the row. Withhold the site-specific estimates until the source output is available. |
| [Kong, Table 2 and curves](surg/README.md) | Swapping two durations alone fails the recurrence or follow-up constraints on a common clock | Patient identities and clocks remain unresolved. Preserve the five recorded survivors under observation without inferring treatment benefit. |
| [Japanese case series](jp/README.md) gives 50 months before lung spread | The starting event is unclear | No defensible survival interval. In the separate omental abstract the 12 cm measurement is from imaging. This supersedes our earlier description of two measurement methods. |
| [Two tracer reports](tracer/README.md) and [the 1991 comparison](casesb/README.md) | Separate uptake observations from mechanisms. The 34 muscular cases in a cited comparison concerned mesenchymal chondrosarcoma. | Do not apply those site frequencies to EMC. The historical precedent and mechanisms remain uncertain. |
| [2017 case](cases/README.md), [clavicle case](older/README.md) and [plantar report](foot/README.md) | Verify figure calls, staining statements and cited denominators separately from treatment and diagnostic histories. | Check historical comparator wording and overlapping patients before pooling. |
| [Diagnostic poster](path/README.md) and [four computational versions](preprint/README.md) | Preserve the documented tests and the reproducible arithmetic. Four versions describe one analysis. | Marker exclusion, available selection information and version support constrain interpretation. The modelled fraction does not establish clinical benefit. |

In the plantar review, the Drilon survival figures reproduce the earlier text. Retain the original curve question without a second problem count. The review table contains 21 entries across foot, toe and ankle labels. The claim of 16 primary foot cases remains unresolved, with source linkage still open.

The [human review sheet](priorities.csv) links claims, comparisons, interpretations, limitations and clinical importance to source locations. [All comparisons](evidence.csv) retain matching results and uncertainty. [Independent AI checks](challenge.csv) cover the routed tasks and specific additional risks. Three comparator citation errors across the plantar and imaging studies stay outside the primary and secondary root count. No new human adjudication or publisher correction was established. [Scope decisions](transitions.csv) and [record counts](reports.csv) distinguish paper-level decisions from repeated checks.

## Source collection and limits

The [pre-review queue](intake.csv) includes all 386 unfinished priority records at entry. We checked 578 distinct public locations across 585 [record and URL pairs](routes.csv), including prior receipts. **45 records** had a PDF or article XML candidate, including 27 prior partials, 17 pending and one previously inaccessible. Another 90 had HTML without a PDF or article XML, 231 returned neither of those formats nor HTML on these routes and 20 had no direct route identified. This is a file inventory. It does not establish the number of obtainable articles. Some locations supply a programme, preview, wrong version or unrelated landing page. Earlier section archives can contain material outside these routes.

The first assignments were underway when collection was expanded. A repeat pass over the same snapshot used the cache without new requests. OpenAlex locations came from the saved work IDs, with no reranking. Europe PMC locations came from exact PubMed IDs. We also checked NCBI LinkOut for the 25 PMID records still lacking a route, retained only publication links and tested the modern journal archive after an obsolete abstract link failed. The three Japanese programme pages preserve full issue hashes and page numbers. No paywall bypass or paid access. See the [cache guide](../../emc-review-progress/README.md#collect-the-priority-papers-before-assigning-audits), [selected access checks](access.csv) and [attachment receipts](attachments.csv).

## Handoff

Start the next run with a cache refresh against current main. Review the fixed-panel preprint with all three newly recovered attachments. The 148-entry archive has been inventoried only. Independent challenge found two more byline differences. We rechecked the entire 23-item bibliography and kept the review partial because historical case-level evidence is still missing. Verify which earlier data were reused before comparing estimates. Next resolve accessible partial reviews by matching each missing item to a distinct source. Preserve the pending Ogura stage comparison and four unavailable incoming passages. Hold the additional citing lead identified in the Minami source work for synthesis.

Use `python -B replay.py` here for offline checks and `python -B workbook.py /path/to/review.xlsx` to rebuild the review sheet. Replay optionally accepts the original packet scratch directory for source hashes and blinded task reconciliation. The [starting queue](baseline.csv), [dated plan](plan.txt) and [run log](run.csv) preserve the change in workflow and comparison limits.
