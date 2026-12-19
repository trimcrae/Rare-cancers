---
id: DOC-EMC-LINKED-VERSIONS-20261219
title: Linking Japanese EMC cases to the right treatment and follow-up
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Check the treatment courses, diagnoses and follow-up that each public version can support.
scope: Packet 65. Thirteen Japanese Tier 1 records published before the December 15 cutoff.
audience: [maintainers, external reviewers]
---

# Which outcomes belong to which reports?

**One complete meeting contribution and twelve access closures.** Nineteen checks produced no new Major finding. The main risk for synthesis is attributing a later outcome to more than one patient or treating a change in external dimensions as a formal response.

| Public account | Supported interpretation | Limit for clinical use |
|---|---|---|
| [Yasuda 2005, first page](https://webview.isho.jp/cover/first?img=J00764.2006040974.png) and [summary](https://webview.isho.jp/journal/detail/pdf/10.15106/J00764.2006040974) compared with [1997 S1151](https://ndlsearch.ndl.go.jp/books/R100000136-I1572261550173561856) | A pulmonary lesion appeared four months after the initial forearm operation. Death was reported 37 months from that operation, about 33 months after detection. Four authors overlap and the later paper cites a presentation. | The two publications likely describe one patient. The 1997 title cannot supply the subsequent death or a survival benefit from repeated surgery. Preserve both versions. |
| [Okada 2002, p565](https://webview.isho.jp/cover/first?img=J00764.2002229543.png) and [summary](https://webview.isho.jp/journal/detail/abs/10.15106/J00764.2002229543) | The authors describe slight shrinkage after four courses of intra-arterial cisplatin. The largest external dimension fell from about 3 to 2.5 cm, roughly 17%. | Multiplying all three approximate dimensions gives a 65% decrease in their product. Treating that as measured tumor volume or formal response would overstate what the page establishes. The same-title Keio report has a different author group. |
| [Matsubara 1998, p204 right](https://www.jstage.jst.go.jp/article/jjscc1962/37/Supplement1/37_Supplement1_71/_pdf/-char/en#page=134) | Item 230 describes Class V aspiration in May 1997, concordant histology and wide excision in June. The authors report continuing observation. | No duration or oncologic outcome is given. The death on the left belongs to item 229. Concordance in one patient cannot measure test performance. |
| [Kunishima 2022, p1033](https://webview.isho.jp/journal/detail/abs/10.11477/mf.1408202423) | The 15-month history before referral and the subsequent month of deliberation are different intervals. Excision and prolonged care preceded wound healing. | Earlier intervention may have helped, but neither its comparative benefit nor longer term cancer control can be determined. |

[Hashimoto, pp115–117](https://www.jstage.jst.go.jp/article/nishiseisai1951/47/1/47_1_113/_pdf) attributes a biopsy reading to the distal thigh case. Table 3 names eight biopsy interpretations in 14 earlier cases. The six dashes have no defined negative outcome. A separate source cited for CT characteristics also appears in [a later discussion of slow growth](https://www.jstage.jst.go.jp/article/skincancer1986/17/3/17_3_279/_pdf). The radiation course in that paper belongs to its own patient. Four index entries match the same 1992 publication. No patient or report merge was made.

## Review record

The recovered proceedings match a previously recorded file digest. The new verified text receipt covers the whole published contribution on page 204. It gives no credit for the remainder of the volume. The other twelve decisions retain each gap and reopening condition. Access decisions describe the free public evidence found on December 19. They cannot establish absence of every possible copy.

* [Decisions](decisions.csv) and [coverage](coverage.csv) separate review of the complete contribution from evidence in previews, summaries, indexes and actual citing passages. [Checks](evidence.csv) include compatible findings and uncertainty.
* [Versions](versions.csv), [earlier routes](prior_routes.csv) and [current requests](sources.json) identify the inputs. There were 101 distinct requests and 94 saved responses, including indexes and previews. The writer restored two files with known digests. No broad search or new candidate screen was run.
* Five AI readers worked in parallel. An independent AI reviewer challenged all 13 decisions and the lead adjudicated the [checks](challenge.csv). Reused paired screens, route histories and blinded task inputs remain in scratch. No material miss, new correction or reclassification was identified. The [run log](run.csv) separates access closures and throughput. The earlier all-tier baseline has a different case mix. Attributable usage was unavailable.

Run `python -B replay.py` from this folder for the clinical arithmetic, transcribed identities and coverage joins. Append the scratch root to verify the saved source bytes. These checks do not independently diagnose a case.

Next, use the [Teikyo record](https://teikyo-u.repo.nii.ac.jp/records/2079682) under its own existing 2002 Tier 1 ID. Check the contribution type and whether a public case narrative exists before using the two cases. Reopen the present reports only for a specific new source, correction or consequential use.
