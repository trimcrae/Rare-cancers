"""Check the spirometry and imaging denominators against the rendered pages."""

# Fujita p168 Fig 4, FVC liters and percent predicted
values = [(0.76, 38.3), (1.63, 76.6), (1.60, 80.8)]
for lower, upper in [(0.5, 0.5), (0, 1)]:
    intervals = [
        (
            100 * (v - 0.01 * lower) / (p + 0.1 * upper),
            100 * (v + 0.01 * upper) / (p - 0.1 * lower),
        )
        for v, p in values
    ]
    a, b, c = intervals
    assert max(a[0], c[0]) < min(a[1], c[1])
    assert b[0] > max(a[1], c[1])
    print(intervals)
assert 100 * 1.245 / 1.635 < 76.6 < 100 * 1.255 / 1.625
# Hashimoto p116 Table 3 excluding present case. Row numbers start at one.
ct = set(range(1, 12))
mri = {1, 2, 5, 8, 9, 10, 12, 13, 14}
named = {8, 11, 12}
biopsy = {1, 2, 3, 5, 6, 7, 9, 10}
confirmed = {1, 2, 5, 9}
assert len(ct & mri) == 6 and confirmed <= ct & mri
assert not named & biopsy and len(named - {8}) == 2
