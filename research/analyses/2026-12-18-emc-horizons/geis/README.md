---
id: DOC-EMC-HORIZONS-COHORTS-20261218
title: What can the historical series tell us about five-year recurrence?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Distinguish follow-up fractions, survival and time-specific local recurrence.
scope: Two primary cohorts and four contextual source checks in packet 29. AI verification only.
audience: [external reviewers, maintainers]
---

# What can the historical series tell us about five-year recurrence?

The [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) gives **30–50% local recurrence at five years** in the graphical abstract. The closing clinical anatomy paragraph cites Meis-Kindblom for the range without that time qualification. The graphic itself does not name a source. The [1999 abstract](https://pubmed.ncbi.nlm.nih.gov/10366145/) supports **40 of 83 patients with local recurrence during observation**, with multiple recurrences in 23 of those 40. It attaches five years to survival. The denominator for metastasis is different again, 35 of 76.

Of the 117 patients, 99 had follow-up. If both assessed sets belonged to those 99, at least 60 and at most 76 had both endpoints assessed. The margins permit anywhere from zero to 35 people with both events. Neither the event overlap nor a time-specific incidence is recoverable this way. The [original article](https://doi.org/10.1097/00000478-199906000-00002) remains partial. Publisher routes did not supply its full pages. Check pp 636–650 for time origin, competing deaths, numbers at risk and survival curves before resolving [core28-08](../../2026-12-18-emc-overlap/central/checks.csv). Do not promote this to a confirmed error.

## A separate series with case-level times

[Oliveira et al., pp 900–908](https://www.nature.com/articles/3880161.pdf) explicitly left local recurrence out of survival analysis because only three patients recurred. In Table 2 and the clinical results, cases 20, 21 and 7 recur at three months, 4.8 years and eight years from diagnosis. The last event is beyond five years.

| Months from diagnosis | Patients immediately before exit | First exit for this calculation |
|---:|---:|---|
| 3 | 23 | Case 20 local recurrence |
| 6 | 22 | Case 5 last contact |
| 8 | 21 | Case 9 died |
| 12 | 20 | Case 6 last contact |
| 23 | 19 | Case 1 died |
| 24 | 18 | Case 23 last contact |
| 57.6 | 17 | Case 21 local recurrence |

Sixteen remain under observation without a first local event at five years. Use the last reported contact as the censoring time and assume complete local observation until then or death. Start all 23 at diagnosis, including three with baseline metastasis. Count each person once. The last contact of case 20 at 39.6 months does not remove that patient again.

- Censoring deaths, one minus Kaplan–Meier is 1 − (22/23)(16/17) = **9.97%**.
- Treating death before local recurrence as a competing event, the Aalen–Johansen incidence is 1/23 + (22/23)(20/21)(18/19)(1/17) = **9.42%**.

These are **reviewer sensitivity calculations** for a small selected cohort with two observed events by the horizon. Precision is for arithmetic verification. Case 3's primary was found 4.3 years after metastatic presentation. The table lacks operation dates, a surveillance schedule and individual confirmation of complete endpoint follow-up. The calculations cannot establish risk after surgery, estimate a treatment effect or adjudicate a different population's rate. The [ESTRO endpoint](../radiation/README.md) counts death itself as failure.

## Size, staining and prognosis

- The 12th of 23 diameters is **9 cm**. The abstract and results say 9.5 cm. Removing the delayed primary, or any other single row, still gives 9 cm. In the printed ≥10 cm group, only case 2 remains at 22 years and dies then. Figure 6A stays above zero. Case 8 alone extends to 23.5 years and is listed at 9 cm. Retain the [previous curve tests](../../2026-12-16-emc-diagnosis/figures/README.md) and their single underlying size question. A reconstruction that fits the plot cannot identify the authors' data.
- The [HTML](https://www.nature.com/articles/3880161) and rendered abstract use inclusive cutoffs. Extracted PDF text can lose equality bars. In Table 3 the count of six focal synaptophysin results holds. Desmin and GFAP positives lack the focal marker despite the wording in Results. Extent remains uncertain.
- The [prior univariate calculations](../../2026-12-16-emc-diagnosis/eleven/tests.csv) recover the mitosis comparison in Figure 6D with metastases present at diagnosis entered at time zero. Restricting to initially localized disease changes P from about .037 to .088. This changes the question and population. The [Turkish case](../turk/README.md) reports a search limitation. A prognosis analysis already existed.

See [comparisons](checks.csv), [component coverage](coverage.csv) and [receipts](sources.json). The four other records are two hematoma comparators and two book editions. Their original patient listings or exact cited pages remain open. Run `python -B check.py` offline or pass the receipt directory containing response bytes to check hashes. No private patient information or human signoff.
