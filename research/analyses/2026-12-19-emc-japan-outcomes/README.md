---
id: DOC-EMC-JAPAN-OUTCOMES-20261219
title: What does the 1997 Japanese combination treatment report establish?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Distinguish actual clinical information from treatment labels and overlapping case citations.
scope: Packet 66. Ten existing Tier 1 records from Japan, including one confirmed alias.
audience: [maintainers, external reviewers]
---

# What can we infer about the combination treatment?

**One title reports a marked effect in one patient.** The [archived Japanese entry](https://web.archive.org/web/20210728183012/https://ci.nii.ac.jp/naid/10008724509) identifies concurrent radiation, intra-arterial chemotherapy and hyperthermia. Its English heading describes the regimen. Neither heading gives a measurement, a response definition, the treated site or a duration. The archive lists eight references and three citing publications.

[Yoshino and colleagues](https://www.jstage.jst.go.jp/article/skincancer1986/17/3/17_3_279/_pdf) discuss generally low sensitivity to radiation and chemotherapy on p281, citing Sasaki as reference 4 on p282. A favorable case with combined treatment can coexist with a low general response rate. The public evidence cannot quantify either. The delayed shrinkage following 19 fractions of 2 Gy belongs to Yoshino's own patient. The other two citing passages remain unavailable. Neither the citation links nor the drug names from a neighboring reference establish Sasaki's individual treatment components or their efficacy.

## Patient and publication identity

* The [1999 meeting item](https://search.jamas.or.jp/link/ui/1999267344) and the [42-patient series](https://pubmed.ncbi.nlm.nih.gov/12599237/) share several authors. The earlier item gives no denominator we could add. The [2004 meeting title](https://search.jamas.or.jp/link/ui/2004309092) describes EMC after a marrow transplant. It provides no evidence for treating EMC with transplantation.
* The [2000 meeting record](https://search.jamas.or.jp/link/ui/2000253069) mentions t(9;17). The [later series](https://pubmed.ncbi.nlm.nih.gov/11679947/) reports 11, 1 and 3 tumors across three transcript categories, accounting for 15 of 18 tumors. We cannot link a specific assay result to the meeting patient.
* Teikyo's [2009](https://teikyo-u.repo.nii.ac.jp/records/2056915) and [2016](https://teikyo-u.repo.nii.ac.jp/records/2042968) cytology records describe three cases and one case by title. Shared authors with a [later comparison](https://pubmed.ncbi.nlm.nih.gov/34569497/) cannot identify the earlier patients as the leiomyosarcoma mimic or as EMC controls. Compare the [1990 orthopedic report](https://teikyo-u.repo.nii.ac.jp/records/2075750) and [2002 proceedings](https://teikyo-u.repo.nii.ac.jp/records/2079682) separately.
* [Ishiwa 1995](https://cir.nii.ac.jp/crid/1390282680717356928) has two NAIDs and one DOI. [OpenAlex](https://openalex.org/W2887178338) uses the English title and NAID 10007725921. That identifier links the English record to the Japanese [prior review](../2026-12-19-emc-japanese-series/README.md). The [crosswalk](linkage.csv) retains both titles. Four previous checks and the access decision remain attached to the DOI. This removes one unchecked duplicate.

## Verification and limits

The [nine access decisions](decisions.csv) preserve outstanding questions and concrete reopening triggers. No new full study text or Major finding emerged. [Checks](evidence.csv) separate supporting evidence from unresolved attribution. [Coverage](coverage.csv) leaves unavailable sections open. [Earlier versions](versions.csv), [earlier routes](prior_routes.csv) and [requests](sources.json) document the search. The 77 responses with saved bytes from 101 requests include indexes and searches. No single failed request established exhaustion.

Five AI readers each handled two records. A separate AI reviewer checked all ten including the alias, and the lead reconciled the [challenges](challenge.csv). Paired title records and blinded tasks remain in scratch. The alias changed the sort order among works with zero citations. Twelve additional decisions selected for checking changed only in rank, including a previously limited completion. Their existing independent judgments were verified and reused. No change to the top 100, no new screens and no new patient count. The [run log](run.csv) separates the nine closures from the merge. Usage was unavailable.

Run `python -B replay.py` here to reproduce the joins and arithmetic. Append the scratch root to verify source bytes, the common identifier and the primary count comparison. Next, check the remaining Tier 1 meeting reports on clinical outcomes and diagnostic changes. Reopen Sasaki upon access to pp55–59, a detailed treatment account or a consequential reuse.
