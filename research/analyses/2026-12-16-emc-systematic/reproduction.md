---
id: DOC-EMC-SYSTEMATIC-REPLAY-20261216
title: How to verify the EMC correction catalogue
kind: memo
status: live
date: 2026-12-16
last_verified: 2026-12-16
purpose: Explain evidence provenance, inventory keys, replay coverage and current limitations.
scope: First inventory snapshot and targeted checks of the systematic review.
audience: [maintainers, external reviewers]
---

# How to verify the EMC correction catalogue

Start at the [clinical findings](README.md) and [protocol](protocol.md). This is an evidence checkpoint, with all original votes and dates preserved. It does not contain a submitted manuscript.

## Follow a finding

In [evidence.csv](evidence.csv) the **id** is a specific test, **report** the publication tested, **locator** the relevant page or table and **source** a link to the publication. The section folder has the analysis, input receipts, additional sources, calculations and limitations. Compare the **reported** claim against the **test**, then assess whether **reader_guidance** is justified. The **status** vocabulary is defined in the protocol. A public correction need not affect any clinical finding. The **root** field links checks within an issue. Merging related findings across publications remains a review task.

The **stream** describes what was checked. Separate primary observations from secondary statements, downstream use and pooled results where EMC cannot be isolated. **Context** distinguishes notices, uncertain eligibility and index representation from the original clinical report. A conflict as printed means that the specified statements disagree. It does not identify a unique replacement value, investigator intent or harm to a patient. The table purposefully contains multiple tests of the same report, further study reports found outside the initial search, and tests that passed.

## Reconstruct the inventory

[Inventory](inventory.csv) data rows are in stable first-source order. For each row, the letters in **rows** point to one-based data rows excluding headers in these four files.

| Key | Input | Rows |
|---|---|---:|
| A | [PubMed, PMC and Europe PMC](search/records.csv) | 4,191 |
| B | [OpenAlex and Crossref](supplement/candidates.csv) | 1,301 |
| C | [Earlier discovery and mixed-trial leads](historical.csv) | 3,087 |
| D | [Issue-driven forward search](downstream/roster.csv) | 46 |

C is an additional discovery route. [Historical extraction](historical.py) reads [September discovery](../../literature/emc-census-2026-09-12/manifest.json), spelling variants, 300 historical title matches, 19 additional records, the [945-record trial frame](../2026-12-13-emc-trials/survey/frame.csv) and [34 report or registration leads](../2026-12-13-emc-validation/outcomes.csv). Among those 34, six are present in the direct PubMed arm and 31 in A or B together. The earlier frame supplies the eribulin report and the validation and manual lists supply two registry leads. This is a coverage check on known leads. It cannot measure overall sensitivity.

[Clustering](inventory.py) uses identical PMIDs, PMCIDs, lowercased DOIs and OpenAlex IDs, or a source key without those IDs. Shared identifiers connect records transitively. Titles alone never merge papers. The [three disputed older identifiers](identity/README.md) and [neck case](notices/README.md) have separate verification. The erroneous archived identifier for the thyroid case is preserved in C, with an explicit override in the reconciliation. Other unrecognized duplicates and false links may remain. Title and year are display metadata from the first available source. The **screen** column preserves only the first PubMed arm. Consult [title-only decisions](screening/titles.csv), [additional metadata](metadata/README.md), [exclusion review](safeguard/README.md) and [full-text locations](bodies/README.md) separately. Never infer final inclusion from a code. Retain a separate crosswalk for updates, subsequent notices and articles found while checking selected reports.

## Run the checks

Use Python 3.12 without optimization. From this directory run

```sh
python -B replay.py
python -B replay.py /path/to/external/archive
```

The first command needs no network. It compares the tables, reconstructs groups, reconciles readings and runs quantitative checks. In a full checkout it also rebuilds C. A stand-alone copy reuses the included extract. The second command adds archive hashes, re-extraction and figure and table tests, including independent statistical checks. It expects folders such as `search/raw`, `surgicalseries/raw` and `biomarkers/raw` below the given path. See the individual source manifests for filenames and exact versions. Archive mode uses Poppler's pdftotext plus NumPy, SciPy, lxml, Pillow, PyMuPDF, openpyxl and python-docx. These commands never contact authors or retrieve new data.

Only derived tables, article metadata, links and checks are distributed here. Original article files and abstracts stay outside the repository. Requests can fail or return changed versions. Preserve hashes and compare any updated evidence before replacing an interpretation. Passing tests verify recorded inputs and stated computations. They cannot verify the unreported analysis dataset or replace clinical and statistical judgment.

## Readable exports

For the illustrated three-page research brief, install ReportLab and DejaVu fonts and run `python -B brief.py /path/to/brief.pdf`. It uses the derived checks and location counts. For the sortable catalogue and verification worksheet, install XlsxWriter and run `python -B workbook.py /path/to/checks.xlsx`. Both paths should be new, outside the repository. Keep subsequent reviewer identities and private deliberations outside public research files.

Additional [PubMed and Crossref metadata receipts](identifiers/sources.json) verify linked titles and DOI aliases used in the screening, identity and notice checks. An alias can return a different canonical DOI. These lookups establish identity only.
