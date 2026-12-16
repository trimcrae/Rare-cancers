---
id: DOC-EMC-THERAPY-TABLE-20261216
title: Does the cited guideline support Ewing-type chemotherapy as standard first-line treatment for EMC?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Trace a treatment recommendation to the exact diagnosis and setting named by its source.
scope: Szkandera Table 1, its references 28 and 30, subsequent guidance and reported use in EMC.
audience: [external reviewers, maintainers]
---

# A treatment table appears to combine two different diseases

**The cited guideline does not support the first-line standard printed for extraskeletal myxoid chondrosarcoma (EMC).** It assigns the Ewing-type regimen to *mesenchymal chondrosarcoma* (MCS) around the time of surgery. Both the diagnosis and the treatment setting matter. The review also puts an actual EMC trial in the same row. Merely renaming the row could introduce a second error.

## Short source check for a human reader

| Open | Look for |
|---|---|
| [Szkandera, 2026, Table 1](https://link.springer.com/article/10.1007/s12254-026-01116-0/tables/1) | The row labeled “Myxoid extraskeletal chondrosarcoma” has “Ewing sarcoma-type chemotherapy” under “First-line standard” and sunitinib plus nivolumab under emerging therapies. No separate MCS row is shown. |
| [Same review, printed p. 213, PDF p. 3](https://link.springer.com/content/pdf/10.1007/s12254-026-01116-0.pdf) | The right column above the table names **mesenchymal** chondrosarcomas for Ewing regimens, citing reference 28. It separately reports a trial in **extraskeletal myxoid** chondrosarcoma, reference 30. The PDF and [publisher HTML](https://link.springer.com/article/10.1007/s12254-026-01116-0) agree. |
| [Reference 28, Table 2, p. iv89, PDF p. 11](https://ddd.uab.cat/pub/artpub/2018/286851/286851.pdf#page=11) · [Oxford copy](https://ora.ox.ac.uk/objects/uuid:3bbe4d67-040f-4edd-9cdf-956a9f405df6/files/mcb21ca2ebb01ab8f0521a596d229153b#page=11) | The [2018 ESMO guideline](https://doi.org/10.1093/annonc/mdy310) specifies mesenchymal chondrosarcoma for Ewing-type chemotherapy in the adjuvant or neoadjuvant context, with evidence level IV, grade C. |
| [Reference 30, ASCO abstract 11513](https://doi.org/10.1200/JCO.2025.43.16_suppl.11513) | This is a study in **advanced EMC**. It does not test Ewing chemotherapy. Its [first-line interpretation](../recheck/README.md) is a separate question. |

**Proposed clarification for independent review.** Was the Ewing-type entry intended for mesenchymal chondrosarcoma? If so, separate the two diagnoses and specify the perioperative setting. If the first-line designation was intended for EMC, identify its EMC-specific supporting guideline. No replacement treatment recommendation follows from this check.

## Why the distinction holds up

The [updated ESMO guideline, printed p. 1521](https://scholarlypublications.universiteitleiden.nl/download/1887/3274142/1?col=81522199330002711#page=3) explicitly distinguishes MCS from EMC, referring EMC to the soft tissue guidelines. The generic phrase “mesenchymal tumour” describes a broad family, not a diagnosis of MCS. The recommendations for localized MCS appear on [PDF p. 13](https://scholarlypublications.universiteitleiden.nl/download/1887/3274142/1?col=81522199330002711#page=13). [UK bone guidelines](https://pmc.ncbi.nlm.nih.gov/articles/PMC11723950/) also classify EMC as soft tissue. [UK soft tissue guidelines](https://www.nature.com/articles/s41416-024-02674-y) discuss its low chemotherapy sensitivity. A [2026 retrospective series of 35 MCS patients](https://pmc.ncbi.nlm.nih.gov/articles/PMC12919272/) describes HEY1::NCOA2 and discusses Ewing-like regimens in localized MCS. The [EMC review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) discusses NR4A3-associated disease. Results in one diagnosis cannot be assigned to the other.

## Could the regimen actually have been used for EMC?

Yes. This is the strongest reason to phrase the question narrowly.

- [Michigan, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5400622/#T1) documents one cycle of vincristine, doxorubicin and cyclophosphamide and one of ifosfamide and etoposide. The [linked history](../../2026-12-15-emc-profiling/michigan/README.md) describes progression after those two cycles. In [Marrakech, p. 1483](https://doi.org/10.36347/sjmcr.2024.v12i08.031), the authors describe VAC-IE and stability on chest scans in a [case without verified molecular confirmation](../../2026-12-14-emc-lung-growth/rescue/README.md). Neither establishes a treatment standard, and outcomes cannot be generalized.
- [Japan, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4946242/) lists prior IE in an EMC case and VDC in a different MCS case. [Ohio, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5687737/) assigns VAC/IE to a small blue round cell tumor. The EMC row is separate. The [Italian EMC report](https://pmc.ncbi.nlm.nih.gov/articles/PMC3879193/) describes ten people given an anthracycline plus ifosfamide and one given a single agent. The [pediatric case](https://doi.org/10.1177/230949901402200331) included carboplatin. [Another series](https://pmc.ncbi.nlm.nih.gov/articles/PMC6881752/) used docetaxel with cyclophosphamide. Shared drug names cannot identify a regimen.

## Decision and coverage

Prioritize independent human verification of p. 213 against both references. Recheck publisher updates before a separate factual inquiry. No linked correction surfaced in the [Crossref update query](https://api.crossref.org/works?filter=updates:10.1007/s12254-026-01116-0) or title searches. The exact PubMed query missed the review itself and is uninformative for correction status. A negative update search can miss unlinked changes. We cannot determine author intent or any consequences for patient care.

[Plan](plan.txt) · [Sources, queries, dates and hashes](sources.json). On 16 December, targeted PubMed searches for EMC and regimen components returned 43 records, a broader treatment query 61 and a recent title query 13. Guideline and MCS searches yielded 36 and 11. Two OpenAlex phrase searches returned 16 and seven. These overlapping searches generated leads. We checked the relevant sections of the sources above, including prior verified reports. Some Europe PMC queries timed out. This was a citation audit, not a comprehensive review of regimen use. It tests whether the cited sources and text justify this particular table. No claim that a regimen should never be used in an individual patient.

Run `python -B check.py` for the manifest or supply the raw directory as its argument for publisher table, typeset text, references, guidelines, source counts and case checks. An additional AI reader challenged the interpretation. No independent human review.
