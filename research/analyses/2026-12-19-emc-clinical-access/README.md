---
id: DOC-EMC-CLINICAL-ACCESS-20261219
title: Which EMC denominators and versions can we verify without the full article?
kind: memo
status: live
date: 2026-12-19
last_verified: 2026-12-19
purpose: Resolve clinical access decisions and test the highest-ranked outstanding diagnostic reports against their public evidence.
scope: Packet 72 covers ten existing Tier 1 and ten Tier 2 records under amendments 4 through 8.
audience: [maintainers, external reviewers]
---

# Which EMC denominators and versions can we verify?

**Eleven access decisions, no full audits and no new Major finding.** The [record decisions](decisions.csv) separate nine live publication leads from eleven reports with no remaining specific free-copy lead after independent checks. Access decisions are dated. They leave the underlying science open and do not establish that no copy exists.

## Which findings might change a reading?

| Original claim | Source comparison | Consequence |
|---|---|---|
| [Goh et al.](https://pubmed.ncbi.nlm.nih.gov/11737310/) give marker percentages for 15 EMC tumors. | Synaptophysin at 87% and PGP 9.5 at 40% fit 13 and six of 15. S100 at 50% and EMA at 25% cannot result from rounding whole counts out of 15. Six and three of 12 would fit, for example. The usable samples per stain are unknown. | Do not reconstruct the missing counts or assume every marker used the same specimens. Seven skeletal controls, ultrastructural studies of 11 and three, and one immunoelectron examination per group have separate denominators. |
| [Kohashi et al.](https://pubmed.ncbi.nlm.nih.gov/18580682/) suggest rhabdoid features may be associated with loss of INI1. | The five diagnostic groups total 93. Four of 24 EMC tumors lost expression, of which three had rhabdoid features. The count among the other 20 is missing here. Fifteen would tie the proportions. Fewer or more would change the direction. | The observed 3/4 is valid. Enrichment and diagnostic accuracy remain unquantified. Do not reassign the four diagnoses on this evidence. |
| [Panagopoulos et al.](https://pubmed.ncbi.nlm.nih.gov/12378528/) summarize 18 molecular results, 16 abnormal karyotypes and 14 cases with genomic mapping. | The 15 plus three molecular classes and 13 plus three abnormal karyotypes describe different observations. Fourteen CHN mappings versus ten EWS mappings leave the number of matched partner mappings unspecified. | A fourth RBP56 tumor does not follow. Preserve the transcript counts. The assay crosswalk and patient independence remain unresolved. |
| [Stenman et al.](https://pubmed.ncbi.nlm.nih.gov/7635565/) report 5/7 with broad chromosome involvement. | Two of three new plus three of four historical cases give five. [A prior three-way event](https://pubmed.ncbi.nlm.nih.gov/3422040/) and [an earlier reciprocal one](https://pubmed.ncbi.nlm.nih.gov/3967207/) have different reported bands. | Keep the wider regional observation. Exact comparator identity, band reclassification and extraskeletal origin of the earlier reciprocal case remain unverified. Avoid counting the historical observations again. |
| [Labelle et al.](https://pubmed.ncbi.nlm.nih.gov/10359536/) give approximately 270-fold activity. | In the public preview of Fig 3, the dark pair reads roughly 3200/12 across a broken axis, about 267. The light pair gives roughly 140/2.5 or 56. | The first reading is compatible. Do not assign either contrast to additional conditions without legends or use reporter activity to estimate a clinical effect. |

See [the 45 checks](evidence.csv), [six binary decisions](judgments.csv), [independent comparisons](challenge.csv), [access challenges](reports.csv) and [coverage limits](coverage.csv). Numerical examples test alternative explanations. None supplies missing observations.

The independent comparison also identified a naming issue in claims of priority. [Sjögren et al.](https://pubmed.ncbi.nlm.nih.gov/10537274/) published TAF2N–TEC on 15 October 1999, before the December [RBP56–CHN report](https://pubmed.ncbi.nlm.nih.gov/10602520/). The partner names are synonyms. Withhold exclusive publication priority while retaining the observations. Issue dates do not settle discovery order.

## Clinical implications and version limits

- The [deposit](https://doi.org/10.13140/RG.2.2.12815.25769) and journal case share all five authors in order and two anatomic sites. Keep the records linked. Do not add a patient. A public deposit file or explicit version relation would permit comparison. No such file was identified in the repository metadata, indexes or archives.
- The [pazopanib notice](https://pubmed.ncbi.nlm.nih.gov/31579002/) identifies the article and e559. Its wording remains unavailable. No change to treatment results follows from a notice title. The public file listing needs resolution.
- For the [adnexal case](https://pubmed.ncbi.nlm.nih.gov/22499307/), series data support concern about local and pulmonary recurrence. An instruction to re-excise does not document the procedure. For the thoracoabdominal case, registration, publication and operation dates must stay separate.
- The [Clark report](https://pubmed.ncbi.nlm.nih.gov/8570200/) expressly says skeletal in two matching versions of the abstract. A compatible fusion cannot settle primary site. Pending eligibility for this and the earlier reciprocal case survives the access decisions.

## How to resume

The initial offline queue had 82 gaps and no actionable record with verified text. Nine earlier Tier 1 decisions already specified evidence triggers. The ten other Tier 1 reports were checked first. One closed for access. Nine retain explicit triggers including licensed releases, free-file listings and unresolved download controls. The ten highest-ranked unfinished Tier 2 reports then received independent checks. Six moved from pending to eligible, with no tier moves. The discordant screening votes for the three-way chromosome report were resolved under amendment 2. A clinical endpoint is unnecessary for eligible diagnostic research.

[Source receipts](sources.json) contain 92 distinct locations and 87 saved returns representing 70 distinct digests. Nine image previews were requested a second time to persist them as attachments. Both digests matched for each. In all, 101 requests produced no verified complete text. Two Nature PDF listings led to subscription previews, including seven distinct figure numbers across two reports. These limits differ from an unresolved affirmative free-file listing. See [prior routes](prior_routes.csv), [versions](versions.csv), [paired screens](screen_links.csv), [indexed records](records.json) and [run log](run.csv).

Five readers each examined two records per wave. A separate reader reviewed access and disputed interpretations, including the 35 routed tasks. The challenge corrected the location of an indexed publication date to W7162771947, inverted index positions 378–380. The five preceding runs averaged 0.2 net full audits. The historical 27.2 baseline covered a different mix. Attributable usage is unavailable.

Run `python -B replay.py` here, optionally adding the scratch parent directory to verify cached bytes. The unfinished count fell to 71, with 18 Tier 1 and 53 Tier 2 records. Resume at citation rank 26 and follow Tier 1 triggers if new evidence appears. No additions, exclusions, merges, reopens or new full grades.
