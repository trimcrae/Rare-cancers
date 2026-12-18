---
id: DOC-EMC-PIN26-20261218
title: What do the two EMC trial abstracts actually measure?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Compare early pazopanib counts, combination trial timelines and their clinical interpretation.
scope: Two clinical abstracts, a tissue abstract and twelve linked controls or unfinished records.
audience: [external reviewers, maintainers]
---

# What do the two EMC trial abstracts actually measure?

## Stable disease on pazopanib

The [2017 abstract 11062](https://doi.org/10.1200/JCO.2017.35.15_suppl.11062) reports 24 entrants. One died early and three were too early to assess. The counts cover 20 people exactly.

| Best response | Patients | Printed | From the counts |
|---|---:|---:|---:|
| Partial response | 1 | 5% | 5% |
| Stable disease | 17 | 75% | **85%** |
| Progression | 2 | 10% | 10% |
| Total | 20 | 90% | 100% |

The increase is ten percentage points in the stable category alone. This cannot tell us how many lung deposits shrank, how long stability lasted or how the disease would have behaved without treatment. Keep 65% clinical benefit distinct. [The registry](https://clinicaltrials.gov/study/NCT02066285) adds a symptom condition. Stopping later for progression can follow stable disease.

The dose figures imply 658 ÷ 800 = 0.8225, or **82.25%** on a shared basis. The printed 0.82% is consistent with an accidental percent sign after a rounded fraction. Confirm time and interruption rules before changing the statistic. This is a reporting check, with no change to treatment advice.

The 77% metastatic and 23% locally advanced split cannot be ordinary rounding across 24. An unreported smaller baseline set could explain it. Prior-treatment counts total 21. Rounding those three shares to a fixed total of 100 can reproduce 86%, 9% and 5%. No missing baseline history can be identified individually.

The abstract called the trial negative against three responses in 21. The registered second-stage target is three in 24. The [later article](https://pubmed.ncbi.nlm.nih.gov/31331701/) reports four responses among 22 evaluable patients, 23 in the modified population and 26 treated. Its [appendix](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf) sums to 26 across 11 sites. The protocol wording on recent progression depends on prior treatment and prior radiation. Actual entry and eligibility are different questions. The [published erratum](https://pubmed.ncbi.nlm.nih.gov/31579002/) is linked to this article. Its scope remains unknown. There is no basis for connecting it to the two 2017 percentages or the [interval comparison](../../2026-12-18-emc-durations/protocols/README.md).

The [case paper](../../2026-12-16-emc-combination/masslung/checks.csv) transmitted the interim counts accurately. A [second comparison](../../2026-12-18-emc-antigens/antigen/checks.csv) supports 5%. Those earlier checks had already noticed the stability discrepancy. This packet gives it a primary source entry.

## Two different kinds of end dates

[The EMC combination report 11513](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) includes Spain, Italy and the UK and gives an accrual window ending in July 2024. The [US record](https://clinicaltrials.gov/study/NCT03277924) marks both primary and study completion as 30 June 2024. Its last posted update was in August 2024. The [European record](https://euclinicaltrials.eu/ctis-public-api/retrieve/2024-514776-40-00) identifies both GEIS-52 and NCT03277924 and separates country events.

| Country | End of recruitment | End of trial |
|---|---|---|
| Italy | 7 Feb 2024 | 30 Sep 2025 |
| Spain | 30 Jun 2024 | 30 Jun 2026 |
| UK | Planned through Jan 2025 | Unknown here |

These notifications add information beyond the [earlier planned timeline](../../2026-12-18-emc-durations/schedule/checks.csv). The US date matches the Spanish recruitment event. That coincidence alone cannot establish a transcription error. The [UK research summary](https://www.hra.nhs.uk/planning-and-improving-research/application-summaries/research-summaries/immunosarc-2-protocol-version-7/) allows cohorts 1–6. July accrual remains possible. No final site or actual UK date is supplied. The REC opinion is dated 2020 and does not date the current wording. Keep one timing conflict, with no inference of a protocol violation or duration of EMC follow-up.

The [prior full abstract comparisons](../../2026-12-17-emc-sunitinib/course/checks.csv) cover response, safety, endpoints and design. The 24 recruited, 23 evaluable, 22 response classifications and 16 progression-free at six months require separate labels. The crude proportion is 69.6%. One event, two censored observations and four more events could yield a survival estimate rounding to 77%. That is an illustration only. The [review](../chondral/README.md) repeats both quantities. The actual estimator and risk set remain open. The [German preview](https://doi.org/10.47184/tk.2025.04.2) discusses cohort 7a, a separate disease. Recover the body passage corresponding to the EMC reference before assessing transmission.

## Other controls

The clinical review also names [NCT04551430](https://clinicaltrials.gov/study/NCT04551430) as EMC-focused. Compare its exclusions with [LBA11504](https://doi.org/10.1200/JCO.2023.41.17_suppl.LBA11504) and the different randomization in [NCT05836571](https://clinicaltrials.gov/study/NCT05836571). Only the latter explicitly lists EMC. Do not assign actual participants based on eligibility. One finding is recorded at the review.

The [Ferrara record](https://sfera.unife.it/handle/11392/2436369) supplies the full 2018 abstract on 12 tumors. The three stained samples cannot establish every RNA-based comparison. The reported immune association does not establish efficacy of any regimen. Check the testing family before interpreting a nominal p-value.

See [checks](checks.csv), [coverage](coverage.csv) and [source receipts](sources.json). Run `python -B check.py` for arithmetic. Add the external raw directory to check captured source bytes and selected source anchors. Related trial and archived case receipts are in [chondral](../chondral/sources.json) and [anatomy](../anatomy/sources.json). Failed requests carry no scientific weight. These three complete reviews cover the published abstracts as distinct reports under protocol item 1. Reopen for missing integral material. Separate conference presentations, the full 2019 article, underlying data and human verification remain outstanding.
