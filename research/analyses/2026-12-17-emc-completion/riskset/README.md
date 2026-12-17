---
id: DOC-EMC-COMPLETION-RISKSET-20261217
title: Can the six-month plateau fit two earlier withdrawals?
kind: memo
status: live
date: 2026-12-17
last_verified: 2026-12-17
purpose: Check the 2013 progression-free survival figure without fixing individual event dates.
scope: An additional challenge to the existing surgery-pfs comparison. All calculations use hypothetical orders.
audience: [external reviewers, maintainers]
---

# Can the six-month plateau fit two earlier withdrawals?

**Even if all event dates are free to move, the plotted height and the printed risk count are difficult to reconcile with two prior surgical withdrawals.** This is a consistency test under stated assumptions. It supplies no replacement estimate.

[Article](https://doi.org/10.1186/2045-3329-3-16) · [Original Figure 2](https://static-content.springer.com/esm/art%3A10.1186%2F2045-3329-3-16/MediaObjects/13569_2013_51_MOESM2_ESM.pdf) · [Earlier fixed-month test](../../2026-12-16-emc-systematic/surgery/README.md) · [Comparisons](checks.csv)

Assume 11 people start together, ordinary unweighted Kaplan–Meier estimation, no delayed entry, and five still under observation at six months. Table 2 places two starred operations at month five. Methods p 2 censor at qualifying surgery. Retain both people's earlier follow-up. Allow every other exit to be either an event or another withdrawal.

Six people have left observation. If two or more were withdrawn, at most four had an event. The lowest possible survival puts both withdrawals first, then four events among the remaining nine. That gives **5/9 or 55.6%**. Moving a withdrawal ahead of an event makes the event take a larger fraction of the remaining group. Extra withdrawals in place of events raise the minimum. Tied events in standard Kaplan–Meier give the same product as consecutive events. The enumeration allows either order at ties.

With zero withdrawals the value is 5/11 (45.5%). Only one withdrawal can fit the approximately 51.9% plateau within a generous three percentage points. Of 64 possible sequences, the closest within half a point is three events, a withdrawal, then two events (40/77). These are mathematical possibilities, not patient histories. The 50% in the text is a separate possible rounding issue.

If the printed five is just **before** month six, the bound holds on the left. An event at exactly six would make a step at least (5/9)/5 or 11.1 percentage points. The blue line stays flat across six. Censoring alone leaves its height unchanged. This closes a loophole in the earlier shifted-time challenge that used a month-six event but did not require a flat curve.

The bound can fail with a different starting group, risk row, clock, estimator or later second withdrawal. For example four still observed instead of five permit two withdrawals and a plateau near 52%. Seek aggregate counts immediately before and after each step, surgical exits and time origins. Questions of effectiveness and lung-specific change remain separate from this arithmetic.

Run `python -B check.py` for the exhaustive order test or provide the directory of files named in [sources.json](sources.json) for the independent pixel and table checks using PyMuPDF. The submitted image has tick centers at y=20 and 417 for 100 and 0%, with month six at x=437. The three-point tolerance is a sensitivity choice. A second AI reading challenged the withdrawal bound against the figure. No human verification.
