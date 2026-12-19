---
id: DOC-EMC-SHOULDER-CALLOSUM-20261219
title: What can readers infer from the shoulder case and two callosal reports?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Bound conflicting treatment advice to its accessible version and prevent duplicate case counting.
scope: Packet 68. Ten existing Tier 1 reports.
audience: [maintainers, external reviewers]
---

# Conflicting advice after surgery

**One new Major finding concerns what readers can safely conclude from an indexed English abstract.** The [2000 shoulder report](https://doi.org/10.7096/JPSA.200009.0007) appears in [OpenAlex W2295570561](https://openalex.org/W2295570561). We recovered all 160 positions of that abstract. We could not check the original six pages. The attribution to the authors, a translation or the index remains unresolved.

| Passage in S048 | What a reader might take from it | What can be supported |
|---|---|---|
| Positions 37–67 | Consider adjuvant radiation or chemotherapy for cellular tumors, scant myxoid matrix or distant metastases. | The authors’ reported preference for surgery is consistent with selective use of additional treatments. This case does not test the selection criteria. |
| Positions 68–118 | Local recurrence and lung metastasis occurred a year after marginal excision and postoperative radiation. Chemotherapy was advised and declined. | Radiation effect cannot be isolated from the operation or disease course. There was no observed chemotherapy response or toxicity in that account. |
| Positions 119–143 | The abstract then says there are “no roles” for radiotherapy and chemotherapy and invokes agreement with the literature. | A restriction to routine, combined or stand-alone use might reconcile the statements. The indexed passage gives no such restriction. **Do not cite this abstract to rule out either treatment.** |

That conclusion concerns the internal guidance. It makes no claim that either treatment helps a particular patient. An [earlier chemotherapy series](https://pubmed.ncbi.nlm.nih.gov/7900708/) explicitly cautioned about its small numbers. A [1998 airway case](https://pubmed.ncbi.nlm.nih.gov/9711893/) involved more than radiation alone. The later comparisons in [the evidence table](evidence.csv) use distinct endpoints. We have no basis for attributing these references to the shoulder report.

The journal name returned by the index does not fit the Airiti identifier. The [ISSN record](https://portal.issn.org/resource/ISSN/1025-1375), DOI, pagination, title and article identifier support retaining this report separately from the 2006 axillary case. The journal mapping contributes no additional clinical finding. Reopen on a scan of pp182–187, a bilingual source, a correction or a version resolving the scope of the advice.

## Two reports may describe one patient

The [2018 pathology issue](https://web.archive.org/web/20200714135655/http://med.wanfangdata.com.cn/Periodical/Issue?id=zhblx&year=2018&issue=6) and [2019 radiology issue](https://web.archive.org/web/20200714140751/http://med.wanfangdata.com.cn/Periodical/Issue?id=zhfsx&year=2019&issue=5) show the identical title 胼胝体原发性骨外黏液样软骨肉瘤一例. The links for 岳振营 and 田昭俭 have matching author identifiers. Keep the publications separate, link them for possible overlap and withhold an independent second patient count.

Only the [2019 indexed account](https://openalex.org/W3030437147) provides the 40-year-old man's imaging, INI1 loss and reported EWSR1–NR4A3 fusion. The assay details are unavailable. The [2018 title record](https://pubmed.ncbi.nlm.nih.gov/29886600/) cannot confirm those observations. The 2013 intracranial report has different authors and an unspecified compartment.

## Series checks and access

* [Huang](https://pubmed.ncbi.nlm.nih.gov/26791550/) describes seven cases across six named sites. [Xu](https://pubmed.ncbi.nlm.nih.gov/24713246/) describes five, including two toe tumors. The two cellular cases cannot be mapped to those toes. The clinical series have overlapping calendar windows and different institutions. Their summaries cannot prove twelve distinct patients.
* [Mi](https://pubmed.ncbi.nlm.nih.gov/1725971/) reports diffuse S100 staining in six of six. [Ye](https://doi.org/10.1007/s11670-008-0230-x) reports six positives among nine. Even identical numerators cannot establish reuse. Preserve the specific denominators.
* The Wanfang issue listing for Huang linked to a login screen. Other issue listings gave titles and author details. Requests returning 262, two archive timeouts and rate limits were inconclusive. The assessment also used prior receipts, alternative indexes, article and repository checks, and independent review. No free full version was verified for any of the ten. Each remains Partial or Inaccessible with a separate dated access decision.

Five AI readers each assessed two reports. A separate AI reviewer challenged all ten and the lead adjudicated the [evidence](evidence.csv). See [coverage](coverage.csv), [independent checks](challenge.csv), [source versions](versions.csv), [prior routes](prior_routes.csv), [retrieval outcomes](sources.json) and [decisions with reopening conditions](decisions.csv). New access decisions take unfinished priorities from 119 to 109. One clinical eligibility and tier confirmation, no tier moves, no new full audits. The [run log](run.csv) includes overlap with packet 67 and no attributable usage data.

Run `python -B replay.py` here to check the joins and arithmetic. Add the scratch root to verify hashes, the indexed passages, issue entries and shared author identifiers. Next, check existing high-priority pulmonary and cardiac reports and the series with possible publication overlap. Keep the 15 December cutoff and later work separate.
