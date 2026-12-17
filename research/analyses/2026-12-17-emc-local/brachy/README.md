---
id: DOC-EMC-LOCAL-BRACHY-20261217
title: What did the three treated sites show in Takagawa’s case?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check which metastases were treated, the dose units, the observations and later reuse.
scope: A complete AI reading of PMID 35494187 and targeted comparisons of linked reports.
audience: [external reviewers, maintainers]
---

# Three treated sites in one person

[Takagawa et al., pp 198–204](https://pmc-oa-opendata.s3.amazonaws.com/PMC9044308.1/PMC9044308.1.pdf) describe an ankle primary with an NR4A3 rearrangement and a solitary lung metastasis at diagnosis. Three months later the leg was amputated. At 16 months **after surgery** there were multiple lung metastases and a 12 cm groin node. The 12 cm measures the node. Symptoms were a concern for the future. Treatment sought to avoid complications while limiting time spent in care.

| Target of local radiation | Illustrated comparison | Last reported observation without regrowth |
|---|---|---|
| Groin node | Figs 1–2, smaller at five and eleven months | 41 months |
| Subcutaneous breast deposit | Figs 3–4, smaller six months after the second treatment occasion | 36 months |
| Subcutaneous deposit behind the knee | Figs 5–6, described as smaller at six months, baseline ultrasound and follow-up CT | 36 months |

The latter two sites appeared despite regression at the first. The authors report one person alive at writing. The [four supplementary figures](https://pmc-oa-opendata.s3.amazonaws.com/PMC9044308.1/JCB-14-46791-s001.pdf) concern the primary and excised specimen. The breast CT panels include thoracic anatomy but provide no measured lung comparison. There is no basis for a lung response, formal whole-patient response, quantified symptom benefit or superiority over external radiation. Grade 2 dermatitis followed groin treatment. No further acute toxicity or attributed late toxicity was reported.

## Two printed discrepancies

* **Dose unit.** On [p 200](https://pmc-oa-opendata.s3.amazonaws.com/PMC9044308.1/PMC9044308.1.pdf#page=3), the text puts 13.0% first in a list of four values for the groin tumor. The [publisher text](https://www.termedia.pl/High-dose-rate-interstitial-brachytherapy-as-a-suitable-option-for-metastatic-extraskeletal-myxoid-chondrosarcoma-a-case-report,54,46791,1,1.html) and [XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC9044308.1/PMC9044308.1.xml) agree. Only the last three entries are percentages in Table 1. The first is D90, the minimum dose covering 90% of the target. The table explicitly gives **13.0 Gy**. Fig 1D defines 100% as 15 Gy. At that reference 13 Gy is 86.7% and a literal 13% is 1.95 Gy. Even using the total 30 Gy would give 3.90 Gy. A percentage can express relative dose, but neither stated scale reconciles the two values. The table is the better-supported transcription. Actual delivery and accumulation across fractions require a plan record. This is a reporting discrepancy with no demonstrated treatment error.
* **Issue number.** [Reference 13 on p 204](https://pmc-oa-opendata.s3.amazonaws.com/PMC9044308.1/PMC9044308.1.pdf#page=7) lists 392. [McGrory, pp 185–190](https://pubmed.ncbi.nlm.nih.gov/11153986/) is indexed under **382**. Identifiers and pages still connect the article.

The reported modeled dose of 142 Gy is within half a unit of the simple calculation at the assumed sensitivity. It cannot establish comparative effectiveness. We found no linked public correction for Takagawa in PubMed relations or Crossref updates. These searches can miss changes.

## What traveled between papers?

PubMed, OpenAlex and OpenCitations returned the same two citing articles. The Europe PMC citing query failed. In [the arm myxofibrosarcoma report, Discussion ref 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC10354856/), the authors cite usefulness for metastatic EMC. This adds no new EMC patient. In [Remiszewski, Radiotherapy](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/), the first mention of Takagawa repeats a thigh case and lung response previously attributed to [Qiu](https://doi.org/10.1017/S1460396914000284). Only the surname and year differ over the first 508 normalized words and numbers in the two paragraphs. The second mention correctly describes the treated sites and their different clocks. The [prior passage comparison](../../2026-12-14-emc-interferon/radiation/README.md) and this replay address the same attribution. The Qiu abstract alone cannot confirm pulmonary response. Neither citing passage repeats the 13.0% discrepancy.

Going upstream, [Soyfer, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC2834957/) reports pain control in 12 of 15 cases treated for gross disease. Applying 80% to all 17 patients would change the denominator. [Tween, pp 3–5](https://pmc-oa-opendata.s3.amazonaws.com/PMC6955748.1/PMC6955748.1.pdf#page=3) gives symptom improvement percentages quoted by Takagawa but had outcome data in only 56% and 67% of the two groups. The quoted 25 schedules match Tween’s prose. Table 2 gives 11 bone and 21 soft-tissue combinations with eight shared, yielding 24 distinct pairs. Table 4 also lists 24. Table 2 counts total 132 with a footnote naming patients. The report has 105 people and 137 sites. A patient could have multiple treatments. Do not infer five excluded sites or silently replace 25. The two mixed cohorts still require subtype resolution.

For priority, the [1992 falx report](https://pubmed.ncbi.nlm.nih.gov/1513440/) describes an implant at recurrence and a [2021 table](https://pmc.ncbi.nlm.nih.gov/articles/PMC8426030/#table1) describes iodine brachytherapy. [An older chordoid sarcoma report](https://pubmed.ncbi.nlm.nih.gov/2111968/) mentions iridium. Historical labels and local retreatment leave modern diagnosis and priority for this specific metastatic technique open. The [1991 chromosome finding](https://pubmed.ncbi.nlm.nih.gov/1782363/), [1995 recurring chromosome changes](https://pubmed.ncbi.nlm.nih.gov/7635565/) and [gene fusion report](https://pubmed.ncbi.nlm.nih.gov/8634690/) also warrant separate attribution.

## Extent and verification

The [coverage](coverage.csv), [checks](checks.csv), [19 references](references.csv) and [passages](passages.csv) follow the [plan](plan.txt). The [earlier radiation-02 comparison](../../2026-12-17-emc-eribulin/radiation/checks.csv) already covers grouped refs 8–10. Keep the molecular priority issue linked to [cranium-21](../../2026-12-17-emc-eribulin/cranium/checks.csv). The [ESMO correction](https://doi.org/10.1093/annonc/mdy321) concerns authorship. Historical NCCN wording and the exact textbook passage remain unavailable. Those gaps limit individual conclusions. All six main figures, Table 1 and the sole supplement were inspected. No other report is completed by these comparisons.

Run `python -B check.py` here. Supply a local folder of the public downloads as the sole argument for hashes and content checks with lxml and PyMuPDF. [Receipts](sources.json) give public URLs, dates, checksums and failures. A successful download alone does not establish access to article text. The searches for conflicting priority evidence used PubMed historical terms, the available PMC collection and citation links. Repeat at synthesis. Independent human verification is pending. Next have a radiation specialist independently transcribe the table units and compare the two follow-up intervals with both review passages. Seek a public plan clarification and the full Qiu report.
