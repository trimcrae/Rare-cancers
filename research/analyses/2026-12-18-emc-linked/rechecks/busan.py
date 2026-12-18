"""Arithmetic from cited abstracts. Each tuple retains its own denominator."""

for pmid, counts in {
    10366145: [(40, 83), (35, 76)],
    10663634: [(1 + 1 + 6, 18)],
    8756367: [(23, 67)],
    9137194: [(13, 23), (1, 8)],
}.items():
    for events, total in counts:
        print(pmid, events, total, f"{100 * events / total:.1f}%")
