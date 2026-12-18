---
id: DOC-EMC-J101-20261218
title: Who entered the trastuzumab deruxtecan results?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile the difference between the clinical report and registry populations.
scope: One posted trial record, one clinical paper and one pooled exposure study.
audience: [external reviewers, maintainers]
---

# Who entered the trastuzumab deruxtecan results?

AI review on 18 December 2026. Human verification pending.

**CTG:NCT02564900** warrants Tier 1 on [posted results](https://clinicaltrials.gov/study/NCT02564900?tab=results). All seven efficacy descriptions name one participant using the spelling *extraskeletal myxoide chondrosarcoma*. This is the same trial as PMID:32213540. The analysis adds one low-HER2 gastric or GEJ case at 5.4 mg/kg. That explains the change from 22 to 23 in [targets-25](../../2026-12-17-emc-denominators/targets/checks.csv). The safety analysis pools 59 treated participants across three cancer groups. None of those totals supplies an individual response, survival time or toxicity.

Full AI review of this registry version includes its [posted protocol](https://cdn.clinicaltrials.gov/large-docs/00/NCT02564900/Prot_SAP_000.pdf). Version 12 postdates primary completion. Obtain any separate analysis plan and case-level group mapping before inferring a method change. The WHO route for secondary identifier JAPIC CTI 152978 returned 403. Other registry citations concern breast, gastric, salivary disease or earlier dose escalation. Keep the gastric arm dose discrepancy separate from the 6.4 mg/kg part 2d regimen.

**PMID:32213540** remains partial. The [manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC8292921/) gives five of 22 with at least five prior regimens, which yields 22.7%. The printed percentage fits 23. This mixed baseline issue differs from the [July 2020 correction](https://pubmed.ncbi.nlm.nih.gov/32611736/) to central IHC. Crossref lists one notice. The indexed excerpt and earlier PDF attempt remain documented in targets. Publisher HTML, legacy notice and current article PDF attempts failed. Recover the complete notice and amended Table 1 before closing. The Ex label and central 1+ bar agree with the archived 1+ count. Neither proves local HER2 results or molecular confirmation of EMC.

**PMID:33999422** surfaced in the registry references. The [exposure study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8518417/) includes J101 in its safety pool. Keep targeted review partial and eligibility pending until exclusions can be linked. Reopen on disaggregated safety results or an individual study listing.

Run `python -B check.py` for arithmetic and packet integrity. Append the private raw directory for digest, XML, registry and protocol tests with pdftotext. Images and their legends were compared visually. Receipts preserve original retrieval times for reused sources. Mixed findings remain outside direct EMC conflicts.
