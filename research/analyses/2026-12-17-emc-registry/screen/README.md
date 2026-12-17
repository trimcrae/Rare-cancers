---
id: DOC-EMC-REGISTRY-SCREEN-20261217
title: What remains after paired screening?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Keep clinical and material judgments separate and expose disagreements.
scope: 37 earlier additions, 196 original records and 66 new leads. Human screening and eligibility decisions remain separate.
audience: [external reviewers, maintainers]
---

# What remains after paired screening?

[Roster](roster.csv) · [Votes](votes.csv) · [Actions](decisions.csv) · [Previous disagreements](prior_splits.csv) · [Receipts](sources.json)

The first 233 records exhaust both prior queues in [the handoff](../../2026-12-17-emc-completion/handoff.txt). Two readers assessed every third entry, starting with jseries and ankle, then italian and chugh, then lungmass and joint. Joint and chugh separately assessed the 66 new records after discovery. Readers used the same family of AI systems and were instructed to work without seeing one another's votes. The second round included records discovered by the readers themselves. Neither round is independent human screening.

P means a possible primary human observation, S a secondary statement, H both, L research material, C a correction, D another disease or no clear lead, U uncertain. Separate votes on research material are Y for likely, ? for possible and N for no suggestion. We routed all 19 disagreements on either axis individually. Abstracts or study summaries were available for 267, with 32 title screens. Language fields describe metadata including translations and OpenAlex assignments. German titles can have English metadata. Preserve versions. For rank 13 OpenAlex returned the later osteosarcoma paper, so Crossref supplied the original preprint text.

The body check scans 171 archived XML files and their separate table and figure objects. [Two eribulin records](../eribulin/README.md) demonstrate why a positive body hit and a seemingly negative report can belong to the same eligible study. [Diagnostic and other-disease checks](../edges/README.md) revisit terminology and trial dispositions. Among 32 earlier split votes, three had existing decisions. We reassessed the available XML of 13 including two with different uses of chondrosarcoma. Retain all earlier decisions and the 29 still-open routes. A failed label search never establishes ineligibility.

Run `python -B check.py` or add a directory of receipts to check texts, vote alignment and body hits. Check the Korean foot report, WHO chapter, French research theses and historical tumors first. Confirm diagnostic status and translated terms against originals.
