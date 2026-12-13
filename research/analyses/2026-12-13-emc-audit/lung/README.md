---
id: DOC-EMC-LUNG-RELAPSE-AUDIT
title: What can we infer about surgery after lung relapse?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Check the first pulmonary relapse denominator and comparative evidence.
scope: Published human EMC series and relevant mixed sarcoma reports.
audience: [maintainers, external reviewers]
---

# Surgery after lung relapse

**An EMC study did test salvage surgery. Its published results still allow opposite conclusions.** The question was whether people initially treated for localized EMC live longer after surgery for a first lung-only relapse. The comparison needs patients eligible for both approaches at the same time. None of the checked reports supplied that comparison. This is a research checkpoint with incomplete coverage.

## What the MD Anderson study adds

[Bishop et al., Methods and Results including salvage treatment](https://pmc.ncbi.nlm.nih.gov/articles/PMC7771031/) followed 41 initially localized cases treated in 1990–2016. Thirteen developed distant disease, 12 in the lung and one in bone. Five underwent resection of metastases, so **four or five** lung-involved patients had some metastatic surgery. The operated site, absence of concurrent local disease, resectability and timing remain unlinked. Eight received systemic salvage. Five patients died of disease, all with distant spread.

The paper reports no statistically significant improvement in disease-specific survival after distant relapse with surgery (P = 0.15) or chemotherapy (P = 0.24). The general methods start survival at completion of local treatment. A separate time origin for these comparisons is unclear. Starting with patients who eventually had surgery can favor surgery simply because they had to survive until the operation.

**Why 5 plus 8 need not be two separate groups.** If the same 13 patients, survival times and ordinary two-sided log-rank test were used, exchanging group labels would give identical P values. The reported P values differ. Overlap is one explanation. Chemotherapy may cover fewer people than systemic therapy, or the comparisons may have used different records or clocks.

[The audit](audit.py) enumerates all orderings of five disease deaths and eight censorings without ties and every assignment of the two group labels to those orders. It uses the usual one-degree-of-freedom log-rank test with no continuity correction. It assumes the same 13 and equates systemic treatment with the chemotherapy comparison for this sensitivity check only. It retains assignments giving both reported P values rounded to two decimals.

- The retained scenarios allow one through five people receiving both treatments and either sign for observed minus expected deaths in the surgery group. Even fixing two surgery deaths allows both signs.
- Ignoring the time origin permits zero through five deaths among surgical patients. On the original treatment clock, the latest distant relapse at 154 months exceeds the last reported disease death at 122 months. Requiring the final observation to be censored leaves zero through four surgery deaths and both signs overall.

These are mathematical possibilities using selected summaries, without reconstructing individual records or enforcing all published time points. They give no probability to any scenario. Run `python3 audit.py | cmp - audit.json` here with Python 3.10 or later. The [results](audit.json) include internal consistency checks based on manually transcribed source numbers.

## Other evidence that changes interpretation

- [Kawamoto et al., histologies](https://link.springer.com/article/10.1007/s10585-020-10038-y/tables/2) include three EMC among 98 soft-tissue sarcomas in 2000–2017. [Median survival after pulmonary metastasis](https://link.springer.com/article/10.1007/s10585-020-10038-y/tables/3) was 38.9 months with surgery versus 10.5 without. [Adjusted hazard of death](https://link.springer.com/article/10.1007/s10585-020-10038-y/tables/5) was 5.623 times higher without surgery. [Eligibility differed sharply](https://link.springer.com/article/10.1007/s10585-020-10038-y/tables/4). One or two nodules occurred in 32/41 operated versus 11/57 others. Extrapulmonary disease occurred in 8/41 versus 24/57 and is absent from the displayed model. The tables do not split outcomes for EMC.
- [Chiusole et al., Table 1 and Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) cover Padova and Villejuif, 1980–2018. The table implies 26 − 23 = 3 metastatic patients without lung involvement. The [other-only curve](https://pmc-oa-opendata.s3.amazonaws.com/PMC7308468.1/fonc-10-00828-g0004.jpg) drops four separate times, requiring at least four people under ordinary survival estimation. The prose count of 22 lung cases leaves four, compatible with this check only. The 8 lung operations are 17% of 47 treatment entries across four categories, while the text reports 17 treated people. The number of distinct operated people remains uncertain. Figure 4 compares sites.
- [Fice et al., Rush, 1992–2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC8891938/) describe a pulmonary resection at a fourth local recurrence. The phrase isolated lung metastasis can coexist with active local relapse. Both synchronous cases reportedly died within 17 months, yet Table 2 lists follow-up of 10.5 and 26 months with disease death. Do not infer a 17-month outcome for both.
- [Drilon et al., MSK and Royal Marsden, 1975–2006](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) report 63% confined to lung at first metastasis, combining synchronous and subsequent spread. [Bonilla et al.](https://gsconlinepress.com/journals/gscarr/sites/default/files/GSCARR-2025-0194.pdf) report three nodules without other sites 19 months after surgery and 26 months recurrence-free after lung surgery. [Masrouha et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7492874/) document prolonged survival under observation. Selected successes cannot serve as controls.

**Next useful data** would link eligibility, all disease sites and burden at first relapse, operation date, systemic therapy, and death or last contact. Compare from the same detection date, allowing surgery status to change over time and accounting for why patients were selected. [Search and coverage log](sources.json) records gaps. Do not pool these cohorts or promote this to a treatment-effect paper.
