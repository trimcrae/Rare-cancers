---
id: DOC-EMC-PANELS-HYPORT-20261217
title: What two radiation studies can tell us about lung spread, surgical wounds and treatment toxicity
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check linked HYPORT reports and a distinct postoperative cohort
scope: Mixed sarcoma evidence, clinical outcomes and citation checks
audience: [external reviewers, maintainers]
---

# Where the numbers apply

**Neither study identifies the lung outcome of a patient with EMC.** The [first HYPORT report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9817485/) lists two EMC diagnoses among 120 people treated before surgery. The [update](https://pmc.ncbi.nlm.nih.gov/articles/PMC11695168/) follows the same trial after a final melanoma diagnosis left 119 sarcoma cases. The [HARD study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10943519/) lists one EMC among 53 people treated after surgery at a different center. Keep the studies separate. These are mixed sarcoma observations. They provide no basis for an EMC treatment recommendation.

The [checks](checks.csv) pair each finding with its location, countercheck and interpretation. [Coverage](coverage.csv) distinguishes examined but unresolved questions from missing material. Human verification is pending for all three reports. This extends the earlier [compare-17 through 27](../../2026-12-17-emc-treatment/compare/checks.csv) checks. Keep their underlying issues together across both passes.

## HYPORT follow-up

* **Lung spread.** Results gives 23 patients with distant spread, 14 involving the lung, and 64%. The stated counts give 60.9%. A denominator of 22 would give 63.6% and could explain 64%, for example if one site were missing. No such restriction is given there. Preserve both counts and verify site completeness. These are patterns of spread in a mixed cohort. They cannot measure shrinkage of lung tumors during therapy.
* **Safety.** Table 2 supports the summary of 8 of 88 patients with grade 2 or worse late effects around two years. Skin alone is uncertain. In the year 2–3 column only one grade 2 or worse skin entry appears, and the skin rows account for 87 of 88. Restoring a hypothetical missing grade 4 skin entry could explain the stated 2%. At year 3 and later, the five overall grades add to 80 against a heading of 78 and four separate organ totals of 77 each. Confirm the published table before using that interval.
* **Time.** Table 1 reports 43 months median follow-up for living patients. The Discussion's minimum above 36 months for everyone could describe possible calendar follow-up. At least two people in this analysis died within 120 days, even allowing for the one exclusion. The 4-year local recurrence-free estimate of 93% cannot be reproduced exactly without the risk sets. Its agreement with the earlier 30-month percentage is possible despite one additional relapse.
* **Function.** Tables 3 and 4 support improved average clinician-rated function and quality of life. Patient-rated physical function shows no significant time trend. Responses changed markedly across visits. The two-year mean check in hyport-29 assumes the same 88 observations as the toxicity table and raw subgroup means. Different windows or adjusted estimates could invalidate that assumption.
* **Registration.** The [trial record](https://clinicaltrials.gov/study/NCT03819985) names EQ5D and Mann–Whitney testing, whereas the follow-up reports FACT-G and analysis of variance alongside mixed models. It also sets a much shorter late-toxicity window. No registry results were posted in the snapshot. Compare dated protocol versions before drawing conclusions about changes.

## HYPORT original

Figure 1 and the Results imply at least 19 of 37 major wound events by the median of day 37, before the first early death on day 39. For the reported observation pattern, the lowest ordinary Kaplan–Meier risk is 37/120. Moving all three censors just after the nineteenth event gives an upper bound of 1 − (101/120)(80/98). The other two deaths in fact occurred later, on days 49 and 76. The range rounds to 31% throughout. Time already observed remains in the analysis.

The replay constructs one hypothetical schedule with the reported median and quartiles. It places 19, 4, 9 and 5 events in successive periods separated by the deaths. For each Table 3 partition it assigns events to groups within each period and censors one member of the assigned group after each of the first three periods. It checks survival by multiplying the proportions remaining event-free across periods. Thirteen previously unresolved comparisons can indeed share these aggregate timings at the stated rounding precision. Age still fails even with generous bounds. Site can fit only after abandoning the reported subgroup event counts. This exercise tests mathematical possibility, leaves the actual data unknown and makes no claim about the log-rank tests.

The Statistical analysis gives a historical 171/531 control and a beta distribution with shapes 171 and 360. Its mean works, but the stated variance does not. The cited [randomized trial](https://pubmed.ncbi.nlm.nih.gov/12103287/) and [retrospective comparison](https://pubmed.ncbi.nlm.nih.gov/17036354/) together fall short of both totals even with the generous assumptions in hyport-06. An expanded historical dataset could explain the gap. The clinical benchmark of 35% differs from the calibration value 32.2%. No evidence here establishes what the simulator actually used or that any stopping decision would have changed.

The [appendix](https://pmc.ncbi.nlm.nih.gov/articles/instance/9817485/bin/NIHMS1849648-supplement-1.docx) including the referenced page 25 remains unavailable in this pass. The direct request returned HTML, the public object listing lacked this document and Europe PMC reported restricted access. Keep the first paper partial. A lawful copy of the appendix and trial statistical plan would enable the next check.

## HARD

Table 2 and the Results give 31, 15 and 7 patients at 63, 64.4 and 70 Gy respectively. Table 2 correctly reports 58.5%, 28.3% and 13.2%. The prose gives 45%, 19% and 36%. The table counts independently reproduce estimated average technical savings of $3,056. These projections concern billed fees. Table 3 in the [PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC10943519.1/PMC10943519.1.pdf) and XML gives a bone maximum difference of 2.29 Gy with descending limits of 4.74 and 4.10. Switching them would still exclude the estimate. No corrected interval can be inferred.

[Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10943519.1/gr1.jpg) panels A–C support the stated two-year outcomes visually. In A the solid survival line drops three times before month 12. At 53 initially at risk and 51 still at risk then, ordinary fixed entry would allow at most two departures. Check risk-table alignment and time origin. [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10943519.1/gr2.jpg) panels A–D illustrate the two plans. The green curves in E at about 5000 cGy merit a legend check against their caption. The solid line is higher despite the described larger conventional overlap. The plot illustrates one case. Preserve the separate paired-plan findings.

[Supplemental Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10943519.1/mmc1.docx), called Table E1, supports the reported associations of performance status and clinical stage with distant control. The Discussion also mentions adjustment for size, margins and grade. The supplement shows only univariate estimates for those three. Check whether they were tested during selection or retained in the final model. For the genomic radiosensitivity result use [reference 5](https://pubmed.ncbi.nlm.nih.gov/34246048/) in place of the cited [reference 22](https://pubmed.ncbi.nlm.nih.gov/9440743/).

## Tracing later use

The [passage ledger](passages.csv) records 56 reference links identified by PMID or DOI in retrieved XML, with manuscript identifiers and exact XML anchors. Some are index links only. Key comparisons include the following.

| Citing report | What changed |
|---|---|
| [PMID 38478330](https://pmc.ncbi.nlm.nih.gov/articles/PMC10997691/) ref 36 | 37% major wound complications appears where the original reports 37 people of 120, or 31%. |
| [PMID 38962275](https://pmc.ncbi.nlm.nih.gov/articles/PMC11219937/) ref 33 | 38% for any wound complication agrees with 45/120. Keep the [linked preprint](https://doi.org/10.21203/rs.3.rs-3850002/v1) as a version. |
| [PMID 39314903](https://pmc.ncbi.nlm.nih.gov/articles/PMC11417144/) ref 38 | 16 months as median follow-up matches median time to relapse among six. Median observation among living patients was 24 months. |
| [PMID 42535724](https://pmc.ncbi.nlm.nih.gov/articles/PMC13426042/) refs 50–51 | Preserves the wound rate. The 2% skin statement becomes grade 4 specifically, exceeding the support in the update. |
| [PMID 42243703](https://pmc.ncbi.nlm.nih.gov/articles/PMC13455471/) refs 27–28 | A claim of strict exclusion of recurrent disease conflicts with 12 recurrent presentations in original Tables 1 and 3. |

[References](references.csv) retains all numbered bibliography entries by XML identifier. [Discovery](discovery.csv) retains overlapping forward index records from Europe PMC, OpenCitations, Semantic Scholar and available OpenAlex responses. Queries and hashes are in [sources](sources.json), including unsuccessful routes. A reference alone establishes neither endorsement nor propagation. Crossref update filters for all three articles found no indexed correction. The two PubMed comments on the first paper are distinct from correction notices.

## Replay and verification

Run `python -B check.py` from this directory, or `python -B check.py /path/to/raw` with the matching source files and Pillow for image anchors. The first mode tests calculations and ledgers. Source mode verifies hashes, source text, table cells, supplement contrasts, selected image coordinates and citation links. Image coordinates use the original JPEGs with a top-left origin. No patient records were reconstructed.

The AI review covers the entire available HYPORT update and HARD article, including the sole identified HARD supplement. The HYPORT update manuscript lists no figure or supplement. The publisher supplement route was restricted. Reopen if a further attachment emerges. Human reviewers should compare the original page proofs for the lung denominator and toxicity totals, then verify the HARD risk labels, curve legend and model before using these findings in synthesis. No public correction or EMC-specific outcome was established.
