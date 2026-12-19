---
id: DOC-EMC-MEETING-RECOVERY-20261219
title: What did the encephalitis autopsy and the surgical meeting report show?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Separate pathology at death from tumor response and test the surgical size threshold.
scope: Packet 53. Six existing Tier 1 reports through the 15 December 2026 cutoff.
audience: [maintainers, external reviewers]
---

# What did the encephalitis autopsy and the surgical meeting report show?

**The negative autopsy finding cannot establish a complete response to treatment.** The [archived Singh meeting report](https://web.archive.org/web/20180602072407/https://academic.oup.com/ajcp/article/146/suppl_1/75/2246954) adds Results and Conclusions missing from the indexed extract. Brain microscopy showed neuronal loss and macrophages in Ammon’s horn. The authors found no residual malignancy in the organs examined. The scope of organ sampling is unknown. In the [likely overlapping clinical case](https://pmc.ncbi.nlm.nih.gov/articles/PMC5759826/), imaging showed 18% shrinkage classified as stable disease. The later autopsy description concerns visible metastatic disease. These observations differ in timing and method.

[Comparisons](evidence.csv) · [What was checked](coverage.csv) · [Independent challenges](challenge.csv) · [Decisions and reopening conditions](decisions.csv) · [Impact decisions](impact.csv) · [Tracker](../../emc-review-progress/README.md)

## One possible fatal toxicity across several reports

The shared coauthor, clinical setting, age, anti-Hu antibodies, inflammatory findings, fatal course and now the paired brain and tumor observations strongly favor overlap. Count one probable history provisionally. Preserve the conference contribution and the clinical report as separate publications.

| Question | What the public sources establish | Limit |
|---|---|---|
| Was the drug responsible? | The [FDA clinical review, pp 95–97](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2018/761097Orig1s000MultidisciplineR.pdf#page=95) discusses investigator attribution, pre-existing antibodies and a possible treatment trigger. | The conference contribution lacks a subject link. Underlying paraneoplastic disease remains possible. The terminal pulmonary findings complicate causal attribution. |
| How quickly did the patient die? | The abstract describes deterioration and death within days. The clinical account reports death 11 weeks after initial presentation, with interim improvement on imaging. | A short terminal decline and a longer total illness can coexist. Do not assign a common starting point. |
| Which antibodies were present? | The conference authors report anti-Hu, glutamic acid decarboxylase and voltage-gated potassium channel antibodies. Initial cerebrospinal fluid tests in the later case were negative for the latter two targets as assayed. | The conference report omits specimen, timing and GAD isoform. The results cannot be treated as a matched panel. |

The [trial](https://pubmed.ncbi.nlm.nih.gov/31796520/) cites the clinical case. [Appendix p 13, Figure 4](https://ndownloader.figshare.com/files/39928454#page=13) also shows stable disease for a myxoid chondrosarcoma patient near month two. Trial participation alone supplies no unique participant key. This review does not add an independent fatal event or a response. See the [earlier safety comparisons](../2026-12-18-emc-attribution/safety/README.md) and [regulatory comparisons](../2026-12-18-emc-focus/evidence.csv).

## How much depends on choosing 11 cm?

The [EORS meeting text](https://boneandjoint.org.uk/article/10.1302/1358-992X.2020.11.005/xml) explicitly includes tumors measuring exactly 11 cm in the larger group. Both publisher versions and the [archived page](https://web.archive.org/web/20260505222642/https://boneandjoint.org.uk/Article/10.1302/1358-992X.2020.11.005) lack the referenced Figure 1. The two dates in the catalogue and proceedings do not establish two cohorts.

We applied two common rules to the [later Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10387953/) using death recorded at any follow-up as the classification outcome. The rows likely come from the same 13 patients. Their exact linkage to the conference analysis is unknown.

| Rule for choosing a threshold | Selected group | Deaths in group | Reconstructed two-sided survival P |
|---|---|---:|---:|
| Closest to perfect sensitivity and specificity | At least 11 cm | 5/6 | 0.0142 |
| Largest sum of sensitivity and specificity | At least 12 cm | 4/4 | 0.0803 |

Removing one patient at a time and repeating the first rule selected 11 cm in 12 of 13 subsets. Omitting the patient in row 5 shifted the threshold to 12 cm. Neither rule is specified in the abstract. The comparisons demonstrate sensitivity to analysis choices. They cannot establish the actual selection rule, an optimal clinical cutoff or a new error. Preserve the [prior survival and boundary comparisons](../2026-12-16-emc-systematic/surgicalseries/README.md). The journal report cannot supply independent validation of the earlier cutoff.

## Other reports

- In the [sunitinib update](https://doi.org/10.1200/JCO.2016.34.15_suppl.11059), four responses restored after interruption may be among the same six partial responders. If all four had a partial response, at least two must belong to the four responders at 37.5 mg. If restoration included stable disease, the bound changes. The restart doses remain unknown.
- [Qiu](https://doi.org/10.1017/S1460396914000284) describes ten courses over a ten-year disease history without a lung-specific response in the abstract. Keep the [review’s pulmonary description](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/#Par26) secondary and separate from Honda’s pelvic case.
- The two pediatric publications [e24](https://doi.org/10.1016/j.tripleo.2010.07.059) and [e50](https://doi.org/10.1016/j.tripleo.2010.09.050) have different identifiers. A publisher assertion and a Crossref match refer to e50. The relationship to the [later child](https://pubmed.ncbi.nlm.nih.gov/28638563/) remains uncertain. Neither missing publication supplies an independently verified death.

## Verification and next step

[New sources](sources.json) and [reused versions](versions.csv) distinguish 25 successful public responses from the single newly retrieved original. The EORS original was already saved. Both texts now have verified receipts. All feasible work on those two is complete, with material uncertainty retained. The four other reports meet the access stopping rule. No full audit or new Major finding was credited. These AI judgments lack human or experimental verification.

The independent sunitinib reader first proposed credit for an available full text. All 379 indexed positions are present, but the index cannot establish published boundaries or absence of other displays. After checking the receipt rule, both readings supported access exhaustion. We rejected guessed identifiers and matched the pediatric publisher URLs to their original article identifiers before requesting archive records. We also corrected the local receipt location for the Oxford archive and checked both copies by digest. The [run log](run.csv) separates these changes from throughput. Costs are unavailable.

Run `python -B research/analyses/2026-12-19-emc-meeting-recovery/replay.py` and optionally append the local scratch directory to verify cached bytes. The independent checks covered seven routed comparisons and five report decisions, plus four additional comparisons and the surgical report decision. No new screening or inventory expansion occurred.

**Next** continue with existing Tier 1 sources, prioritizing verified publisher HTML archives for the radiotherapy case at rank 389, the treatment series at rank 161 and the outcome cohort at rank 143. Check available results against original figures and denominators. Skip waiting records without new evidence.
