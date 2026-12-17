---
id: DOC-EMC-GUIDANCE-TOXICITIES-20261217
title: Separating tumor stability, treatment time and severe adverse events
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Trace the EMC observations behind mixed treatment claims and test their denominators.
scope: One clinical series, three reviews, a linked notice and its parent.
audience: [external reviewers, maintainers]
---

# What actually happened in EMC?

[Bupathi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5687737/) followed eight evaluable patients after adding temozolomide to pazopanib. Tables 1, 3 and 4 and Figure 2 link a single molecularly supported EMC case to **19 months on pazopanib with stable disease as best response, followed by two months on the combination with progression**. Those are treatment durations. The [2024 skull base review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10971225/) puts two different diagnoses side by side in Table 1. The other case had dedifferentiated chondrosarcoma and stable disease on combination treatment. Neither the site of a responding lesion nor an EMC-specific side effect can be inferred.

The case series abstract says all four people with clinical benefit remained on therapy. Table 3, the three stars in Figure 2, Results and Discussion support **three of four**. One partial response plus three stable cases among eight still checks out. No change to treatment efficacy can be inferred from that discrepancy.

The paper states a Kaplan–Meier analysis. Ordinary medians of Table 3 treatment durations reproduce both reported progression-free survival medians exactly, 3.5 months overall and eight months among the four benefiting. If each unstarred duration ended in progression or death and each starred duration were censored, four events by month two would bring the overall estimate to 50%. Among the four, censoring at five, one event at seven and censoring at nine and 15 leaves survival at two thirds. A median would remain unreached. **This tests an assumption.** The paper starts the clock at a preceding clinic visit. Actual events and last follow-up dates may differ. The next decisive evidence would be group risk sets, numbers of progression events and a common analysis cutoff.

## Three reviews

- [Skull base review](https://doi.org/10.3390/jpm14030261), §4.1.1, uses positive response language for trabectedin. [Morioka Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) show both EMC cases stable, with measurements down 1% and 27%. The only partial response occurred in mesenchymal chondrosarcoma. In §3.2.1 and Table 1 the upper median of 19.9 months and comparator of eight months come from [Duffaud](https://pubmed.ncbi.nlm.nih.gov/33895682/), who reports **weeks** for both. This error concerns a different cohort. Do not apply these numbers to EMC. The 20 distinct trials in Table 3 give nine phase II alone. [One trial](https://clinicaltrials.gov/study/NCT03277924) explicitly allows EMC while [another](https://clinicaltrials.gov/study/NCT04950075) excludes it. Eligibility alone cannot establish enrollment. In Table 2, the model name differs from [Higuchi](https://pubmed.ncbi.nlm.nih.gov/36636023/). See [Cellosaurus](https://www.cellosaurus.org/CVCL_1238) for a separate identity caution. Absence of a detected EWSR1 fusion alone cannot exclude every EMC.
- [Bone sarcoma review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9697271/), §1.2 ref 10, cites the [eleven-person EMC chemotherapy study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) for a broad high-grade chondrosarcoma statement. The 2017 case series also cites it when characterizing cytotoxic activity as weak. Neither passes on the survival estimate. Both interpretations need context given four partial responses among ten evaluable. In §3.3 ref 117 of the review, no denominator up through 33 accommodates 12 or more severe events at a rounded 33%. [The source](https://pmc.ncbi.nlm.nih.gov/articles/PMC7237692/) already reports 12 with severe loss of appetite alone. This tightens the previous apatinib-27 and apafen-14 check, with no new independent safety error. The next paragraph repeats the [anlotinib abstract](https://pmc.ncbi.nlm.nih.gov/articles/PMC8559478/) count of three chordomas where its table gives four.
- [Apatinib synthesis](https://pmc.ncbi.nlm.nih.gov/articles/PMC8010174/), Table 5, gives the EMC pazopanib sample as 26. [Twenty-six started and 22 were evaluable](https://pubmed.ncbi.nlm.nih.gov/31331701/). Response is compatible with 4/22. Control fits 20/22 if including [16 stable](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) as well. The separate apatinib analysis is mixed. Figure 3 counts 29/33 for Xie, compatible with including short stability. Xie gives 26/33 at three months. Different definitions explain why these can coexist.

## Reconstructing the mixed apatinib estimates

[Forest inputs](forest.csv) combine Table 1 and a visual transcription of Figures 2–3, keyed by reference despite a row-order swap. Two studies lack plotted rows and five have smaller denominators. The 827 sample entries become 739 observations across 19 rows. [Ref 40](https://pmc.ncbi.nlm.nih.gov/articles/PMC6395676/) contains 42 soft tissue cases. [Ref 45](https://pubmed.ncbi.nlm.nih.gov/31786466/) has 42, matching recruitment months, the same [trial identifier](https://clinicaltrials.gov/study/NCT03121846) and ten responses. The registry start date and scope disagree with parts of the reports. Patient overlap is likely but unproven. Ref 32 shares dates and denominator but the [AACR lead](https://doi.org/10.1158/1538-7445.am2018-ct083) differs in authorship and numbers. Retain it separately.

| Model inputs | Objective response | Disease control |
|---|---:|---:|
| Published rows | 23.85% | 79.16% |
| Without ref 45 | 23.69% | 78.65% |
| Without refs 32 and 45 | 24.53% | 78.49% |
| Xie changed to 26 only | 23.85% | 78.59% |

These sensitivity analyses cannot estimate an EMC-specific effect. The inferred model fits a binomial likelihood with a normally distributed random intercept on the logit scale by 48-node Gauss–Hermite quadrature. Back-transforming the intercept and Wald limits reproduces both pooled estimates and confidence intervals. Deleting each study also reproduces Table 4 limits. A [later meta-analysis](https://pubmed.ncbi.nlm.nih.gov/41395622/) repeats the 827 and rounded estimates. The methods text and plot labels disagree about model selection.

## Verification and remaining work

Run `python -B check.py` here with NumPy and SciPy. Supply the local raw directory as an argument for additional lxml checks and SHA-256 verification against [source receipts](sources.json). Images were read by AI. [Coverage](coverage.csv), [comparisons](checks.csv), [references](refs.csv), [trial crosswalk](trials.csv) and [passages](passages.csv) separate aggregate checks from missing source data. Body paragraph locators count JATS body p elements from one including captions. The three review PubMed incoming-link lists yield 36 edges, 30 bibliographies and 26 directly linked body paragraph sets. Ranges and missing bodies remain open. The case series was traced back from the skull base review. Its wider forward chain is next. PubMed and targeted Crossref update searches cannot rule out other notices. [The identified correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC7132089/) changes author name order only in an [out-of-scope paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6961717/). See [exclusions](exclusions.csv).

Independent human verification remains pending. Prioritize rereading the survival definitions and stars, the two Duffaud units and the matching trial rows. Confirm conference versions before resolving overlap.
