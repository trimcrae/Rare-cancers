---
id: DOC-EMC-LANDMARKS-SUNITINIB-20261216
title: Sunitinib enrollment and safety denominators
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Reconcile patient counts, planned stopping probabilities and reported events.
scope: Partial primary audit of a trial with one assessable EMC participant.
audience: [external reviewers, maintainers]
---

# Sunitinib enrollment and safety denominators

[PMID:19451429](https://pubmed.ncbi.nlm.nih.gov/19451429/) · [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC2716937/) · [registry](https://clinicaltrials.gov/study/NCT00474994?tab=results) · [16 tests](checks.csv) · [coverage](coverage.csv)

Table 1 places a person with EMC in group B. No one with EMC appears in Table 3's eleven prolonged control cases. The only partial response involved another diagnosis. The [prior comparison](../../2026-12-15-emc-linkage/george/README.md) with conference versions still leaves shorter stability and progression possible. There is no support for an individual lung or metabolic response here.

The abstract describes 53 receiving treatment. Results distinguish 53 enrolled, 52 exposed, 51 eligible and 48 assessable. Three chordomas moving to group C explain apparently short enrollment in A. Exact binomial sums reproduce the planned per-group operating characteristics assuming independent responses. The [safety table extraction](safety.csv) supports 15% for eight anemia cases among 52, conditional on those counts. Check the manuscript against final proofs before assigning the discrepancy to the journal.

The six versus seven stable patients at week 24 repeat the earlier finding. The Table 3 surgery choice may explain a boundary discrepancy. A separate paper’s rule about censoring surgical cases does not transfer to this trial. Treatment duration, disease control and time to progression remain distinct.

Run `python -B check.py` or add the [source directory](sources.json) for lxml, registry and hash checks. AI only. Obtain the stage and PET disposition tables, assess the remaining references and verify how adverse events in multiple grades were counted.
