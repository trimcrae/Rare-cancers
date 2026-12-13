---
id: DOC-EMC-RAW-DESIGN
title: Direct array stress test design
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Record known evidence and raw-array comparisons before calculating new results.
scope: GSE156344 human tissue samples only.
audience: [external reviewers, maintainers]
---

# Local design before new analyses

I reviewed the December 12 drug report and knew that the broad signed list favored the authors' responders in 116 of 130 comparisons, with 107 of 130 in the direction of fewer detected spots. I knew the previous quality checks and that file sizes differ across slides. This follow-up is retrospective. This record precedes new calculations and is not a registration.

Use all 23 FFPE tumor samples. Keep subject group labels and probe-to-gene assignments as previously recorded. Compare the original signed 193-gene broad list first. Report the broad list without GTEx lung peaks and Figure 2C for context. Use raw Agilent one-color signal and preprocessed feature intensities where present. Compare robust summaries within an array, between-array ranking as in the parent work, and quantile normalization over common noncontrol features. Separate the positive and negative arms. Check manufacturer flags, detection, background and technical controls by group. Report within-slide consistency. If possible assess whether intensity or detection explains differing behavior between the arms by matching or stratifying probes using label-free criteria. Report sensitivity to well-measured genes and to technical quality. Show contradictory results. Document any new tests added after inspection.

Focus on direction, pair counts, sample-level dependence and evidence against robustness. Do not infer drug-specific effects, clinical accuracy or generalization to EMC. Never use controls as biological genes. Do not select preprocessing by best separation.
