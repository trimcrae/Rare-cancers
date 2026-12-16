---
id: DOC-EMC-SURVIVAL-SCREEN-20261216
title: Which EMC diagnoses and research materials need verification?
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Revisit disputed assignments, extend paired readings and retain clinical and laboratory leads.
scope: 270 titles with 256 available abstract fields, including 39 earlier disagreements.
audience: [maintainers, external reviewers]
---

# Which EMC diagnoses and research materials need verification?

**The initial diagnosis and the final diagnosis can differ.** In [rank 32](https://pubmed.ncbi.nlm.nih.gov/34331570/), the authors report an initial diagnosis of extraskeletal myxoid chondrosarcoma (EMC). They later found an RGAG1–BCOR fusion and describe a BCOR-rearranged sarcoma. Keep the diagnostic revision in the review. Do not attribute the seven years of tumor-free follow-up to confirmed EMC. This is an author-reported revision, with no demonstrated publication error.

## Leads that need more than an abstract

| Local rank | What to retain and what to check |
|---|---|
| [33](https://pubmed.ncbi.nlm.nih.gov/34216030/) | Both new readers classified a title without an abstract as laboratory research. PubMed links it as an erratum for [PMID 31020999](https://pubmed.ncbi.nlm.nih.gov/31020999/). The [earlier notice check](../../2026-12-16-emc-systematic/notices/README.md) already verified the replacement repository link. Keep one correction linked to its parent. |
| [36](https://pubmed.ncbi.nlm.nih.gov/30895378/) | Ten EMC labels appear among methylation comparators. Check sample provenance, repeated specimens and any linked clinical course separately. |
| [43](https://pubmed.ncbi.nlm.nih.gov/22804337/) | Retain the historical adolescent case. Check which alterations the negative translocation assay could detect. Verify the broader claim of uniform resistance to chemotherapy and radiation against evidence available at publication, then distinguish later evidence. |
| [62](https://pubmed.ncbi.nlm.nih.gov/7590695/) | The authors report four patients with metastases in a series of ten soft tissue cases and one bone case. Identify the diagnoses and metastatic cases before estimating a rate for any subset. |
| [95](https://pubmed.ncbi.nlm.nih.gov/33147323/) | The diagnostic series lists NR4A3 among several genes. The abstract gives 147 patients tested, 142 cases sequenced, 64 in-frame findings and 62 supporting the morphologic impression. The five-count gap needs a unit and disposition check. None of these numbers establishes how many had EMC. Seek the case table and supplement through an alternate source. |

Earlier article checks still take precedence over new abstract readings. At [86](https://pubmed.ncbi.nlm.nih.gov/32825119/) an experimental title can obscure human samples, at [87](https://pubmed.ncbi.nlm.nih.gov/31765367/) the secondary radiotherapy claim matters independently of registry coding, and at [97](https://pubmed.ncbi.nlm.nih.gov/18521413/) the initial myxoid label was superseded by gastrointestinal stromal tumor. See the [earlier checks](../../2026-12-16-emc-systematic/additional/README.md) and [triage](../../2026-12-16-emc-systematic/additional/triage.csv). These are retrieval decisions. No new cases, errors or independent cohorts are counted here.

## Coverage

The [roster](roster.csv) restarts at one. Join on record identifiers across screens. The [dated protocol](../../2026-12-16-emc-systematic/protocol.md) retains clinical, secondary and research work. This selection is enriched for earlier disagreements and retrieval signals. It cannot estimate error prevalence or screen sensitivity.

| Ranks | Selection in source order | Records | Abstract field available |
|---|---|---:|---:|
| 1–27 | [Additions](../../2026-12-16-emc-recurrence/additions/records.csv), keeping 24 candidates, two comments and one correction. Skip the existing alias. | 27 | 25 |
| 28–66 | Every differing pair in the first [681 PubMed decisions](../../2026-12-16-emc-systematic/screening/decisions.csv) | 39 | 38 |
| 67 | [Recovered Europe PMC record](https://europepmc.org/article/MED/34700853) missing from the PubMed return | 1 | 1 |
| 68–77 | Remaining linked records with first language code other than English | 10 | 5 |
| 78–99 | Remaining linked records marked `read` after language selection | 22 | 20 |
| 100–270 | First remaining titles matching sarcoma, chondroid, extraskelet, NR4A3 or myxoid as case-insensitive substrings | 171 | 167 |

The 204 linked readings add to [117 earlier pairs](../../2026-12-16-emc-recurrence/screen/crosswalk.csv), reaching **321 of 1,850** requested [linked records](../../2026-12-16-emc-systematic/metadata/README.md). All 24 initial signals have paired readings, including one earlier and one in the French stratum at rank 71. Of 1,529 still pending, 1,461 have abstracts in the archived PubMed returns. The 27 additions are separate. The 39 rechecks add no new records.

The ten non-English records have three French, two Chinese, two Italian, one Polish, one Japanese and one Russian language code. Five lack a returned abstract. English index titles and available abstracts cannot replace original-language review. An abstract field can be very short, as in the notice at rank 20. Ranks 1 and 14 are comments. Rank 20 links to 19 and the [earlier surgical margin table check](../../2026-12-16-emc-recurrence/additions/README.md).

## How to read the decisions

Six AI readers were assigned different pairs of [votes](votes.csv) by rank in rotation. Young and posthoc started at rank 1, imaging and radiomics at 2, apatinib and death at 3. Each pair advanced by three. Each reader received six batches of 15, with earlier and paired decisions withheld. Shared models and exposure to other parts of the review can produce common mistakes. No human adjudication has taken place.

[Decisions](decisions.csv) retains the old pair for the 39 rechecks, both current codes and both material flags in reader order. Codes P, S, H, C, U, D and L concern primary observations, secondary assertions, both, notices, uncertainty, other disease or incidental use, and laboratory work without apparent clinical observation. There were 251 matching code pairs, including 130 uncertain, 86 D and 16 L. Of 39 rechecks, 34 now agree and five still differ. Agreement alone cannot resolve eligibility.

Material flags M, ? and N mean a clear, possible or absent signal in the supplied text. There were 16 MM, 63 ?? and 172 NN pairs. The 19 code differences and 19 material differences overlap at nine records. All 29 have explicit follow-up reasons. A route is a retrieval priority. Historical and revision tags keep uncertain diagnoses apart from confirmed disease. Hybrid routes require both components. Clinical or secondary checks retain earlier leads even after two laboratory votes. Context and uncertain routes remain open. The suffix `+research` flags clear signals and `+check_material` preserves possible signals or L votes. Both streams require verification for every proposed exclusion, including paired D and NN.

The [PubMed source map](pubmed.json) links 267 retrieved identifiers to their exact archived response and public record. The [roster](roster.csv) also covers three sources outside PubMed. Subsequent full reports at [213, 235 and 260](../subsets/screening.csv) resolve title-level uncertainty and take precedence for clinical routing.

## Reproduce and continue

Run `python -B check.py` here to verify paired allocation, counts, routes and earlier membership when the sibling analyses are present. Use `python -B check.py RAW_DIRECTORY` with PyMuPDF and lxml for the [32 external receipts](sources.json), named by file key. This verifies hashes, XML requests and returns, notice links, language and abstract availability, and the digest of the actual inputs in pair order. Archive replay rechecks language selection on the whole linked return. Offline selection uses the recorded language flags. The two journal abstracts come from first-page PDF blocks and the thesis from the first repository abstract field. Full texts and reader judgments are separate from this replay.

Next, continue the remaining linked records in source order after removing previously screened identifiers. Prioritize original-language retrieval for 72–75 and 77, the mixed diagnostic series at 95, and independent verification of diagnostic revisions and all proposed exclusions. Preserve the title-only disagreements in the separate non-PubMed screen.
