---
id: DOC-EMC-SURVIVAL-YOUNG-20261216
title: What does the survival figure for five young adults with EMC measure?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Verify age, survival and treatment denominators in a metastatic sarcoma series and trace use of those results.
scope: Royal Marsden young adult cohort, appendix, supplements, figures and selected citing reports.
audience: [external reviewers, maintainers]
---

# What does 59.2 months mean for the five EMC cases?

[Younger et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7757586/) studied 455 young adults with metastatic soft tissue sarcomas treated at the Royal Marsden. [Appendix A1, printed p. 638](https://pmc-oa-opendata.s3.amazonaws.com/PMC7757586.1/PMC7757586.1.pdf#page=11) gives a median of **59.2 months from metastatic diagnosis for five people with extraskeletal myxoid chondrosarcoma (EMC)**. Keep that description with the authors' reported quartiles of 33.9 and 73.4 months. The five death or censoring indicators and the exact procedure behind that summary remain unknown. Avoid presenting the figure as a life expectancy, treatment effect or estimate specific to lung metastases.

The [earlier reading](../../2026-12-14-emc-japan/back/README.md) recovered the EMC row. This extension checks whether its interpretation depends on the statistical method. [Comparisons](checks.csv) include controls and separate issues in other histologies.

## Which cases and times enter the estimate?

* Methods and Results pp. 629–630 include ages 18–39. The text alternates between initial diagnosis, metastatic diagnosis and treatment for eligibility. The metastatic diagnosis periods span 1990–2012. Expert pathologists reviewed cases and molecular testing was selective. No EMC-specific fusion result is shown. The 147 synchronous cases were within three months of initial diagnosis. There were 308 metachronous cases. The analysis defines survival from metastatic diagnosis to death, censoring at last follow-up. No specific cause of death is required.
* An October 1, 2017 cutoff would allow less than five years for a person diagnosed with metastases in the last quarter of 2012. The last actual entry date is unavailable. This possibility does not preclude estimating five-year survival. No risk table or survival curve allows the reported 16% five-year rate across all diagnoses to be recalculated. The 268 pulmonary cases in Table 1 allow anywhere from zero to five of the EMC patients to be in that group.
* [Drilon and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) include Royal Marsden cases seen between 1975 and 2006. Possible overlap is unresolved. [Jones and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC5574947/) share a center and calendar years. Their Table 1 candidate rows 6 and 7 give ages at diagnosis of 42 and 72 years. Under the printed ages neither can be one of these five regardless of the [abbreviation ambiguity](../../2026-12-16-emc-recurrence/exposure/README.md).

## Can censoring reconcile the survival summaries?

The [Fig 1b caption, p. 631](https://pmc-oa-opendata.s3.amazonaws.com/PMC7757586.1/PMC7757586.1.pdf#page=4) repeats age in years from panel a. Both the axis and [graph](https://pmc-oa-opendata.s3.amazonaws.com/PMC7757586.1/jayao.2020.0010_figure1.jpg) describe survival in months. The EMC box and whiskers agree with the appendix within graphical resolution. For the unrelated phyllodes row, 117.8 exceeds both observations. Their midpoint is 11.8, consistent with the graph and row order. That is a candidate descriptive correction only.

The main text and appendix give **different medians in all eight directly comparable groups** in the [paired extraction](groups.csv). A single liposarcoma row in Table 2 is compared only by its two subgroups in Results. A boxplot could summarize observed follow-up, with the main text estimating survival after accounting for censoring. Seven main estimates are higher, as that explanation would permit. The exception is malignant peripheral nerve sheath tumor (MPNST). Among 33 people, Appendix A1 gives 13.7 and the main text and Table 2 give 12.9 months. With ordinary Kaplan–Meier estimation, identical observed durations, unit weights and no delayed entry, treating every observation as death gives the lowest possible survival curve. Before the 17th observed time it remains above one half. Censoring cannot move this median earlier. A different summary, subgroup, entry model or transcription error could matter.

In Fig 1b the MPNST center is near pixel 232, closer to 12.9 than 13.7. The difference between predictions is only 1.47 pixels. Do not adjudicate the number from the graph alone. The replay takes dark-line centers over five and seven rows in the original 784 by 1096 JPEG, with 0 and 300 months near horizontal pixels 209 and 761. Three-row windows can merge whiskers into the box edge, so the script uses wider windows. It checks the EMC and phyllodes marks within 1.6 pixels. Whiskers need not be extremes in every group.

**Sensitivity check for EMC.** Suppose the reported five summary values are ordered observation times, as when the sample quartiles are the second and fourth observations. This assumption is illustrative. With five distinct times, the first time Kaplan–Meier survival falls to one half or below can be the third, fourth or fifth time or can remain unreached. The 32 possible death and censoring patterns give those four outcomes in 8, 12, 6 and 6 patterns. All four remain possible if the first two observations are deaths. These counts describe possibilities, with no probabilities or patient assignments. Other quantile rules may yield different observations. Request the subgroup risk sets and table-generation method before claiming that the reported value accounts for censoring.

## Treatment checks across sarcoma types

[Tables 2–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC7757586/) and [supplement S1–S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC7757586.1/Supp_Tables1-3.pdf) leave EMC treatment unknown.

* The listed first regimens sum to 366 of 395 people receiving systemic treatment. Combining doxorubicin, its combination with ifosfamide, Caelyx, VIDE, IVAD and both other named anthracycline categories reproduces 211. Counting the explicitly combined regimens including the other polychemotherapy and other named drug-based regimens yields 187. The 58% and 51% values fit 366. The same 211 is 46% of all 455.
* [Fig 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC7757586.1/jayao.2020.0010_figure2.jpg) and Results p. 630 pose a separate problem. Six complete and 89 partial responses at 27% require 346–358 observations under nearest-integer rounding. One hundred stable cases at 31% require 318–327. The graph shows about 325 classified, implying about 29% responses. RECIST 1.1 was used where available. Confirm assessment counts before replacing the rate. The script checks three columns per bar and perturbs vertical axis endpoints by one pixel.
* Table 4 concerns starting the last regimen. Its six categories sum to 323. Last chemotherapy cycle timing is available for 299. These are different measurements. Table 5 gives worse overall survival without metastasectomy. Selection is acknowledged. Surgery occurs after the start of follow-up for at least some surgical exposures, and whether exposure was updated over time is unclear. Do not infer that surgery caused the observed difference.

## Downstream checks and limitations

[PubMed citing records](citations.csv) yielded 15 texts. The forward search is incomplete. OpenAlex indicated 23 citations but list retrieval was rate limited. Europe PMC requests timed out. None of the 15 checked contexts establishes repetition of the EMC median discrepancy concern. The distinct report of [15.0 months for 68 leiomyosarcoma patients](https://pmc.ncbi.nlm.nih.gov/articles/PMC10123678/) changes the applicable population. The full group in Results has 20.1 months, with 15.0 months for 48 nonuterine cases. The latter number also appears in S3 for a small treatment subset. The extraction path is unknown.

Two later reports on [proteomics](https://pmc.ncbi.nlm.nih.gov/articles/PMC11102500/) and [imaging](https://pmc.ncbi.nlm.nih.gov/articles/PMC12589223/) infer drug resistance from poor survival. The original report describes poor outcomes despite expected sensitivity. There is no matched comparison of response by age. These are related uses outside direct EMC evidence. The [palbociclib study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10598203/) compares later treatment benefit with stabilization. Fig 2 implies roughly 43% at third line and 38% at fourth line for stable or responding assessments. Later grouping and duration criteria remain unresolved.

[Source receipts](sources.json) include one current PMC version, original XML, PDF, images, supplement and citing reports. Crossref updates and PubMed comments showed no linked correction to the source at retrieval. Direct journal access failed. No complete notice search for derivative reports is claimed. Run `python -B check.py` for stored comparisons or `python -B check.py ../raw` for hash, document and figure checks with Poppler, NumPy and Pillow. AI work only. Independently check the two survival summaries against the original analysis outputs and verify eligibility, missing status and competing endpoints before synthesis.
