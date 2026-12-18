---
id: DOC-EMC-DOSEVISIT-20261218
title: Which radiation outcomes apply to EMC?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Separate treatment observations from mixed and experimental results.
scope: Two radiation reports with previous partial checks.
audience: [maintainers, external reviewers]
---

# Which radiation outcomes apply to EMC?

**Keep both audits partial.** AI review under [amendment 3](../../2026-12-16-emc-systematic/protocol.md). Human review remains pending. The [checks](checks.csv) extend earlier work. No new patients or correction notices are inferred.

## Primary treatment in metastatic sarcoma

[The clinical report](https://pmc.ncbi.nlm.nih.gov/articles/PMC13158947/) documents two patients with extraskeletal myxoid chondrosarcoma (EMC) among 19 selected patients. Both received 40.05 Gy in 15 fractions and surgery. No separate EMC benefit, safety estimate or molecular verification follows. Keep the [prior comparisons](../../2026-12-17-emc-treatment/compare/README.md), including the size conflict and uncertain systemic treatment denominator, and [earlier coverage](../../2026-12-17-emc-intervals/radiation/coverage.csv).

The pediatric comparison includes patients resected upfront. [ARST0332 Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6946838/) gives 35.5% five-year survival across metastatic participants and 33.1% in the metastatic R2 or unresected subgroup. The trial required age below 30. Neither estimate validates the treatment effect of the adult regimen.

Recover the manuscript appendix or final OS and PFS regression tables to check histology coding, reference groups, intervals and null results. The public XML names the attachment. A preparation page and failed requests do not establish absence.

## Nanoparticle experiments

[The model report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9793741/) supports review of a clinical rationale. Its survival curves concern mice. The HEMC-SS label remains uncertain and SW1353 is a separate comparator. Retain the [prior identity, survival, transcript, staining and downstream checks](../../2026-12-16-emc-safety/culture/README.md). Neither donor history nor a proposed clinical trial demonstrates human treatment response.

Figure 1 labels a depth sequence as concentrations. Figure 5 leaves the saline control route unclear. The two routes also used different amounts of gadolinium. Confirm the original image metadata and arm records. Retrieve publisher file 390056.docx for organ values and uncertainty in Tables S1–S2 before reconsidering full coverage.

[Plan](plan.txt) · [Coverage and gaps](coverage.csv) · [Source receipts](sources.json). Run `python -B check.py` for structure and arithmetic. Append a raw directory for receipt verification and selected XML checks. Visual estimates are approximate.
