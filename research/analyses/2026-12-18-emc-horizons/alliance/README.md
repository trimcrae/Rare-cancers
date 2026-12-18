---
id: DOC-EMC-AL29-20261218
title: What can Alliance A091401 establish for EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Verify EMC assignments and the combination arm clinical benefit count.
scope: Partial Tier 1 AI audit and two linked source checks. Independent human review pending.
audience: [external reviewers, maintainers]
---

# What can Alliance A091401 establish for EMC?

[Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6126546/) identifies **one centrally reviewed EMC assignment per arm**. All 42 combination patients started and all treated patients experienced some adverse event. Taken together these statements imply exposure and an event of unknown type for the combination patient. They establish neither treatment causation nor grade. The single-agent patient could have been the one cancellation. Neither patient's eligibility for efficacy analysis, individual response, molecular status or survival can be determined.

## Why withhold the six-month result?

The manuscript gives 12% at both landmarks. At six months the printed six of 42 would give 14%. At twelve months five of 42 fits 12%. The [registry](https://clinicaltrials.gov/study/NCT02500797?tab=results) also gives 12% at six months among 42, implying five under ordinary rounding, without posting the count. It supplies no twelve-month check.

The registry labels the same 6–28% interval as 90% where the manuscript says 95%. For six of 42, exact binomial limits are 6.41–26.26% and 5.43–28.54% respectively. For five they are 4.81–23.42% and 3.98–25.63%. As a sensitivity test, using 41 eligible patients and the primary endpoint's 92% level reproduces both printed intervals after rounding for six and five respectively. Neither source specifies that combination for benefit. A match cannot identify the calculation.

The manuscript describes patients still receiving therapy as the denominator. Figure 3B rules out all 42 remaining at six months. The [later protocol](https://cdn.clinicaltrials.gov/large-docs/97/NCT02500797/Prot_SAP_000.pdf) §13.4 instead uses all evaluable patients. Obtain the dated analysis and assessment counts before replacing either figure. The [review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9853527/) repeats the percentages. Link to drug28-08 as one mixed-cohort issue.

## What changed across versions?

The [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/29370992/) supports review in 2015–16 and eight combination patients with grade 3 or worse anemia. Table 2 shows seven grade 3 and one grade 4. These differences from the manuscript do not establish a formal correction. PubMed links and Crossref updates yielded no correction notice.

The [expansion](https://pmc.ncbi.nlm.nih.gov/articles/PMC11440204/) adds three other diagnoses. Its clinical benefit definition requires an observation after at least six weeks. It cannot adjudicate the original landmark. Tissue analyses reuse original participants. [Supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC11440204.1/jitc-12-9-s001.pdf) Tables S6–S7 leave “Other” unnamed. No EMC-specific evidence follows from the fusion results.

The [18 comparisons](checks.csv) extend targets-28–32 and drug28-07–09. [Coverage](coverage.csv) remains partial pending the original appendices, published full version comparison and patient attribution. Registry and expansion checks address overlap and attribution only. No direct EMC conflict established. Run `python check.py` or add `../raw` to test [cached receipts](sources.json).
