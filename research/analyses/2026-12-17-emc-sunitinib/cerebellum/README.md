---
id: DOC-EMC-SUNITINIB-CEREBELLUM-20261217
title: Which brain tumor recurrences preceded radiation?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Test treatment histories, survival summaries and diagnostic claims against the original intracranial reports.
scope: Six case reports with reviews, one public notice, and linked primary and secondary evidence.
audience: [external reviewers, maintainers]
---

# Two histories lost a recurrence in the same table

[Selvaraj et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8426030/#table1) makes it hard to tell whether radiation was given to prevent a tumor from returning or to treat one that had already returned. This distinction matters when comparing apparent control after surgery.

| Patient history in Table 1 | Original public evidence | How to extract it |
|---|---|---|
| González-Lois, ref 12. One relapse at 16 months, surgery then radiation and no recurrence at 20 months. | The [original publisher summary](https://link.springer.com/article/10.1007/s00701-002-0949-y) and [PubMed abstract](https://pubmed.ncbi.nlm.nih.gov/12181708/) describe three specimens and two local recurrences **16 and 19 months after the first surgery**. Higher-grade areas appeared at the second relapse. | Retain both relapses in one patient. A clear scan after further treatment could coexist with both events. The sources examined do not show that the second operation yielded 20 uninterrupted months of control. |
| Akakın, ref 23. Two relapses, surgery and 18 Gy after the first, then surgery and 15 Gy nine months from previous treatment. | [Postoperative course and Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5820899/#F3) describe **three relapses**. At roughly two months there was another operation. Two months after that operation a second recurrence prompted 18 Gy radiosurgery. At about nine months **from the initial surgery**, a third recurrence led to the third operation and 15 Gy to the bed. | Count three operations including the original. Separate 18 Gy to recurrent disease from 15 Gy after surgery. No interval from the last treatment to a final scan is established. |

The difference across those two rows is **three relapse events listed versus five in the original accounts**. Both patients already count as having relapsed in the later table. The number of people with a relapse stays at two. These are linked histories, with neither a population recurrence rate nor a treatment comparison. The first case was checked at abstract depth in the original, the second against the complete report. Histology is historical in both.

## Why the operation and diagnosis filters matter

[Hong et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8561226/#T1) and Discussion report nine total removals in 14 histories and three recurrences after total removal. Counting the first operation gives nine. Four of those nine rows list recurrence, for Salcman, Sala, González-Lois and Dulou. Hong explicitly questions whether Dulou had this disease. Dropping that history gives **three among eight**. The other questioned diagnosis, Scott, had incomplete surgery. Treatment chronology also matters for Dulou, who has preoperative radiation in this table. A death at one month is included among the nine. These counts describe printed rows. They cannot estimate risk at any follow-up time.

[Park et al., Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3483328/) provides a useful counterexample. Five initial complete operations and six patients who eventually had complete removal can both be right. Sorimachi first underwent partial removal. The [original abstract](https://pubmed.ncbi.nlm.nih.gov/18976082/) describes enlargement of residual tumor, then complete removal. Fourteen months from symptom onset may be compatible with a 13-month postoperative interval. Separate each clock. For Park’s own patient, the negative scan follows surgery and symptom improvement is recorded at six months. Later negative-at-six-month labels require another scan date.

[Im et al., pp 304–306](https://pmc-oa-opendata.s3.amazonaws.com/PMC3055022.1/PMC3055022.1.pdf#page=4) count five survivors after partial resection and report mean follow-up 5.5 years. The same tables mark five Bourgouin patients alive with mean follow-up three years and one Gacek patient alive at eight years. Equal weighting of the two reports reproduces 5.5. Weighting the six patients gives about 3.83 years if the printed subgroup mean is used. The arithmetic alone cannot establish how the authors calculated it. Table 1 contains cranial cases including petrous bone lesions. Table 2 lists intracranial tumors. Neither category alone proves modern EMC identity.

## Which diagnosis and site can be supported?

- Selvaraj describes a first lateral ventricular case. The same paper’s ref 17 is Park, whose Introduction assigns origin to the left lateral ventricular choroid plexus. Park uses inconsistent thalamic sides. Selvaraj retains only right thalamus. This defeats an unqualified claim of the first such **published attribution**. Origin and modern molecular identity remain uncertain. Selvaraj tested EWSR1 rearrangement and explicitly lacked NR4A3 testing. [Velz et al.](https://pubmed.ncbi.nlm.nih.gov/29924341/) show that an intracranial mimic can have EWSR1 rearrangement with a different partner.
- [Park, Case Report and Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3483328/) reports negative cytokeratin and S100, focal strong EMA and positive vimentin. [Hong, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8561226/#T2) agrees on the last three and leaves cytokeratin blank. In [Wang, Table II, p 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC12750061.1/PMC12750061.1.pdf#page=8) cytokeratin instead reads focal strong positive, S100 positive, EMA positive and vimentin blank. Both PDF and XML show this. The disputed entries may be displaced, but the mechanism is unknown. Preserve the primary results and check adjacent rows individually. The Wang comparison is passage-level.
- The [cerebellar report, Discussion refs 2, 4 and 23](https://pmc.ncbi.nlm.nih.gov/articles/PMC5708947/) gives a joined synaptophysin and S100 label with 17% in an intracranial summary. [Oliveira et al.](https://pubmed.ncbi.nlm.nih.gov/10955458/) give separate figures of **72% for synaptophysin and 17% for S100**. Of 23 cases, 83% arose in the lower limb. Vimentin 89% and EMA 28% do agree. [Narayanan et al., Discussion ref 11](https://pmc.ncbi.nlm.nih.gov/articles/PMC11226283/) repeat the joined phrase and 17%. This is a linked repetition. The intended missing words are unknown.

## What the temozolomide trials actually support

[Zhang et al., Table 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC5708947.1/medi-96-e8684-g005.jpg) gives four different populations. Its text describes longer survival and time to progression. No treatment comparison in these abstracts establishes an extension. Tumor response in a heterogeneous sarcoma arm cannot establish efficacy in brain EMC.

| Source | Population and outcome |
|---|---|
| [García del Muro](https://pubmed.ncbi.nlm.nih.gov/16134177/) | 45 eligible among 49 in the soft tissue sarcoma arm plus 18 enrolled in a separate gastrointestinal stromal tumor arm. Seven partial responses among 45. The source prints 15.5%. Five responses were in gynecologic leiomyosarcoma. |
| [Woll](https://pubmed.ncbi.nlm.nih.gov/10448291/) | 31 treated. One response gives 3.23% of 31. The printed 3.33% and exact 95% interval 0.1–17.2% fit 1/30. An unassessable patient could explain it. Confirm before assigning a response denominator. Table 2 has a plus-minus sign between the limits. |
| [Talbot](https://pubmed.ncbi.nlm.nih.gov/14584078/) | 25 assessable among 26, two responses in leiomyosarcoma. **Progression-free survival 2.0 months, 95% interval 1.7–2.3**, appears under time to progression without numerical limits. These endpoints can treat death differently. The numerical effect is unknown. |
| [Trent](https://pubmed.ncbi.nlm.nih.gov/14669291/) | 39 evaluable among 41 in one arm, two responses. In the other arm 17 evaluable among 19, none responded. |

The [public erratum](https://pmc.ncbi.nlm.nih.gov/articles/PMC5815816/) changes author order and affiliation. The original PDF, PubMed and article XML still begin with Qin. Use Zhang first according to the notice. The clinical findings are unchanged by that notice.

## Scope and verification

[Checks](checks.csv), [coverage](coverage.csv), [case crosswalk](cases.csv) and [citation passages](passages.csv) document this extension. Crosswalk numbers are one-based patient rows in each indicated table. Blank means no matched row in that table. The 19 author histories are working links based on citations, age, site and treatment. They are neither 19 eligible cases nor 19 independent data sources. The unmatched [Rodgers citation](https://pmc.ncbi.nlm.nih.gov/articles/PMC8426030/#ref20) is a lead only. Its title says pineal and Selvaraj’s table says right thalamus. Target-specific radiation doses cannot be added without field information.

For each of seven public reports the review included article text, clinical findings, figures, tables and associated file listings. The Im PDF supplies the text and tables missing from archive XML. Hong’s availability statement mentions supplementary information generically. The PMC page and package list identify no separate supplement and the journal endpoint returned 503. Reopen on a named asset. No additional supplement identified in the other packages. Image review checked displayed features against captions without independent radiological or pathological diagnosis. Public sources only, AI reading, independent human review pending.

The [receipt](sources.json) records identifiers, source addresses, hashes for recovered files and failed routes. Crossref update filters returned zero for all seven despite the PubMed-linked erratum. Across these reports Europe PMC returned 59 citation links to 34 citing records. We located references for 44 links in accessible articles. A bibliography entry alone establishes no claim. Semantic Scholar returned ten candidate links for the notice where Europe PMC returned none. Several point to the parent. No confirmed repetition of the erratum follows. OpenAlex requests were rate-limited. Coverage of downstream reuse is incomplete.

Run `python -B check.py` here for arithmetic and internal checks. With a separate copy of the public cache run `python -B check.py /path/to/raw` for file hashes, JATS, abstracts, correction links and passage checks. The hand-read PDF tables and image-only cells require visual confirmation even when hashes match. Existing checks are cited by ID in the coverage file and should be retained with their original uncertainty.

Next, independently transcribe the two relapse timelines, the Hong recurrence rows and the Park stain columns before synthesis. Retrieve the full González-Lois course, the Chaskis illustration and the Kim dose paper to resolve the remaining clinical timing, laterality and two-year volume statistic. For [Kim et al.](https://pubmed.ncbi.nlm.nih.gov/25434952/) the abstract gives **39.91% mean volume change** where Akakın reports **33.05%**. An alternative summary in the full publication is possible.
