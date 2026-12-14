---
id: DOC-EMC-DRILON-RISK-BOUND
title: How many observations must still be in the chemotherapy curve at six months?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Compare risk counts and durable stability without assuming individual treatment histories.
scope: Figure 3 and Table 4 in the 2008 Drilon series.
audience: [external reviewers, maintainers]
---

# Could eight observations still be at risk at six months?

**Under standard assumptions, eight would be too few.** The [earlier check](../../2026-12-13-emc-audit/drilon/README.md) found eight of 32 evaluable chemotherapy courses with at least six months of stable disease in [Drilon et al., Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2779719/). A [case report with serial lung findings](../rescue/README.md) also cites the 25% result. Figure 3 reports progression-free survival of 40% at six months and 26% at nine. Here we ask whether those eight stable courses could be the entire risk set at six months.

[The curve](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ece3/2779719/265ab9bedd6a/nihms139129f3.jpg) has at least three distinct drops between the six-month level and month nine. For ordinary unweighted Kaplan–Meier without later entries, three failures leave at most (n−3)/n of the earlier survival probability if n observations were at risk. Censoring before a failure only lowers that maximum. Additional failures, including ties, cannot help.

- If n is eight, the ratio cannot exceed 5/8 = 0.625. Allowing nearest-percent rounding, the reported values require a ratio of at least 25.5/40.5 = 0.62963. **At least nine risk-set observations** are needed. The rounding margin is small.
- The short mark near column 415 comes after the six-month tick and before all three drops. If it means censoring, **at least ten** were needed before that mark. Even ±1.5 percentage points leaves at least nine under this assumption. We do not need to decide whether the mark near 458 comes before the nearby drop.
- A conditional sequence starting with ten, censoring one before each of the first two failures and observing a third failure, multiplies 40.3% by (8/9)(6/7)(5/6), giving 25.6%. This is an existence example only. With only two genuine drops, eight cannot be excluded by the rounding bound. Without relying on the censor, allowing ±1 point also weakens it to eight.

The central reading depends on the labeled 40% applying to the lower plateau at the step close to six months, on the three later steps being real and on both percentages referring to the plotted curve. Its opening segment remains problematic as described in the earlier check. This local calculation uses no starting sample size. Risk observations may be repeated courses. The [first-drop check](firstdrop/README.md) is a separate pixel argument with its own tolerance limit.

The 21 people had 39 courses, 32 with response records and 29 with progression times. The risk table, case linkage, assessment timing and exact handling of treatment stops are missing. The last stable assessment could precede a later recorded progression. The findings give another reason to separate the endpoints. They cannot establish an error in the curve or supply a per-person benchmark. Retain the request for actual numbers at risk and for first-course results in the prior analysis.

Run `python check.py` with an optional original JPEG path to test all three drops across four grayscale cutoffs and two stroke lengths. The [original source records](../../2026-12-13-emc-audit/drilon/sources.json) and [18 treatment rows](../../2026-12-13-emc-audit/drilon/table4.csv) were reused. A separate AI calculation checked the inequality and challenged rounding.
