---
id: DOC-EMC-PAZ-SYMPTOMS-SCREEN-20261216
title: When a symptom report belongs to a different cancer or treatment
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Distinguish trial endpoints from symptom accounts in the wider clinical literature.
scope: Targeted article screening and a check of seven candidate reports and one review table.
audience: [external reviewers, maintainers]
---

# What can we actually say about chest symptoms?

**An often relevant lung report documents extensive disease without substantial respiratory symptoms. A convincing description of symptoms improving after pazopanib concerns another cancer.** A search that finds the drug, the diagnosis and a symptom in one article can therefore give a misleading answer.

| Source | What a reader needs to check |
|---|---|
| [Paoluzzi et al., Case presentation and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC6280406/) | An EWSR1–NR4A3 tumor with extensive bilateral lung involvement, several years without significant shortness of breath or cough and worsening diarrhea at higher pazopanib doses. Local treatment also contributed. This is evidence about symptoms during the course of illness. It cannot quantify improvement from a symptomatic baseline. The paragraph describing 24 trial participants is a separate summary. |
| [Case 2 in a cardio-oncology series](https://pmc.ncbi.nlm.nih.gov/articles/PMC9830299/) | The authors describe a response to pazopanib, then progression and a switch to trabectedin. Progressive breathlessness is reported after the switch. The account cannot assign the earlier response to a lung lesion or estimate the effect of pazopanib on breathing. |
| [Metastatic chondrosarcoma, Case Report and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC5837964/) | Chest pain and shortness of breath appear before treatment. The report describes a partial response and symptom improvement. Pathology identifies **conventional chondrosarcoma**. Extraskeletal myxoid chondrosarcoma (EMC) appears in the description of the prospective trial. Exclude this case from the EMC evidence. |
| [Chiusole et al., abstract and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) | The abstract's 50% first-line clinical benefit figure corresponds to the 50% control rate in the text. A person taking second-line pazopanib had stable disease. Neither statement documents relief. Keep the [earlier denominator issues](../../2026-12-15-emc-profiling/linecheck/README.md) separate. |
| [D’Alessandro et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11816224/) | A [direct questionnaire observation for EMC](../../2026-12-15-emc-linkage/cincinnati/README.md) exists. One set of scores cannot measure change around pazopanib. |
| [Schulte et al., Table 1 footnote a](https://pmc.ncbi.nlm.nih.gov/articles/PMC8368095/) | “Myxoid chondrosarcoma” in a mixed group remains an [unresolved diagnostic label](../../2026-12-13-emc-trials/diagnosis/README.md). The table gives no individual symptom trajectory. |

The [meeting summary](https://pmc.ncbi.nlm.nih.gov/articles/PMC5568712/) and [pazopanib review, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12955024/#Tab4) concern previously counted trial data. See the [interim outcome](../early/README.md), [denominator check](../overlap/README.md) and [additional case histories](../symptoms/README.md). We did not establish a symptom-improvement numerator from these reports. A paired assessment of a specific symptom before and after the same treatment, with dates and any other interventions, would change the evidence.

## Search and verification

[Plan](plan.txt) · [Original links, query strings and SHA-256 hashes](sources.json) · [Screen](screen.csv). The screen starts from the [116 earlier candidates](../../2026-12-16-emc-sequence/pazosequence/screen.csv). Five paired queries in Europe PMC and NCBI PMC used disease, trial and drug terms with clinical benefit, symptom, quality-of-life and patient-reported terminology or percentages. Three OpenAlex searches and the citing list for the preliminary abstract added records with PMC identifiers. Deduplicating by PMC identifier gave **246 candidates**. The other sources in this packet were also sought separately, including non-PMC reports.

The four records marked limited offered only front matter or short pages. The other 242 had searchable content. These are search results, not 242 EMC studies. The screening units are paragraphs, table rows and captions in XML or HTML, and whole PDF pages. A disease cue includes the trial number and broad labels, a drug cue includes the trial number, and the endpoint cue includes percentages, symptoms and general disease control. All three appeared in a single unit in 19 articles. With a drug cue anywhere in the document, 66 articles had an endpoint cue within one unit of a disease cue. Counts overlap. Screening can miss figures, supplements, different terminology or split passages. Only selected relevant passages were evaluated in depth. The search cannot exclude other public observations and does not establish that symptoms went unmeasured.

Run `python -B check.py` to check the saved inventory. Append a directory of snapshots named by source key to verify hashes, rebuild the identifier set, repeat all text counts and check the selected passages with lxml and PyMuPDF. For `previous`, use the earlier screen.csv at the pinned revision. The article-level screen records successful source routes. Alternate delivery routes and search pages can change. AI checks await human review.
