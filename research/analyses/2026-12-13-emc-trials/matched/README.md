---
id: DOC-EMC-TRIAL-MATCHED-READING
title: What can someone learn about EMC from the abstract alone?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check which of ten known trial groups reveal specific EMC outcomes at each source level.
scope: Development set for a paired reading of published trial reports, supplementary material and registry results.
audience: [maintainers, external reviewers]
---

# What can someone learn about EMC from the abstract alone?

**Two of ten selected trial reports let a reader identify a specific response category from the title and abstract alone. Deeper reading raised that to seven clearly informative groups, plus one disputed report.** A category can be complete response, partial response, stable disease or progression as the best recorded result. A single assigned category qualifies a trial group. These are counts of informative groups. They do not tell us how often a treatment helps.

The [decision rule](protocol.md) was written for this recheck after the earlier audit had identified the reports. This is a test of the method on known examples. The additional groups were selected because deeper reading had been informative. The gain cannot be generalized to other trials or used to estimate the sensitivity of a literature search.

## The same ten groups at every step

| Information available, added cumulatively | Specific category | Limited information only | Unresolved |
|---|---:|---:|---:|
| Index titles and abstracts | 2 | 1 | 7 |
| Plus accessible article text and ordinary tables | 5* | 2 | 3 |
| Plus appendices, figures and supplements | 8* | 2 | 0 |
| Plus registry postings | 8* | 2 | 0 |

\* Includes one disputed report. The [R1507 paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7009782/) explicitly says some people with EMC had stable disease. Its 32% cannot be reproduced by rounding a count over any denominator up to 12. A literal reading credits only the existence of a reported category. **Exclude that claim and the final breakdown becomes seven specific and three limited.** The [US posting](https://clinicaltrials.gov/study/NCT00642941?tab=results) gives zero confirmed responses among 11 using WHO criteria. It does not resolve how many had stable disease. The [prior analysis](../../2026-12-13-emc-audit/r1507/README.md) examines possible explanations.

- Four index titles or abstracts name EMC. [Hindi 2025](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) gives categories. [Morioka 2016](https://pubmed.ncbi.nlm.nih.gov/27418251/) identifies the only partial responder as having a different disease and says everyone else was stable. This logically assigns stability to EMC, even though the count of two requires the tables.
- The [cabozantinib abstract](https://pubmed.ncbi.nlm.nih.gov/34716194/) names EMC among diagnoses showing activity. It never says the activity was an objective response. The [body](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776602/) identifies one partial response. [IMMUNOSARC I](https://pmc.ncbi.nlm.nih.gov/articles/PMC7674086/) also explicitly reports one in the body.
- [Sorafenib Appendix A3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716936/) and [spartalizumab Figure 2B](https://pmc.ncbi.nlm.nih.gov/articles/PMC7073791/#F2) identify stability. The appendix selects durable cases. Neither source supplies a reliable subtype response rate.
- The [TNT graph and results](https://pmc.ncbi.nlm.nih.gov/articles/PMC10206273/#f1) rule out objective response for the single EMC case. [Anlotinib maintenance Tables 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10520347/) narrow its case to partial response or stability. Neither forces a single category. Entering a maintenance trial after prior disease control also differs from entering a trial after documented progression.

## Earlier reports can change the comparison

The [2017 pazopanib conference abstract](https://doi.org/10.1200/JCO.2017.35.15_suppl.11062) recorded one partial response in 20 assessed and described the trial as formally negative. It lists 17 stable with a printed 75%, although 17/20 is 85%. The [2019 abstract](https://pubmed.ncbi.nlm.nih.gov/31331701/) reported four objective responses in 22 without specifying their type. [Supplementary Figure 1A](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf) calls all four partial. The earlier abstract adds a category to the starting count but reflects an earlier cutoff. It cannot establish what changed for individual participants.

Crediting linked abstracts raises the starting count to three groups. With R1507 set aside as a specific category, deeper reading then adds **four**. Even granting the cabozantinib abstract a partial response as a deliberately generous test leaves **three** additions, IMMUNOSARC I, sorafenib and spartalizumab. The [2019 IMMUNOSARC I abstract](https://doi.org/10.1093/annonc/mdz283.002) uses “ECM” for four EMC enrollments but reports response across diagnoses. The two IMMUNOSARC enrollment groups share a registration. There are nine trial registrations for these ten cohort groups. Different groups need not mean different people.

## Verification and gaps

[Clinical crosswalk](cohorts.csv) · [Assessment rules and scan timing](assessment.csv) · [Linked reports](versions.csv) · [Scenario counts](comparison.csv) · [Sources and hashes](sources.json) · [Unsuccessful routes](unavailable.json)

The [earlier screen](../../2026-12-13-emc-audit/screen/additional.csv) defines the seven additions. The [historical records](../../2026-12-13-emc-audit/treatment/records.csv) identify the three original groups. Schedules are trial-level plans, with unverified timings left blank. E means a specific reported category, C a constraint only, U unresolved. The registry column preserves all earlier evidence. The version log links repeat observations to cohorts without counting them again.

The matched inputs were nine PubMed reports and one 2025 conference abstract. A targeted check on 13 December 2026 examined registration numbers, disease aliases, medicines, abstracts and companion records through Europe PMC, Crossref and linked sources. Of eight US registrations, four had posted results. Only R1507 named EMC there. The Japanese registry was inaccessible. The pazopanib body and [correction text](https://doi.org/10.1016/S1470-2045(19)30589-3) remain unverified. We used a previously retrieved supplementary PDF. No full journal report of the 2025 dedicated IMMUNOSARC II EMC cohort was identified. An outcome first observed at a given step might also appear in an unavailable earlier source. Author confirmation and independent masked extraction remain outstanding.

Run `python3 replay.py` offline. Use `--write` to regenerate the scenario table and `--cache DIRECTORY` for source files named by manifest ID, including search snapshots. The optional check verifies bytes, literal disease names in titles or abstracts, article linkage and US registry fields. Category assignment, figure reading and study matching still require human review. This set supports a feasibility result only. A stronger test would use independently selected trial groups with eligibility fixed before examining outcomes.
