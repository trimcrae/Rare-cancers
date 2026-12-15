---
id: DOC-EMC-PROFILING-POSTER
title: A limit on verification of the checkpoint treatment report
kind: memo
status: live
date: 2026-12-15
last_verified: 2026-12-15
purpose: Separate conference metadata and blocked pages from measured response.
scope: A possible additional TSC-related treatment history.
audience: [external reviewers, maintainers]
---

# Can the checkpoint case verify lung response or mTOR treatment?

Leave it unresolved. The public [2025 conference record](https://doi.org/10.1016/j.annonc.2025.08.310) concerns immune treatment. The [August registry entry](../../../data/emc-clinical-registry.json) says that a sponsor abstract described a response to pembrolizumab. It gives no treatment with an mTOR inhibitor. A molecular finding alone does not identify the treatment given.

The earlier registry mentions a poster without extractable text. A visual read could resolve the missing measurement if the original becomes available. Crossref and OpenAlex verified the topic and DOI. Neither supplied an abstract or the poster. The journal endpoints returned 403. Sponsor pages including its [publication list](https://www.bostongene.com/news-and-publications/publications) returned access challenges with HTTP 202. A separate 2024 poster link did too. The affiliation and drug searches in [PubMed](sources.json) returned 13 and one records respectively. No alternate full case was identified in those results. These were targeted searches and fall short of exhaustive coverage.

Reopen with the original conference poster or an accessible published follow-up giving dates, treatment and measurements by site. Do not count a separate case from metadata alone. Run `python -B check.py` to check receipts or pass the cache folder to verify responses.
