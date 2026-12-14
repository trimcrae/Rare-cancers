---
id: DOC-EMC-DRILON-METASTATIC
title: Two metastatic survival medians and two possible cohort sizes in Drilon 2008
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Determine whether ordinary rounding explains conflicting times and group sizes before reusing either figure.
scope: The two-center EMC study, archived journal versions and an example of later reuse.
audience: [external reviewers, maintainers]
---

# Which patients contributed to the metastatic survival estimate?

**Drilon et al. give 1.7 years in one section and 17.8 months in another.** The first figure equals 20.4 months. Both concern survival after detection or diagnosis of metastatic disease. Neither is specific to pulmonary metastases. As a possible clue, the reported site percentages work together for 30 people with spread among 87 total, even though multiple counts in the paper support 86 total.

## What the sources show

The [archived publisher text](https://web.archive.org/web/20200608172144id_/https://acsjournals.onlinelibrary.wiley.com/doi/full/10.1002/cncr.23978), [2022](https://web.archive.org/web/20220911171551id_/https://acsjournals.onlinelibrary.wiley.com/doi/10.1002/cncr.23978) and [2024](https://web.archive.org/web/20240217012915id_/https://acsjournals.onlinelibrary.wiley.com/doi/10.1002/cncr.23978) captures and [PMC manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) reproduce the same conflicting values. They are versions of one study.

| Location | Reported result | Implication |
|---|---|---|
| Abstract and Patient Selection | 87 patients in 1975–2008 versus 86 in 1975–2006 with data censored March 1, 2008 | Treatment and follow-up windows could differ. The 57 men and 29 women and Table 1 site counts each total 86. |
| Clinical Features of Local and Metastatic EMC | 76/86 labeled approximately 87% localized, 34% presenting with or later developing metastases. Median survival from metastatic diagnosis 1.7 years. | The exact localized fraction is 88.4%. The number contributing to this median is unspecified. |
| Treatment Outcomes, Follow-up and OS, Table 2, Figure 2 | 19 distant recurrences among 73 treated with curative intent. Overall follow-up stated for all 86. Median survival after detection of metastases **17.8 months for 28** with follow-up. | The Discussion describes under 18 months. Figure 2D shows all 86, so it cannot adjudicate the metastatic median. |

The general survival methods specify time from wide local excision. The two passages above separately refer to timing from metastasis. Neither provides the underlying risk table. Even the lower rounding boundary of 1.7 years is 19.8 months, above the upper boundary of 17.85 months for 17.8. [Mitchell et al., Discussion, reference 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3177793/) repeat 1.7 years. For the [existing clinical concept](../../../manuscripts/care-delivery/emc-oligometastatic-rt-concept.md), keep the 28-person qualifier and the alternative estimate visible if citing 17.8.

## What headcounts can explain

Assume percentages round to the nearest whole point, 76 initially localized, 19 with distant recurrence among the 73 and anywhere from zero to three additional cases among the remaining localized patients. Assume mutually exclusive sites at first spread. [Enumeration](check.py) yields the following.

- With **86 total**, 34% implies 29 ever metastatic. Ten initially metastatic plus 19 distant recurrences give 29. No split of 29 reproduces the reported 63% lung only, 17% lung plus another site, 20% other only and 80% any lung. A split of 18, 5 and 6 gets within one percentage point of all four.
- With **87 total**, 11 initially metastatic plus 19 later give 30. A split of **19, 5 and 6** gives all four percentages. The same model fits the 87% initially localized, 13% initially metastatic and 34% ever metastatic. Among denominators 1–33, including smaller subsets with missing site data, only 30 gives all four rounded site percentages.
- Allowing absolute differences up to 1.5 percentage points across all margins also accommodates 86 total and 29 or 30 with spread. Loose approximations or different data cuts could explain these observations. The arithmetic cannot identify an additional patient.

Different groups could also give different medians. In a hypothetical group of 28, let 13 deaths precede one withdrawal. Death 14 at 17.8 months puts survival just below half. Adding one or two people followed past death 15 at 20.4 months moves the crossing to that later death. This Kaplan–Meier example demonstrates a possibility. There is no evidence for these invented event times or for a specific mechanism of missing follow-up.

## Implications for the treatment paper

The [earlier course analysis](../../2026-12-13-emc-audit/drilon/README.md) is separate. The Discussion before Table 5 groups both McGrory responders under follow-up up to six years without progression. The [original account](../../2026-12-14-emc-series/han/README.md) specifies six years without disease for the complete responder and eventual relapse and death for the partial responder. A period without progression can precede relapse. Preserve the later outcome and avoid extending six-year control to both.

[Plan](plan.txt) · [Receipts](sources.json). PubMed links for the three historical studies showed no attached erratum in this retrieval. Crossmark status for Drilon was unavailable. No separate patient file was found in the versioned PMC listing. This targeted comparison cannot rule out corrections elsewhere. An independent human reader should check the two clocks, site denominators and missing observations before proposing any clarification. No corrected prognosis follows.

Run `python -B check.py` offline or add a directory of cached files stored under their receipt keys for hash and text checks with lxml. The captures include gzip where returned. This is an AI-assisted comparison.
