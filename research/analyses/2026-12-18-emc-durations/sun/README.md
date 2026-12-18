---
id: DOC-EMC-SUN-DURATION-20261218
title: How many responders were still taking sunitinib?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Bound treatment status and test a citation about durability in extraskeletal myxoid chondrosarcoma.
scope: Three partial reports and an earlier two-case comparator. AI only pending human review.
audience: [external reviewers, maintainers]
---

# How many responders were still taking sunitinib?

**Three to five of six** in the [2016 update](https://doi.org/10.1200/JCO.2016.34.15_suppl.11059), assuming the reported reasons for stopping are mutually exclusive and final. The indexed Results say “5 pts are currently on therapy” and report three toxicity stops. Two primary progressions and one progression after stable disease account for all three progression stops on this reading. Even if all five continuing patients had partial responses, at least one partial responder stopped for toxicity. If temporary stops enter these totals or dispositions overlap, revisit the bound. Four patients had responses restored after interruption. A restart can count towards current treatment.

[The ten earlier patients](https://pubmed.ncbi.nlm.nih.gov/24703573/) give a different bound of four to six partial responders among eight still treated. Neither bound measures change between cohorts. The update revisits the series without identifying every patient. See [checks](checks.csv) for follow-up assumptions and the limits of the RET findings.

## What the later citation means

The [2023 Discussion, p. 5, ref 13](https://pmc.ncbi.nlm.nih.gov/articles/PMC10565213/) describes “durable, partial responses to sunitinib” in EMC. Its “nearly 2 years” belongs to two CREM cases. Reference 13 points to 2014. The 2016 comparison here is external. Its “range of time on treatment: 1-54+ mos” follows the five continuing patients and could apply to those five or the entire series. Neither reading establishes the longest response. Its Conclusions mention “prolonged progression-free intervals” without individual response dates.

The [initial report, Fig. 3E and final case paragraph](https://pmc.ncbi.nlm.nih.gov/articles/PMC3534218/) supports renewed response at month seven and responsive status at eleven in case one. The second patient's size change at six and status at eight follow initial stability. The intervals between those observations are four and two months. No continuous response or case linkage follows. The 2014 abstract says “strengthening what initially observed in two cases” without specifying inclusion. Escalation after stability also differs from the 2016 description of escalation after primary progression. Neither that difference nor the [earlier Figure 2 timing](../../2026-12-15-emc-followup/italy/) identifies or rules out either patient. Keep durability qualitative and unresolved. Do not add cases across reports.

## Access and replay

[Receipts](sources.json) include archived material and additional routes. [OpenAlex](https://api.openalex.org/works/W2017271762) listed no hosted PDF. Padua and Ferrara OAI feeds exposed metadata without an accessible manuscript. Milan and Bologna returned idDoesNotExist even using identifier formats matching their Identify examples. Publisher PDF, alternative figures and attachment routes failed. Failure does not establish that attachments are absent. Crossref update queries returned zero for each DOI, a limited notice check. See [earlier CREM coverage](../../2026-12-18-emc-antigens/claims18/coverage.csv) and [2016 analysis](../../2026-12-17-emc-local/paioli/). Obtain the article, legends, attachments and original meeting text with dates of response, interruptions and progression before assigning individual durations. All three audits remain partial and human review is pending.

Run `python -B check.py` for bounds and ledger checks. Supply the archive directory as the first argument to verify digests, source phrases and all 379 OpenAlex positions.
