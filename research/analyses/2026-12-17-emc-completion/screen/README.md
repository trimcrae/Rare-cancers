---
id: DOC-EMC-COMPLETION-SCREEN-20261217
title: Which reports need further assessment?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Reconcile paired AI readings while retaining uncertain diagnoses and disagreement.
scope: 136 registered additions, 164 original candidates and five new conference reports.
audience: [external reviewers, maintainers]
---

# Which reports need further assessment?

[Roster](roster.csv) · [Votes](votes.csv) · [Follow-up per report](decisions.csv) · [Retrieval log](sources.json)

The first 300 follow the prior handoff. Reader pairs were assigned every third report, starting with anthra and trab2, images and scans, then operative and lungcase. Four French and one German metadata records, 295 English. The language describes the screened input and can differ from the source language. Abstract text obtained for 255. Missing abstracts use the indexed title. The input digest covers these 300 texts. The prior body search expression checked 133 archived XML reports including separate table and figure objects. Report 190 illustrates a false match across distinct diagnoses.

The [2015 CTOS program](https://www.ctos.org/Portals/0/PDF/2015%20CTOS%20Final%20Program.pdf) surfaced through a reference in report 239. Images and scans separately read five new abstracts on PDF pages 129–130, 162, 163–164, 199–200 and 274–276. Keep the meeting publication separate from later reports. The earlier poster 198 already had paired readings. It receives a [full abstract audit](../posters/README.md) without another screen.

Clinical codes P, S, H, C, L, D and U denote primary, secondary, both, notice, research, other disease or context, and uncertain. Material votes Y, ? and N distinguish apparent research material, possible material and none suggested. There were 32 records with a split on one or both axes. Each has a specific route. Neither agreement nor a computer match resolves eligibility. Readers worked separately but used the same AI family. Human adjudication remains open.

Run `python -B check.py` offline or add the original screen receipt directory to reproduce metadata, vote ordering, input hashes, conference slots and text hits. Text review cannot rule out image-only evidence.
