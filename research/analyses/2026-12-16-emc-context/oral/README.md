---
id: DOC-EMC-SPAGN-TRIAL-LINKS-20261216
title: An ImmunoSarc page links to a different clinical trial
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Match two public trial records to a patient-facing description.
scope: SPAGN ImmunoSarc and MANEUVER pages, US trial records and accessible conference coverage.
audience: [external reviewers, maintainers]
---

# An ImmunoSarc page links to a different clinical trial

**All three registry links on the [SPAGN ImmunoSarc page](https://www.sarcoma-patients.org/immunosarc/) point to MANEUVER.** The Sarcoma Patient Advocacy Global Network page mentions sunitinib and nivolumab in its heading and lists sunitinib as the agent. Those drugs belong to ImmunoSarc. The study description, phase, sponsor, eligibility, study contact link and registry links belong to a trial of a different drug for a different disease.

| Public record | What matches |
|---|---|
| [ImmunoSarc, GEIS-52](https://clinicaltrials.gov/study/NCT03277924) | The title describes the broader phase I/II sarcoma study. The eligibility text includes extraskeletal myxoid chondrosarcoma (EMC). The [earlier abstract check](../../2026-12-16-emc-sequence/poster/README.md) independently documents actual enrollment in the EMC expansion. |
| [MANEUVER, ABSK021-301](https://clinicaltrials.gov/study/NCT05804045) | Abbisko's phase III study of pimicotinib in tenosynovial giant cell tumor. SPAGN has a [separate MANEUVER page](https://www.sarcoma-patients.org/maneuver-pimicotinib-absk021-tgct/) linking to this record. |

The mixed page says recruiting. The US records retrieved for ImmunoSarc and MANEUVER say completed and active without recruitment respectively, with last updates posted on 13 August 2024 and 4 May 2026. These are dated registry labels. The page contains no EMC-specific recruitment information or results. No site availability can be inferred.

**How visible is it?** The [page metadata](https://www.sarcoma-patients.org/wp-json/wp/v2/pages/4070) shows a December 2023 modification date. It may be an old page. The [site search](https://www.sarcoma-patients.org/?s=immunosarc) and [sitemap](https://www.sarcoma-patients.org/page-sitemap.xml) still link to it. Neither the [soft tissue](https://www.sarcoma-patients.org/soft-tissue-sarcoma-trials/) nor [bone](https://www.sarcoma-patients.org/bone-sarcoma-trials/) trial listing returned such a link in the downloaded HTML. Traffic and impact are unknown. Recheck the live page with a human before considering a request to correct or retire it. Keep this issue separate from any journal clarification.

## Search and checks

[Plan](plan.txt) · [Sources](sources.json). The Spanish [Oncobites summary](https://www.oncobites.tv/noticias/immunosarc-2-inmunoterapia-antiangiogenicos-condrosarcoma-mixoide) of 9 June 2025 also mentions early treatment. The remaining text required professional access. Searches for an ASCO rapid oral program, the Spanish title, the trial name at Sarcoma UK and AIOM, and the GEIS and SEOM sites did not recover the slides. Several access failures limit coverage. No additional treatment history, lung measurements or six-month counts emerged. A presentation with an untreated subgroup or six-month risk table remains the relevant missing source.

Run `python -B check.py` for the manifest or supply the raw directory to compare hashes, registry searches, HTML and links with lxml. Source snapshots are excluded. This was an AI source check.
