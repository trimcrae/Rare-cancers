---
id: DOC-EMC-JAPAN-FOLLOWUP-20261218
title: Which sarcomas accounted for the Alliance responses?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Check attribution in the original Alliance appendix and trace three Japanese citation questions.
scope: Partial AI follow-up of four records and one inaccessible report. Human verification pending.
audience: [external reviewers, maintainers]
---

# Which sarcomas accounted for the Alliance responses?

**No confirmed responder was labeled EMC.** The [original publisher appendix](https://ars.els-cdn.com/content/image/1-s2.0-S1470204518300068-mmc1.pdf#page=7) gives histologies for all eight confirmed responses in initial treatment. The [manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC6126546/) lists one EMC assignment per arm. The single-agent patient may never have started and the combination patient could have been ineligible for efficacy analysis. Individual outcomes, stable disease and response rates in EMC remain unknown.

## What the appendix resolves

Use printed page 6, Table 1, with the manuscript Results. The confirmed single-agent responses were in alveolar soft part sarcoma and nonuterine leiomyosarcoma. The manuscript abstract names undifferentiated pleomorphic sarcoma and sarcoma of unspecified type. The latter fits an **unconfirmed** response at 51.1 weeks. All three pleomorphic sarcoma rows are on combination therapy. The [registry](https://clinicaltrials.gov/study/NCT02500797?tab=results) count of two survives this comparison. Check the published final wording and any pathology revisions before attributing the abstract discrepancy to another version. See [earlier review](../../2026-12-18-emc-horizons/alliance/checks.csv), al29-05 and al29-15.

The two original plots on pp7–8 mark 20% growth. They reinforce [all33-09](../../2026-12-18-emc-trialdata/alliance/checks.csv). A graph relative to study entry cannot reconstruct progression from the smallest sum under [the posted protocol](https://cdn.clinicaltrials.gov/large-docs/97/NCT02500797/Prot_SAP_000.pdf) §11.4.3.2. An additional boundary depends on version. At 15 mm short axis the appendix p2 excludes a CT node from measurable disease. The protocol p69 and [RECIST](https://recist.eortc.org/wp-content/uploads/sites/4/2015/03/RECISTGuidelines.pdf) §3.1.1 include equality. Inspect the printed symbols. Text extraction loses the underline in the protocol.

The six confirmed combination response durations give a descriptive median of 27 weeks, about 6.2 months. If progression alone ends response and other exits are censored, two events among four then three at risk take the Kaplan–Meier estimate to exactly one half at 40 weeks. No third event follows. A convention requiring a fall below one half could leave the median unestimated. Obtain event records, analysis conventions and later follow-up. Neither the original raw midpoint nor this conditional reconstruction proves the registry method. Reconcile the site table total of 82 with 85 randomized. The second manuscript DOC file remains unverified and the published appendix contains selected protocol sections only.

## Japanese source checks

- [Tanaka p76](https://doi.org/10.5795/jjscc.48.75) reference 1 can be located at volume 46 issue 5 **292–296**. [Ichushi](https://search.jamas.or.jp/link/ui/2008054526) matches all six authors in order and [CiNii](https://cir.nii.ac.jp/crid/1572543027192125824) supplies NAID 110006532707. Pages 1–6 cover [thyroid cytology](https://doi.org/10.5795/jjscc.46.1). Retain the prior citation flag once. Route Matsubara under the existing W564104909 lead for synthesis. Full article and textbook comparisons remain open.
- The [Yamamoto index](https://cir.nii.ac.jp/crid/1573105975743576576) and its [NDL entry](https://ndlsearch.ndl.go.jp/books/R100000136-I1573105975743576576) share provenance. [Hara pp400,402](https://doi.org/10.11164/jjsps.28.2_398) and [Skin Cancer p282](https://www.jstage.jst.go.jp/article/skincancer1986/17/3/17_3_279/_pdf#page=4) describe shrinkage in nearly identical terms. Obtain 東北整災紀要 31 p182 and any continuation to verify diagnosis, sequence and response independently.
- [Fujita p169](https://doi.org/10.18907/jjsre.15.2_165) describes follow-up beginning at six months. Hara lists a five-month death attributed to the [same 1972 series](https://pubmed.ncbi.nlm.nih.gov/4261659/). Check inclusion, time origins and whether the range refers to survivors before alleging a discrepancy.

See [checks](checks.csv), [coverage](coverage.csv), [plan](plan.txt) and [receipts](sources.json). New retrievals were on 18 December 2026 UTC. Failed routes include J-STAGE p292, the 1972 publisher, second supplement guesses and trial history. The archive query yielded only an index. Prior notice checks stand pending a fresh search before synthesis. No clinical effect, treatment recommendation, new eligibility decision or full audit follows. Run `python -B check.py` offline or supply the receipt directory as an argument with PyMuPDF installed. Visual symbol checks still require original pages.
