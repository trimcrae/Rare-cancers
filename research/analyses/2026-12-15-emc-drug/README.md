---
id: DOC-EMC-DRUG-REPORTS-20261215
title: Which drug histories can we actually link to EMC?
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Verify treatment and outcome attribution in mixed sarcoma reports, trial results and supplementary tables.
scope: Pazopanib and regorafenib leads, with a retrospective check of links between numbered tables.
audience: [external reviewers, maintainers]
---

# Which drug histories can we actually link to EMC?

**One previously unextracted treatment history. No new measurements of lung response.** In a [Portuguese genetic profiling study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9693140/#ijms-23-14227-t006), the same published number links a confirmed diagnosis of extraskeletal myxoid chondrosarcoma (EMC) to four treatments. These are four observations about one person. Each course ended in progression, which leaves open whether tumors initially shrank or stayed stable.

| What was recorded for case 29 | What it means |
|---|---|
| Table 2, EWSR1–NR4A3 in EMC | A genetic finding supports the diagnosis. |
| Table 5, pazopanib and sunitinib | These were options. The paper documents actual pazopanib use. Regorafenib belongs to a different person. |
| Table 6, seven cycles of pazopanib, then three of doxorubicin, three of gemcitabine and four of trabectedin | We know the sequence and the reported end of each course. We lack baseline growth, scan dates, best response and the site of progression. |
| Table 6 and footnote, 18 months | Overall survival measured from starting targeted therapy. Length of benefit from pazopanib is unknown. |

The [full report and supplement analysis](regcases/README.md) extends the clinical inventory. The [earlier trial screen](../2026-12-13-emc-trials/survey/extra.csv) correctly set this retrospective cohort aside for its narrower question. The [five trial groups](../2026-12-13-emc-validation/README.md) with assignable best overall response remain five. Keep the six-month clinical letter unchanged and the standalone retrieval paper shelved. There is no basis here to compare drugs, change doses or pool these people across studies.

## How a matching number can mislead

After finding the Portuguese history, we searched the 659 trial-search articles and 285 accessible additional reports for numbered rows in tables. [Twelve reports were flagged](bridge/README.md). Six had a number that recurred in a separate table containing treatment language. Four supported an EMC treatment link, one concerned a different tumor type, and one matched ranks in a citation analysis. This test includes its discovery example. It is exploratory and cannot measure search sensitivity.

Adding an unusual gene name found a seventh cross-table match in the same 12 reports. **[Case numbers 1 and 3 appear reversed](keys/README.md)** between the clinical descriptions and Appendix Table A1 in [Salguero-Aranda et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10855420/). The narrative and figures link the person treated with nivolumab and sunitinib to NR4A2. Joining on the number alone would attach BEND2. The authors diagnose an unusual EMC. Keep it separate from NR4A3-confirmed cases. The discrepancy does not alter the [clinical history](../2026-12-14-emc-lung-growth/membership/README.md).

## The two leads from the preceding run

| Question | Result |
|---|---|
| Did the REGOSARC trial document an EMC response? | [Parent appendix and EU results](regparent/README.md) give one broad soft tissue chondrosarcoma label in the regorafenib arm and one partial response among 26 assessed in that mixed arm. There is no way to link them. The [biomarker study](regmarker/README.md) names two possible subtypes in its eligibility criteria. Read row 36 of the [earlier assessment](../2026-12-13-emc-validation/reread/assessments.csv) as eligibility only. Enrollment in EMC remains unresolved. |
| Can the Paris pazopanib cohort link a blood level to lung response in EMC? | [The 2022 article](minot/README.md) names EMC in a baseline footnote, with no secure count or individual outcome. Its main unadjusted comparison fits 92 participants under standard assumptions, consistent with the graph's starting counts, although both captions say 95. [Adding three hypothetical observations](precision/README.md) in every possible allocation preserves the direction of that unadjusted association. |
| Is there independent confirmation? | In [the November 2026 study and supplements](paris/README.md), 77 of 87 had lung metastases at entry. The diagnosis list omits the myxoid qualifier. Individual outcomes cannot be linked. Overlap with the earlier Paris series is unknown. [Other dose and tumor measurement studies](exposure/README.md) leave the same question unresolved. |

## Priority for verification

1. **Check the case numbers first.** Read the published PDF pp. 3, 5, 7, 9 and 13 alongside Table 1. The explicit reference to 1,977 supporting reads is an independent clue within the paper. A human reader should confirm the mismatch before any correspondence.
2. **Verify two statistical questions separately.** The [REGOSARC extension abstract](https://pubmed.ncbi.nlm.nih.gov/31918233/) and [EU results](https://www.clinicaltrialsregister.eu/ctr-search/trial/2012-005743-24/results) give matching adjusted estimates and intervals, but both p-values differ tenfold. For overall survival the abstract gives 0.007 and the registry 0.07. Check the full paper for different tests and analysis dates. In the Paris study, 39 people reportedly experienced dose-limiting side effects. The [regression table](precision/README.md) does not reproduce that count under conventional assumptions. Preserve the published values pending verification. Both questions concern mixed cohorts.
3. **Next public-data question.** Can supplementary treatment tables in molecular profiling studies confirm other actual EMC treatment courses? Start with the [FRONTAL report](https://pmc.ncbi.nlm.nih.gov/articles/PMC12939597/) and related publicly released tables with explicit subtype labels. Look for dated growth and lung measurements, and check for reuse of the Portuguese series. Check the [remaining Dutch exposure records](exposure/README.md) if the profiling tables are unavailable. Avoid repeating the same full-text searches without a new source.

## Reproduction and limits

Run `python -B replay.py` in this directory for nine checks on the extracts with Python 3.12, lxml and SciPy. Add the cache root for source-backed checks using each section’s raw folder, with the original article files in `bridge/raw/cache` and Poppler's pdftotext available. The [additional PubMed receipts](pubmed.json) and section manifests give source links, dates and hashes. Public reports, copyrighted figures and temporary downloads stay outside this packet. The code checks arithmetic and specified source fields. Visual readings and clinical interpretations require human review.

The [initial question](plan.txt) follows the [lung radiation handoff](../2026-12-15-emc-lung-rt/README.md) on repository base d6a4c9a065. Seven AI slots covered coordination, the two Paris reports, other exposure studies, REGOSARC parent reports, tissue analyses and other regorafenib records. Added checks examined patient numbers, confidence intervals and sensitivity to missing observations. The inherited model and effort were used. Usage unavailable. Research and integration took about 15 minutes before repository checks. This is a targeted investigation with some inaccessible articles, an unassessed remainder of broad search hits and no independent human adjudication.
