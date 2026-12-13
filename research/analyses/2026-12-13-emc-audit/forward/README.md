---
id: DOC-EMC-CHIUSOLE-FORWARD
title: Did later papers repeat the 46.1% second-line disease control rate?
kind: memo
status: live
date: 2026-12-13
last_verified: 2026-12-13
purpose: Assess how widely a specific numerical claim has been repeated in papers citing Chiusole and colleagues.
scope: Direct citations indexed by three services, with article and abstract searches kept separate.
audience: [external reviewers, maintainers]
---

# Did later papers repeat the 46.1% second-line disease control rate?

**No clear repetition appeared in 15 searchable articles.** Another 11 papers yielded abstracts only. Their main text remains unchecked. One citation record could not be identified. This limits the case for a widespread correction. The [original paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7308468/) still warrants clarification before anyone uses the number to estimate how often chemotherapy controlled extraskeletal myxoid chondrosarcoma after an earlier treatment.

## What the close matches mean

- A [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12504171/) cites Chiusole for **first-line** disease control of 50% overall and approximately 60% in its discussion of predominantly anthracycline therapy. It also gives a general chemotherapy range of roughly 40–60% with several citations. These passages leave open possible indirect influence. Neither attributes a specific second-line rate to Chiusole.
- The two 46% matches in [Wąż and colleagues](https://doi.org/10.5603/ocp.108816) both concern heart function. The wording about second-line treatment in that article and [another review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7563993/) does not reproduce the rate.
- A useful next check would be the missing [GEIS clinical review](https://doi.org/10.1016/j.ctrv.2021.102260) and [trabectedin series](https://doi.org/10.1007/s12325-022-02051-2). Abstracts seldom include detailed citations. All 11 missing bodies are listed in [access.csv](access.csv) with the access results observed here. A blocked download can still be available elsewhere.

## How the screen worked

On 13 December 2026 the [OpenAlex query](https://api.openalex.org/works?filter=cites:W3034607111&per_page=150) returned 26 works. All 18 [Europe PMC results](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/32612944/citations?format=json&pageSize=1000) matched by PMID. Of 23 [Semantic Scholar records](https://api.semanticscholar.org/graph/v1/paper/DOI:10.3389/fonc.2020.00828/citations?fields=title,externalIds&limit=200), 21 matched by DOI. A second entry for row 20 matched by title after removing “BRIEF REPORT” and normalizing an apostrophe. Both IDs remain in that row, separated by a vertical bar. The entry titled only “World Journal of Clinical Cases” remains unresolved. Indexes can miss or misassign citations.

The [screen](screen.csv) includes every record. Ten article XML files supplied abstracts and bodies, one HTML file supplied the article element, and four PDFs supplied machine-readable text. Nine further abstracts came from Europe PMC and two from Crossref. The [sources](sources.json) include retrieval times, URLs and SHA-256 hashes keyed to the source column. Blank counts indicate unavailable text. Row 18 retains the OpenAlex DOI as returned, with a repeated prefix. The [matching publisher PDF](https://sistemas.uft.edu.br/periodicos/index.php/patologia/article/download/15028/21227) prints 10.20873/uft.2446-6492.2023v10n1p77.

The [script](sweep.py) counts 46% and decimals beginning with 46.1 or 46.2, including comma notation, selected forms of six of 13, second-line wording and disease-control terms. Six of 13 is a search clue only. The original paper yielded three 46.1% matches in its abstract, results and Table 3. I checked the resulting passages for treatment line and meaning. This targeted search can miss paraphrases, text in figures or supplements, unusual formatting, translations and citations beyond the first generation. It cannot establish how clinicians used the result.

## Replay

Run `python sweep.py` for offline checks of the saved counts. For passage review, run `python sweep.py --cache /tmp/chiusole-text --fetch --show`. Add `--indexes` to repeat the three index queries and verify the original membership. Omit `--fetch` to reuse a local cache. Full replay used Python 3, lxml 6.1.1 and Poppler pdftotext 25.03.0. The script reports changed hashes and checks the extracted counts against the saved snapshot. Live services can change, limit requests or block downloads. No source article text is bundled.
