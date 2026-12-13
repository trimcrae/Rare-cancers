---
id: DOC-EMC-IMMOTION150-DESIGN-20261213
title: IMmotion150 analysis choices
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Fix comparisons before scoring the renal trial.
scope: Exploratory cross-disease test of EMC gene panels.
audience: [external reviewers, collaborators]
---

# Analysis choices before scoring

I reviewed the repository labels, sizes and variable definitions before writing these rules. This dated internal note is not a registered clinical analysis.

1. Require unique linked patient, pretreatment specimen and expression IDs. Inspect treatment naming in the immune and nonimmune drug fields. Use only unambiguous arms. Compare sunitinib with atezolizumab and atezolizumab plus bevacizumab with atezolizumab separately. Describe all missing fields and selection from trial totals.
2. Use unique exact symbols with complete measurements. Apply the parent score across all eligible linked participants together before splitting by drug or outcome. Rank each gene with average ties divided by participant count. Take the positive mean minus the negative mean, using just the positive mean for all-positive panels. Main list is Table 2-1. Secondary lists are Figure 2C, Table 2-1 omitting genes classed as lung peaks by the parent GTEx mapping, and Table 2-4. No fitted coefficients or threshold search.
3. Primary outcome, if available, is deposited response (CR/PR versus SD/PD). Exclude absent or nonevaluable outcomes without reclassifying them. Compare every responder with each nonresponder in the same arm. Report fraction with higher responder score, half credit for ties. An arm contrast is this fraction minus the fraction for atezolizumab. A positive difference suggests stronger rank separation in the expected direction. Use 2,000 participant bootstrap draws within arms with fixed scores, 2.5th and 97.5th percentiles. The same reference draw serves each comparison.
4. If linked follow-up is available, also compare all within-arm pairs whose shorter observed progression-free time ends in an event. Exclude tied times. Report fraction in which the participant observed longer has higher score, half credit for tied scores. Use the same bootstrap. If response is unavailable, use this outcome alone.
5. Check against the original report and note assay differences, attrition or arm ambiguity. Do not pool agents. These exploratory comparisons in another disease cannot show pazopanib activity in EMC or establish a treatment interaction.

## Extension after clinical metadata and report review, before expression scoring

Use a descriptive positive control, the six angiogenesis genes named in the renal paper, under the same rank scoring rule. The original investigators used different normalization. Test whether removing those genes changes Figure 2C separation, and report the full range of primary-outcome separations when assigning each missing outcome either status in every possible combination within arms. Keep those hypothetical assignments out of the main analysis. Freeze random seed 1502026.

## Added after seeing outcomes

The six-gene renal control performed well with sunitinib. Use paired bootstrap draws within each arm to compare each panel directly with this control, separately for response and progression-free ordering. This is a secondary benchmark, with no claim that one panel adds independent information to another or that the original investigators' procedure has been reproduced.
