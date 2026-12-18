---
id: DOC-EMC-A091-20261218
title: What does the A091401 appendix resolve?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile the original Alliance manuscript with the published responder appendix.
scope: Partial Tier 1 AI audit of the initial report. Human verification pending.
audience: [external reviewers, maintainers]
---

# What does the A091401 appendix resolve?

The [published appendix](https://ars.els-cdn.com/content/image/1-s2.0-S1470204518300068-mmc1.pdf) supports the [manuscript Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC6126546/) over the manuscript abstract for the two confirmed single-agent responses. They occurred in alveolar soft part sarcoma and nonuterine leiomyosarcoma. The [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/29370992/) omits responder histologies. This strengthens the existing targets-30 finding.

**Neither EMC assignment has an identifiable response.** One person with centrally reviewed EMC was assigned per arm. All combination patients started and had an adverse event of some kind. Whether the single-agent patient started remains unknown. Histology alone does not identify either patient's analysis set, molecular status, response, toxicity attribution or survival. Do not infer a zero response rate.

## Why check the survival tables again?

The monotherapy risk count falls by three between months 12 and 15 while cumulative censors increase by four. For combination therapy, disjoint risk and censor counts through month 12 imply a survival estimate above the reported 54.6%. A censor at a tick could be counted both just before and through that time. The [calculation](check.py) constructs an example yielding 54.56% under that convention. This is a sensitivity test. The figures lack sufficient resolution to recover exact censor dates. Retain the original rates pending event times and plotting conventions.

## What remains open?

The publisher PDF ends with accruals on numbered page 9. The manuscript points to safety material on pages 9 and 10. PMC lists a 326.6 KB PDF and a 216.5 KB Word file. The publisher PDF is 306,368 bytes. The PMC attachment URLs yielded download interstitials, the tested S3 paths returned 404, and publisher article requests yielded no final full text. The [retrieval log](sources.json) includes failed attempts. Neither the indexed abstract nor the [later protocol](https://cdn.clinicaltrials.gov/large-docs/97/NCT02500797/Prot_SAP_000.pdf) fills this gap. PubMed showed a comment and the Crossref update query returned no entries. No public correction was identified in these checks.

Reuse al29-01–10, targets-28–32 and drug28-07–09 for the earlier work, including the review's repeated six-month percentage. The separate [registry](https://clinicaltrials.gov/study/NCT02500797?tab=results) comparisons all33 and jp34 share patients and sources. For comparator context the [SARC028 full report](https://pmc.ncbi.nlm.nih.gov/articles/PMC7939029/) postdates the cited meeting abstract. Verify that version before judging the different response counts.

The [22 checks](checks.csv) and [coverage](coverage.csv) leave the report partial. Retrieve the manuscript supplements, version of record and contemporaneous analysis definitions before closure. Obtain dated assessments and a histology key before clinical interpretation. No direct EMC conflict or independent treatment evidence emerged. Run `python check.py` offline or add `../raw` with the verified cache and PyMuPDF.
