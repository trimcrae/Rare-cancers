---
id: DOC-EMC-IDENTITY36-20261218
title: Which publication dates belong to the Aigner paper?
kind: memo
status: live
date: 2026-12-18
last_verified: 2026-12-18
purpose: Reconcile the online and print registrations without losing either screen.
scope: Bibliographic identity only. The existing paper audit stands.
audience: [external reviewers, maintainers]
---

# One pathology report with two registrations

The [early registration](https://api.crossref.org/works/10.1038/sj.modpathol.3800036) carries identifier 3800036 and an online date of 5 December 2003. The [publisher](https://www.nature.com/articles/3800036) connects this identifier to that date and the [print DOI](https://api.crossref.org/works/10.1038/modpathol.3800036). Both records list Aigner, Oliveira and Nascimento with the same title. The [PDF](https://www.nature.com/articles/3800036.pdf) page 214 explicitly combines the advance publication date with the 2004 citation in volume 17.

The full PDF hash matches fonp in the [earlier audit](../../2026-12-17-emc-treatment/matrix/sources.json). The [coverage file](coverage.csv) carries those assessments forward with an additional identity check. Retain both screens and the original four flag groups under PMID 14657948. No changes to any tissue interpretation or additional completion. A distinct advance text, if found, would warrant a version comparison. Human verification is pending.
