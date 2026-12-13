"""Conservative consistency check against the printed landmark point estimates in the article PDFs."""

from decimal import Decimal


def rounded(s):
    d = Decimal(s)
    u = Decimal(5) * Decimal(10) ** (d.as_tuple().exponent - 1)
    return d - u, d + u


rows = [
    ("EMC all", 171, "23 38 71", "96.4 95.0 88.6", "PMC12398172 pp3,5"),
    ("EMC M+", 29, "14.5 41 79", "- - 75.8", "PMC12398172 pp3,5,6–7"),
    ("MCS all", 80, "14 31.5 63.8", "94.3 81.4 62.7", "PMC11545360 p2"),
    ("MCS M−", 57, "16 33 74", "- - 79.8", "PMC11545360 pp2,4"),
    ("MCS M+", 23, "10 18 34", "90.2 53.0 19.9", "PMC11545360 p4"),
    ("DDCS all", 132, "3.3 11 33.5", "56.1 44.8 30.4", "PMC11905765 p2"),
    ("DDCS M−", 98, "5.8 14.5 36.8", "- - 37.1", "PMC11905765 pp3,4"),
    ("DDCS M+", 34, "1 5 12", "23.4 19.5 9.7", "PMC11905765 p3"),
]
print("cohort\tn\tquantile\tmonths\tlandmark_month\tDSS_percent\tlocation")
for name, n, times, rates, refs in rows:
    for q, (u, level) in enumerate(zip(times.split(), (75, 50, 25)), 1):
        for t, s in zip((12, 24, 60), rates.split()):
            if s == "-":
                continue
            if rounded(u)[1] < t and rounded(s)[0] > level:
                print(name, n, q, u, t, s, refs, sep="\t")
