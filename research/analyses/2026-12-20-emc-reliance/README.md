---
id: DOC-EMC-RELIANCE-20261220
title: Six-month trial thresholds and the reuse of EMC survival estimates
kind: memo
status: live
date: 2026-12-20
last_verified: 2026-12-20
purpose: Test the historical comparison, show which clinical claims recur and define the evidence needed to repair them.
scope: AI-only synthesis of the two priority tiers under amendment 8. Publication cutoff 15 December 2026.
audience: [maintainers, external reviewers]
---

# What does passing the six-month threshold establish?

[Evidence workbook](EMC-reliance.xlsx) · [Decision bounds](bounds.csv) · [Treatment series](series.csv) · [15-year survival passages](survival.csv) · [111 findings](catalogue.csv) · [Evidence](support.csv) · [Data guide](guide.txt)

**An earlier single-agent cohort would clear both numerical thresholds for the later combination study under a common definition of six-month success.** The earlier study need not be a valid control for this calculation. The result shows how little the threshold alone says about comparative efficacy. The expansion can still provide evidence of activity against its specified null. None of the comparisons here establishes which treatment improves survival, the added benefit of nivolumab or the order of therapy.

## The clinical comparison

The [pazopanib appendix, Figure 1C, printed p. 5](https://ars.els-cdn.com/content/image/1-s2.0-S1470204519303195-mmc1.pdf#page=6) starts at trial inclusion with 20 EWSR1 and three TAF15 cases. At ten months 16 and one remain at risk. With continuous observation from entry, at least **17 of 23** were event-free through month six. This uses the risk rows alone. The [extracted steps](../2026-12-16-emc-followup/graph/steps.csv) and absence of marked early censoring suggest 18–19 successes. A step spans roughly 5.66–6.10 months under calibration uncertainty. The 22 cases in each response-based panel overlap the 23. They add no independent observations.

The [GEIS-52 protocol, v12 p. 106](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/5d6465dd-b2e6-4a5e-a375-19a0763a4f68/download#page=106) requires at least 13 of 20 then 15 of 22. For S known successes among N, any k contain at least max(0, S − (N − k)). Apply the same binary rule to both reports, count uncertain outcomes as failures and put all failures first.

![Bounds for the two trial populations and changes of denominator](decision.png)

Even the conservative 17 yield minima of 14 and 16. The closer reading gives 78.3–82.6%, straddling the 80% alternative used for power. That alternative is distinct from the pass threshold. With 18 successes and all three unplotted starters counted as failures the minima fall to 12 and 14. The evidence therefore supports a specific conditional comparison within the plotted cohort. The scope of the [indexed correction](https://pubmed.ncbi.nlm.nih.gov/31579002/) to the [pazopanib article](https://pubmed.ncbi.nlm.nih.gov/31331701/) remains unresolved. Check the corrected appendix before external use.

The [combination abstract](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) reports 24 accrued, 23 evaluable and 16 progression-free. Its 22 best responses do not identify its 22 decision participants. The guarantee for 16 holds within 23 and can fail within 24. The earlier trial excluded previous antiangiogenics. The later report gives six prior exposures among 23 evaluable. Unknown overlap, eligibility, prior progression, scan times, time origin and handling of withdrawal prevent using these cohorts as an exchangeable historical comparison. No assertion about implementation follows from public protocol versions alone.

![One possible ordering yielding both 16 observed and 77 percent estimated](censoring.png)

The fraction and survival estimate can coexist. Among 128 event or censor sequences with seven exits from 23, 13 yield 77% rounded under [specified assumptions](../2026-12-20-emc-landmarks/README.md). This is a counterexample to a claim of inconsistency. It gives neither a likelihood nor the actual event order. If the last withdrawal is at six months after confirmed event-free status, 22 outcomes could be known. Ask for aggregate decision sets, censoring before and at six months and the estimator. Separately, with independent binary outcomes, a final 15 of 22 implies at least 13 among the first 20. The [written rule](../2026-12-13-emc-response/endpoint/README.md) passes with probability 280600/4194304 = 6.69% at the 50% null versus the stated 5%. This is a design calculation, distinct from the observed trial result.

## Which changes most deserve a reader's attention?

1. **Correct the historical endpoint used in an actual protocol.** [v8 p. 64 ref 37](https://euclinicaltrials.eu/ctis-public-api/documents/2024-514776-40-00/081464dc-a989-47db-8751-8540302b10c4/download#page=64) and v12 ref 71 cite 25% for six-month progression-free survival (PFS). [Drilon, Tables 4–5 and Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/) give 40% PFS and a 5.2-month median. Eight of 32 assessed treatment courses had stable disease lasting at least six months. That 25% is a different outcome. Across 21 people there were 39 courses and timing data for 29. No evidence establishes how 25% entered the protocol or that it set the 50% null. The two versions constitute one use. [Han](https://pubmed.ncbi.nlm.nih.gov/22315646/) separates patients and courses and [O’Neill](https://pubmed.ncbi.nlm.nih.gov/30967942/) preserves all four PFS landmarks.
2. **Resolve a widely repeated prognosis number at its source.** [Drilon, Abstract and Results](https://doi.org/10.1002/cncr.23978) report 58% at 15 years in a mixed population of 86. Figure 2D reads about 52% (pixel sensitivity 50.93–52.79%, neither a confidence interval nor a replacement). At least [23 later reports](survival.csv) use 58% at 15 years, 14 as a single value and nine as the lower end of a range. [One applies it to localized disease](https://pubmed.ncbi.nlm.nih.gov/34446510/). Ask for the output, uncertainty, numbers at risk and correct population. Shared values alone do not show direct attribution, independent confirmation or changed patient care.
3. **Repair a comparison whose direction changes.** [Brown, Discussion p. 5 ref 18](https://doi.org/10.1016/j.ctarc.2022.100530) compares 43.8% metastatic five-year survival with 71%. [Wagner, Table 2](https://pubmed.ncbi.nlm.nih.gov/32856598/) gives 71% at one year and 39% at five. Matching the time changes the descriptive difference from −27.2 to +4.8 percentage points. Registry years overlap. No survival improvement or downstream use of this specific comparison was established.
4. **Withhold a disputed chemotherapy benchmark.** [Table 2 and Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) support four partial responses among ten assessed. With 11 common starts, five still observed and at least two earlier surgical withdrawals, [the minimum six-month PFS is 5/9](../2026-12-17-emc-completion/riskset/README.md). Neither 50% in text nor about 52% on the curve fits those assumptions. Retain presurgical follow-up. Verify time origins, dates and risk counts before assigning a replacement. [A later report](https://doi.org/10.5603/ocp.108816) repeats 50%.

The priority order weighs demonstrated use, consequence and confidence qualitatively. Direct use in a protocol outweighs paper popularity. A numerical reversal with no demonstrated uptake deserves a focused correction. Common problems are substitutions of endpoint, observation unit, population and time. The evidence supports revising these statements while retaining signs of drug activity and long disease courses in some patients. It establishes no practice reversal.

## Scope, challenge and uncertainty

This is a retrospective, question-led analysis of existing records selected after the wider audit. [The earlier synthesis](../2026-12-20-emc-synthesis/README.md) proposed three clinical contrasts in one review. Independent challenge narrowed the case for a paper to a methods question. The [expanded extraction](series.csv) checks the alternative explanations, including accurately reported results. The key reconstruction emerged during challenge. Restricting to full audits would omit the GEIS protocol and Brown passages. Direct passage verification supports those comparisons, without making their reports complete.

The two priority tiers have 405 full audits among 792 assignments. Another 112 reached available evidence only, 253 closed on access evidence and 22 lack verified text and remain unresolved. The 111 retained Major findings affect 85 eligible records (81 and four by tier). Seventy-seven findings have a fully audited report and 34 rely on partial audits alone. The source classifications span 81 printed, 26 conditional and four with both types. One earlier sunitinib interpretation was withdrawn before this analysis. This checkpoint makes no grade, record or assignment changes. No error prevalence is estimable.

AI readers reviewed reuse for all 111 findings in disjoint groups. Independent AI challenges tested prominent uses, negative examples and proposed comparisons. The 15-year check added two passages and corrected one range classification. An unrelated 10-year estimate was excluded. [The complete decision log](reliance.csv) distinguishes internal comparisons, protocol statements, repeated claims and advice. Categories describe evidence types. A citation alone proves no endorsement. All scientific judgments here are AI-only. No clinician, laboratory, original investigator or independent human verified this synthesis.

[OpenAlex](requests.json) matched 713 of 792 records and 78 of 85 affected reports. Of the matched works, 567 supplied references. We retained 3,773 distinct links between priority records. Drilon has 189 indexed citations and 108 incoming links here. The 23 appearances are a separate passage count. The focused priority subset yielded 445 matches among 497. The top 100 retained the same membership, including 14 affected reports, with five position changes and a six-way tie at ranks 97–102. Keep the original ranks for review scope. This sensitivity check does not complete a broader multilingual search refresh.

## Reproduce and continue

Run from the repository root at this revision.

```sh
P=research/analyses/2026-12-20-emc-reliance
python -B "$P/check.py"
python -B "$P/figures.py"
python -B "$P/workbook.py" --output /tmp/EMC-reliance.xlsx
```

See [guide](guide.txt) for the collection limits, cache verification, data dictionary and corrections process. [Notice checks](notice.csv) did not identify another change that settles these comparisons. Next verify the scope of PMID 31579002 against Figure 1C and reconcile the GEIS-52 sets against an analysis plan or final cohort table. Retain both uncertainties until public evidence resolves them. A public dataset release and any correspondence require separate authorization.
