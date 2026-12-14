---
id: DOC-EMC-CHORDOID-SCREEN
title: Do historical terms change the trial comparison?
kind: memo
status: live
date: 2026-12-14
last_verified: 2026-12-14
purpose: Test alternate disease labels found in pediatric trials against the earlier article screen.
scope: Previously archived reports plus two external controls.
audience: [external reviewers, maintainers]
---

# Do the new terms recover a missed trial response?

**No additional assignable response was identified in the original 659 reports.** The [ARST0332 low-grade footnote and international table](../cog/README.md) are both outside the [earlier search frame](../../2026-12-13-emc-trials/survey/frame.csv). They prompted this [exploratory test](plan.txt). Both act as positive controls for detection only.

Across 944 searchable reports, 28 matched one or more patterns. There were seven matches for “chordoid,” one for the number 9231, 15 for extraskeletal or extraosseous directly before chondrosarcoma and nine for reversed or adjacent terms. These counts overlap. The [ledger](hits.csv) links every match. The one previously inaccessible record falls outside this archived set.

Four matches came from the main 659. The original flags missed two, already assessed in the [previous spelling check](../../2026-12-13-emc-validation/attachments/README.md). One mentions the diagnosis in background material. The other reports two extraskeletal chondrosarcomas without a myxoid qualifier. The other two matches are a review mentioning chordoid meningioma and a trial with [an unassigned best response](../../2026-12-13-emc-trials/unclear/README.md). The separately labeled metastatic ARST0332 report was in the main 659, but its text does not match these terms.

The 24 supplementary records were all previously flagged. Examples include [the diagnostic table](https://pmc.ncbi.nlm.nih.gov/articles/PMC9213736/) correcting one diagnosis after sequencing, a [registry coding list](https://pmc.ncbi.nlm.nih.gov/articles/PMC6903832/) and a [previously checked retrospective study](../../2026-12-13-emc-trials/retrospective/README.md). A code, a diagnosis and an individual response are distinct findings. No change to the [five-group result](../../2026-12-13-emc-validation/README.md) follows.

Run `python -B check.py` for membership and counts. With lxml, `python -B check.py ARTICLE_DIRECTORY CONTROL_DIRECTORY` checks every source hash, parses XML including tables outside the body, and reads available HTML article text. Control files are the two PMC identifiers without extensions, using the [recorded versions](../cog/sources.json). The [code](check.py) omits reference lists where recognized, checks joined and spaced text plus selected attributes and allows intervening punctuation. This does not cover text inside images, missing sections, separate supplements or all historical synonyms. Judgments are AI-assisted, pending human review.
