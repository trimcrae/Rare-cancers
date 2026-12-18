---
id: DOC-EMC-ELIGIBILITY-20261218
title: How much do we know about the patients behind each EMC result?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Recover patient groups behind aggregate clinical results and test the effect of incomplete reporting.
scope: Packet 27 of the systematic review through amendment 3. AI checks awaiting independent human verification.
audience: [external reviewers, maintainers]
---

# How much do we know about the patients behind each EMC result?

**The lung survival graph could reflect very few people late in follow-up.** The [registry paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9303001/#F5) identifies 23 records with lung involvement at diagnosis among 164 assessed for distant spread. It does not show how many people with extraskeletal myxoid chondrosarcoma (EMC) were still under observation at each step. The line could start with either 19 or 23 people. The last visible decline fits one death among five then at risk under a narrow reading of the plotted line. Other explanations survive a wider tolerance. See the [source comparisons and numerical sensitivity test](sites/README.md). No estimate of a particular patient's chance of survival follows.

## What a reader can safely carry forward

| Source | Supported interpretation | Open question |
|---|---|---|
| [Surgical series of 37](meeting/README.md) | Five already had metastases at diagnosis. The abstract describes a 58.87-month median time free of distant metastasis for the whole group. | Did those five enter the analysis, and when? The prognostic marker MLR also lacks a definition. |
| [Two immunotherapy reviews](immuno/README.md) | Four EMC participants were among 52 phase II participants. The central 5.6-month progression-free median comes from 49 people with several sarcoma types. | Which patients contributed to each endpoint? The later review's year label needs verification. |
| [Cabozantinib study](geis/README.md) | EMC qualifies under the named histologies. The registration estimates 66 people across four groups. People switching after at least four cycles receive two drugs after the switch. | Actual EMC enrollment, crossover exposure and benefit remain unknown. |
| [Checkpoint inhibitor safety](safety/README.md) | One person with EMC appears in a series of eight with celiac disease after treatment. A later paper cites the same case with a misspelling. | No individual regimen, outcome or exposed EMC denominator. The formal correction restores an author initial. |
| [Swedish clinical cohorts](swedish/README.md) and [fusion analysis](fusion/README.md) | Matching numbers and rare diagnoses support two cases shared with the larger series, which includes another case. One also appears in the fusion analysis. | No formal patient crosswalk. Avoid adding two, three and one as six patients. |
| [Parotid review](parotid/README.md) | Two EMC entries are part of a larger mixed series. | The source cases and individual contribution to surgical outcomes cannot be identified reliably. |
| [Diagnostic controls](mimics/README.md) and [1996 meeting abstract](geis/README.md) | Nine controls recur in a classifier reference set. Early testing reports likely share the same six fusion-positive EMC cases. | Verify independence before estimating diagnostic performance. An unperformed test cannot substantiate a second negative. |

[Human verification queue](priorities.csv) · [All checks](evidence.csv) · [Report keys and links](reports.csv) · [Independent AI challenge](challenge.csv) · [Tracker](../../emc-review-progress/README.md)

## What changed

Compared with [9535a9c87b](https://github.com/trimcrae/Rare-cancers/commit/9535a9c87b), 13 additional full AI audits include six former partials, four untouched records and three new discoveries. Eleven are Tier 1 and two Tier 2. This includes the dated public trial record and two complete published meeting abstracts. Scope ends at the identified public version. Posters, later reports, patient records and other abstracts in a collection require separate evidence. Thirteen more Tier 3 records received targeted checks. One historical pathology report remains inaccessible. There were no exclusions. [Changes by record](transitions.csv) separate assignment changes from completions.

The 213 checks across 36 records include 85 compatible, 60 conditional, 44 unresolved, 23 conflicts as printed and one public correction. Of the 23, **22 concern mixed populations or other context**. The single new qualifying group is a secondary spelling discrepancy in the safety review. No prior group became active through reclassification. The [notice](https://pmc.ncbi.nlm.nih.gov/articles/PMC7368468/) concerns only the author name. The spelling issue is separate. No independent clinical event or publisher confirmation of clinical error is inferred. Fifteen downstream checks remain separate from original findings.

## Discovery and quality control

The [239 discovery rows](additions/discovery.csv) preserve repeated retrievals. Of these, 138 link to earlier identifiers or a prior discovery in this batch. The [101 new records](additions/records.csv) include 80 from a broad celiac disease and checkpoint search. Many are peripheral or meeting collections. Of the 101, 87 remain pending, ten partial, three fully audited and one inaccessible. Three newly indexed records in the 16–18 December update had first publication by 15 December. No change to the cutoff. Exact query strings, request outcomes and hashes are in [the discovery receipts](geis/sources.json) and each section. Full inventory and ranking refresh remain due at synthesis.

Two independent strong AI readers returned [paired votes](screen/votes.csv). There were nine publication-type differences and one materiality difference. The uterine series at rank 12 remains open. The [ranked roster](screen/roster.csv) hashes the titles and abstracts. The router selected 90 screens, 137 checks and two report decisions. Independent risk checks raised the total to 101 screens, 164 checks and 35 report reviews. All 13 full audits and all non-routine findings received challenges. See [recorded resolutions](challenge.csv).

Both abstract readers missed the secondary case at rank 11. A spelling search had already recovered the full passage. **Do not rely on a negative title agreement to skip a positive full-text hit.** Strong readers checked all 11 unsampled agreements against original articles and followed both other ambiguous diagnostic phrases, including table images. Rank 26 names extraskeletal chondrosarcoma without a myxoid qualifier. Rank 32 uses an unusual term in the discussion of a different cancer. Both remain open. No title-only exclusion. Earlier screening votes remain visible as recorded. An initial replay list used CS40 instead of CS38 for one Southern result. The table and independent check corrected the specimen before release. No change to the combined yield.

## Reproduction and handoff

Run `python -B replay.py` here. Add a local capture directory containing the nine named section folders and their raw subfolders for byte and source checks. Raw material stays outside version control. The extended check uses Poppler, Pillow, scientific Python and openpyxl. [Discovery replay](discovery.py) accepts the same folder and an optional new file for ranked JSONL. The join uses the frozen mapping of previously known identifiers. Run `python -B workbook.py /path/to/review.xlsx` for a filterable review copy and blank human decision sheet.

The [run log](run.csv) records 13 net completions versus the pre-change average of 27.2. The preceding five checkpoints averaged 35.6 and included different workloads. No measured cost or usage per audit is available. Retain strong review and deterministic reuse. The lower-cost screen remains suspended.

**Next** inspect the [Swedish transcriptomic cohort](https://pubmed.ncbi.nlm.nih.gov/41661217/) starting with the Figure 1 histology legend and the linked tables. Test whether sample numbers match 44, 107 or 263 before adding observations. For the surgical series seek a later report or poster with the metastatic eligibility and time origin. For the registry seek the actual selection code and a subtype-specific risk table. Reopen the 1999 case on a new access route. The human review priorities stay open.
