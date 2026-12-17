---
id: DOC-EMC-GUIDANCE-IMMUNOREVIEW-20261217
title: Which immunotherapy results actually describe EMC?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Recover individual treatment outcomes and test how subsequent articles handled diagnosis, population and outcome versions.
scope: Three sarcoma reviews, a pediatric pilot discovered in a supplement, their public sources and linked reports.
audience: [external reviewers, maintainers]
---

# Two progression reports hidden by broad treatment labels

[The review by Pilavaki et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9853527/) lists drugs for extraskeletal myxoid chondrosarcoma (EMC) in Table 1. A listing can mean exposure to one agent in a combination. Two sources offer more specific evidence of what happened. Neither establishes a treatment effect.

- [Starzer et al., supplementary Table S1, Center 1, PDF p. 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC7993298.1/jitc-2020-001458supp001.pdf#page=9) gives an explicit “Extra skeletal myxoid chondrosarcoma” entry with lung and soft tissue metastases. The patient had received an anthracycline. Pembrolizumab was followed by progression under the study's immune response criteria. Progression-free survival was **3 months**. This is visible in the individual row even though the mixed series also has a three-month median. The 25.8 months in the preceding column are prior relapse-free survival. See [Methods and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7993298/). The progressing site is unknown. A separate entry labeled only myxoid chondrosarcoma remains uncertain.
- [Pilavaki supplement, Table S1, row 38](https://pmc-oa-opendata.s3.amazonaws.com/PMC9853527.1/DataSheet_1.pdf#page=10) leads to [Marjańska et al., p. 7097, Table I](https://ar.iiarjournals.org/content/anticanres/40/12/7095.full.pdf#page=3). The abstract calls this only soft tissue sarcoma. The last row uses the unusual spelling “Localized extrasceletal chondrosarcoma myxoidale”. It gives three prior lines, two cycles of nivolumab, progression and death. No individual survival time, lung result or supporting fusion test was recovered. [The later national series](https://pmc.ncbi.nlm.nih.gov/articles/PMC10931151/) names the pilot in Methods 2.1 and extends the same accrual period. Tables 4 and 7 support probable overlap. The later name drops the myxoid qualifier. Count a single likely historical case provisionally.

The first diagnosis also lacks individual molecular confirmation here. Keep both separate from a response after pembrolizumab **with lenvatinib** in [Liu et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7944271/). That diagnosis lacks the myxoid qualifier. Another tempting link in [Paoluzzi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5200964/) has “dedifferentiated myxoid” in prose while the MC figure key suggests mesenchymal disease. Neither warrants adding a confirmed case.

## The pediatric survival curves offer a useful check

Compare [p. 7096, Statistics and Results](https://ar.iiarjournals.org/content/anticanres/40/12/7095.full.pdf#page=2) with [p. 7098, Figure 1A–D](https://ar.iiarjournals.org/content/anticanres/40/12/7095.full.pdf#page=4) and Table I. All estimates below concern **ten patients across several cancers**.

- Six visible falls imply risk sets of 10, 9, 8, 7, 5 and 4 under single deaths without ties. Multiplying the surviving fractions gives 0.36 with standard error 0.161. The four survivors' displayed times and the visible curves support a censor at 6.76 months between the fourth and fifth deaths. The final observation at 22.7 months leaves nobody visibly followed through 24 months. The abstract names diagnosis as origin, and the event definition specifies death from progression.
- The three subgroup curves reproduce the reported log-rank tests. The area under the full curve to 22.7 months is about 11.06 months with approximate standard error 2.98 using grid-read event times. This explains the apparent mismatch between 11.1 months printed near four complete remissions and the mean of their listed times, 17.53 months. It does not resolve the reported median follow-up.
- The hazard ratio for poor functional status, 12.6 with p = .026, matches a **one-variable** Cox analysis. The paper mentions two factors in multivariate analysis. Using both plotted binary groups gives 7.31 with p = .130. Taking prior lines as a numeric count instead permits estimates from 10.57 to 34.66 across four possible placements of the only three-line exposure, with p values around .033–.045. Exact coding, selection, ties and raw event times remain unknown. A final model retaining one factor is possible. This is a sensitivity analysis, with no basis for declaring the published model wrong.
- In contrast the Safety paragraph lists diarrhea once, whereas **two** separate Table I rows report it. The four patients with any toxicity still reconcile. Neither diarrhea entry concerns the possible EMC case.

## Distinguish earlier results from a final primary endpoint

[Watson et al., Table 1 and the IMMUNOSARC bone paragraph](https://pmc.ncbi.nlm.nih.gov/articles/PMC12416487/) cite [the complete bone study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11694334/) but align closely with the [2020 conference abstract 11522](https://doi.org/10.1200/JCO.2020.38.15_suppl.11522). The earlier time point is a plausible explanation. The final study postdates the stated August 2024 search.

| Bone cohort result | Earlier version used in review | Final report |
|---|---|---|
| Six months without progression | 32% local | 42% central primary endpoint, 32% local |
| Median time without progression | 3.7 months | 3.8 central, 3.7 local |
| Median overall survival | 14.2 months | 11.9 months |
| Tumor response | One complete and one partial among 40 | Two partial among 38 centrally assessed |

The rounded response rate is 5% either way. The dedifferentiated chondrosarcoma complete response in the early report becomes a partial response in the final central account. These are bone cases. The earlier [soft tissue trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) has the EMC response already counted in [kinase-64](../../2026-12-17-emc-outcomes/kinase/checks.csv). The bone cohort also makes clear why the conventional chondrosarcoma absence there must remain specific to the soft tissue analysis.

[The separate case review by Cohen-Nowak et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10515522/) describes lung improvement on pembrolizumab with local growth requiring further surgery. The index case is a scapular chondrosarcoma. Table 1 uses the key for clear cell chondrosarcoma in two rows where [the atezolizumab protocol](https://clinicaltrials.gov/study/NCT04458922) and [IMMUNOSARC](https://clinicaltrials.gov/study/NCT03277924) name clear cell sarcoma. The doxorubicin combination row correctly includes clear cell chondrosarcoma and one separate EMC. [Pollack et al., Figure A](https://pmc.ncbi.nlm.nih.gov/articles/PMC7489365/) group other subtypes under one color. The individual EMC response cannot be read off that plot. [Supplement 2, eTable 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC7489365.1/jamaoncol-e203689-s002.pdf#page=14) resolves the marker denominator despite an inconsistent header. Nineteen of 29 evaluable tumors scored zero. Testing covered 29 of the 37 participants.

## Verification and limits

[Checks](checks.csv) include agreements and unresolved comparisons. [Coverage](coverage.csv) maps each article, with body paragraphs numbered from one in XML document order including paragraph nodes in captions. The wider Pilavaki review remains partial. Contextual references were checked for population and attribution without re-auditing every unrelated disease. [Passages](passages.csv) follow PubMed cited-in links, with blank locators when passage matching failed. Database coverage is incomplete. No relevant update returned from the dated Crossref updates filters for the four focal reports. This cannot rule out corrections elsewhere.

Run `python -B check.py` here for offline arithmetic and ledger checks. With a directory of public responses named by [source key](sources.json), pass its path as argument to verify successful hashes, selected XML and registry claims and citation edges. PDF source readings and plotted step ordering still require independent human verification. No personal correspondence was used. Findings are provisional AI readings. No rates of literature errors or treatment effects were estimated.

Next, independently read Figure 1 and the pediatric table blind to the proposed model, then complete the Starzer report and remaining Pilavaki supplement, especially the Kelly case histology. Confirm whether exact supplementary pathology or case-level follow-up permits a firmer diagnosis or separation of overlapping reports.
