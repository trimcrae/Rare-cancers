---
id: DOC-EMC-NAGOYA-VERSIONS
title: What changed between the Nagoya pazopanib preprint and the journal article
kind: memo
date: 2026-12-14
last_verified: 2026-12-14
status: live
audience: [external reviewers, maintainers]
scope: The Nagoya exCS course and timing of lung complications across versions.
purpose: Trace timing and denominator changes and check Japanese sources for a more specific diagnosis.
---

# A lung cavity changed from six to eight months in the table

**The six-month account has a source in the earlier table. The true date remains uncertain.** Japan's [CiNii index](https://cir.nii.ac.jp/crid/1871991017932580480) led to [Aiba et al., December 2020 preprint](https://doi.org/10.21203/rs.3.rs-115852/v1). Its Additional Table lists cavity formation at six months for the course later labeled 8 in the [2021 journal supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC8284672.1/pone.0254866.s001.docx). The published table gives eight months. Its footnote 3 and the [public author response](https://journals.plos.org/plosone/article/peerReview?id=10.1371/journal.pone.0254866) describe growth, new lesions and a cavity together at six months. The reason for the change is unknown.

The clinical match rests on the same hospital and study, row order, exCS label, 23 lung lesions split 18 near the surface and five deeper, best response of stable disease, and matching treatment duration and event history. Both keys expand exCS to extraskeletal chondrosarcoma. Neither establishes the myxoid subtype or an NR4A3 alteration. **Count this once as an unresolved diagnosis and keep it outside confirmed EMC.** The [earlier assessment](../../2026-12-14-emc-interferon/phrase/README.md) describes the lung course. These versions add no quantitative tumor response or pretreatment growth rate.

## Which dates changed?

Among five people with pneumothorax (a collapsed lung), every one of the [15 recorded event times](events.csv) including recurrences agrees across the tables. Two cavity entries changed. These times use the printed units, w for weeks and m for months. Row numbers refer to the journal supplement.

| Row | Cavity in preprint | Cavity in journal | First pneumothorax in both tables |
|---|---|---|---|
| 1 | 1m | 1m | 20m |
| 2 | 2w | Preexisting | 3m |
| 3 | 2w | 2w | 3w |
| 4 | 2w | 2w | 2w |
| 8 | 6m | 8m | 9m |

Preprint p. 6 and the [journal Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC8284672/) both give the three first subpleural events at two weeks, three weeks and **eight** months. The tables give two weeks, three weeks and **nine** months. The eight-month event in the prose lacks a row identifier. The response describes one week from detection to rupture for row 8 and the same day for row 4. Subtracting rounded months cannot resolve these intervals. A cavity already present before therapy in row 2 complicates any count of new cavities.

## The corrected table answers a different question from the remaining sentence

- The preprint abstract gives 80% for cavitation preceding collapse. Its Results give cavity counts of 5/5 among people with collapse and 1/15 among those without. Table 1 prints these fractions under incidence of collapse by cavity status. These directions are different.
- In response to reviewer point 4 on Table 1, the authors explicitly confirm the corrected comparison. The **journal Table 1** gives collapse in **5/6 with a cavity and 0/14 without one**. This agrees with the journal supplement. Row 5 lists a cavity at one month and no collapse time. The same pattern occurs in the earlier table.
- The journal Results say no one without collapse developed a cavity. The table implies **one of 15** without collapse had a recorded cavity. The journal abstract and Results give 83% for a timing claim. Five of six describes how many people with a cavity had a collapse. It cannot establish how often a new cavity provided advance warning among the five people with collapse. No causal inference or risk estimate for EMC follows.

The abstracts both describe 20 people and 2012–2019. Preprint Methods p. 4 gives 2014–2018 and reports 32 treated, four excluded and 19 analyzed. Those figures do not reconcile. Journal Methods gives 2014–2019, 32 treated, 12 excluded and 20 analyzed. Both tables have 20 data rows. Do not infer an extra participant from the dates or assume that all records are interchangeable.

## How to check

[Search plan](plan.txt) and [retrieval log](sources.json) cover CiNii, J-STAGE and Nagoya City University's repository. The CiNii search for Aiba and pazopanib returned both versions. The Japanese author and drug search (相羽 久輝 パゾパニブ) returned a [same-center report of interstitial pneumonia](https://doi.org/10.18888/se.0000001764). Its public abstract gives myxofibrosarcoma. CiNii's three Japanese title hits for パゾパニブ 気胸 identify myxofibrosarcoma, osteosarcoma and angiosarcoma. J-STAGE returned the first two. This was a targeted metadata and source check. Proceedings may lack indexing. National Diet Library queries timed out, one J-STAGE combination returned an error, and the preprint v2 route gave an error page. No complete search of Japanese reports is claimed.

Run `python -B check.py` here for the offline arithmetic. With the original response cache, `python -B check.py CACHE_DIR` also checks hashes, counts, DOCX cells, PDF text via Poppler's pdftotext, journal XML and Japanese abstract. The three preprint Additional Table links gave byte-identical files. Only the article DOI, attachment positions and hashes are logged for them. No source documents are redistributed. This is an AI-assisted check, pending human verification.

**Next step.** Seek a public correction or dated scan chronology explicitly linked to row 8, including whether the first cavity and the one that ruptured were the same lesion. A separate pathology statement is needed for the subtype. Until then retain the sequence and both dates as reported.
