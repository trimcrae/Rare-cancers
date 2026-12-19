"""Offline sensitivity checks. Optionally validate the versioned local cache of public sources."""
from fractions import Fraction
import csv
import hashlib
from html import unescape
from itertools import combinations
import json
from math import comb, erfc, log, sqrt
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def pvalues(a, n, b, m):
    """Uncorrected likelihood ratio, 1 df. Two-sided probability-ordered Fisher."""
    total = a + b
    ratio = 0
    for y, k in [(a, n), (b, m)]:
        for observed, weight in [(y, total), (k - y, n + m - total)]:
            if observed:
                ratio += 2 * observed * log(observed * (n + m) / (k * weight))
    weights = {x: comb(n, x) * comb(m, total - x)
               for x in range(max(0, total - m), min(total, n) + 1)}
    assert sum(weights.values()) == comb(n + m, total)
    return erfc(sqrt(ratio / 2)), sum(t for t in weights.values() if t <= weights[a]) / sum(weights.values())


def imaging():
    for counts, expected in [((4, 6, 6, 28), (.034706, .047749)),
                             ((3, 4, 6, 28), (.035330, .057230))]:
        p = pvalues(*counts)
        print('Illustrative counts, likelihood ratio P and Fisher P', counts, p)
        assert tuple(round(x, 6) for x in p) == expected and round(p[0], 3) == .035
    # Ashburner Table 2. Assume all ten appear among the 34 with contrast.
    nodal, lungs_before, lungs_after = {1, 2, 3, 4}, {5, 6, 7}, {3, 4, 8, 9, 10}
    baseline = nodal | lungs_before
    first = lungs_after - baseline
    assert first == {8, 9, 10} and len(baseline) == 7
    options = set()
    for four in combinations(range(1, 11), 4):
        solid = set(four)
        if len(nodal - solid) < 2:  # allow the sparse and mixed nodal examples
            continue
        left = (len(first & solid), 6 - len(baseline & solid))
        right = (len(first - solid), 28 - len(baseline - solid))
        assert left[1] + right[1] == 27
        options.add((left, right))
    assert sorted(options) == [((0, 2), (3, 25)), ((1, 3), (2, 24)),
                               ((2, 4), (1, 23)), ((3, 5), (0, 22))]
    print('First recorded postoperative spread if all 27 were operated', sorted(options))

    # Kandoussi Table 1. Fourteen people with metastases, fourteen without,
    # all with follow-up. Assume the six persistent cases are in the first group.
    tables = set()
    for deaths in range(9):
        yes = (8 - deaths, 6, deaths)
        no = (6 + deaths, 0, 8 - deaths)
        assert sum(yes) == sum(no) == 14
        assert tuple(a + b for a, b in zip(yes, no)) == (14, 6, 8)
        tables.add(yes[2])
    assert tables == set(range(9))
    assert {10 - 1 - int(case11) for case11 in (False, True)} == {8, 9}


def pathology():
    # Qin. Arbitrary labels for 16 positions. Symmetry permits fixing the
    # followed and local-event sets. No patient-level assignments inferred.
    all_cases = set(range(16))
    followed = set(range(14))
    local = set(range(7))
    joint, proportions = set(), {1: set(), 2: set()}
    for absent in (1, 2):
        for complement in combinations(all_cases, absent):
            group = all_cases - set(complement)
            for n_overlap in range(3):
                distant = set(range(n_overlap)) | set(range(7, 9 - n_overlap))
                assert len(distant) == 2 and distant <= followed
                proportions[absent].add(tuple(Fraction(len(endpoint & group), len(followed & group))
                                              for endpoint in (local, distant)))
            if absent == 2:
                for nonpositive in all_cases:
                    joint.add(len(local & (group - {nonpositive})))
    for omitted, expected in [(1, [(Fraction(6, 13), Fraction(7, 13)), (Fraction(1, 13), Fraction(2, 13))]),
                              (2, [(Fraction(5, 12), Fraction(7, 12)), (0, Fraction(2, 12))])]:
        spans = [(min(col), max(col)) for col in zip(*proportions[omitted])]
        assert spans == expected
        print('Group size', 16 - omitted, 'local and distant ranges', spans)
    assert min(joint) == 4


def table(data):
    data = re.search(rb'<table[^>]*>(.*?)</table>', data, re.S).group(1)
    return [[' '.join(unescape(re.sub('<[^>]+>', ' ', cell.decode())).split())
             for cell in re.findall(rb'<t[dh][^>]*>(.*?)</t[dh]>', line, re.S)]
            for line in re.findall(rb'<tr[^>]*>(.*?)</tr>', data, re.S)]


def sources(cache):
    versions = rows(HERE / 'versions.csv')
    routes = list(json.loads((HERE / 'sources.json').read_text()).values())
    records = {r['record'] for r in rows(HERE / 'decisions.csv')}
    assert len(records) == 6 and {r['record'] for r in routes} == records
    assert len(versions) == 39 and len(routes) == len({r['url'] for r in routes}) == 45
    assert sum(bool(r['sha256']) for r in routes) == 42
    evidence = {r['id']: r['record'] for r in rows(HERE / 'evidence.csv')}
    assert len(evidence) == 9 and set(evidence.values()) == records
    assert evidence == {r['id']: r['record'] for r in rows(HERE / 'challenge.csv')}
    assert all(len({r['area'] for r in rows(HERE / 'coverage.csv') if r['record'] == k}) == 6 for k in records)
    files = {}
    for r in versions:
        item, digest, m = r['item'], r['sha256'], r['manifest']
        if m == 'emc-source-pool':
            path = Path(m) / 'objects' / digest
        else:
            source = json.loads((ROOT / m).read_text())['items'][item]
            assert (source['sha256'], source['url']) == (digest, r['url'])
            area = Path(m).parent.name
            when = dict(morphology='1659', thorax='1659', cases='0927', outcomes='1400', presentation='0332')[area]
            path = Path('emc-1218-' + when) / area / 'raw' / item
        if cache:
            data = (cache / path).read_bytes()
            assert len(data) == int(r['bytes']) and hashlib.sha256(data).hexdigest() == digest
            if item.startswith('MED'):
                assert any(x['id'] == item[3:] for x in json.loads(data)['resultList']['result'])
            files[item] = data
    if not cache:
        print('Packet manifests verified. Optional cached bytes not requested.')
        return
    for r in routes:
        digest = r['sha256']
        if digest:
            data = (cache / 'emc-source-pool/priority1635/objects' / digest).read_bytes()
            assert hashlib.sha256(data).hexdigest() == digest and len(data) == r['size']
            if '/metadata/sim_acta-' in r['url']:
                issue = json.loads(data)
                assert issue['metadata']['access-restricted-item'] == 'true'
                for suffix in ('.pdf', '_djvu.txt', '_jp2.zip'):
                    assert any(t['name'].endswith(suffix) and t['private'] == 'true' for t in issue['files'])
    toronto = table(files['243sitetables2'])[2:]
    groups = [{i for i, row in enumerate(toronto, 1) if row[j].startswith('+')} for j in (1, 2, 3)]
    assert groups == [{1, 2, 3, 4}, {5, 6, 7}, {3, 4, 8, 9, 10}]
    contrast = str(table(files['243sitetables3']))
    assert all(t in contrast for t in ('6/34', '28/34', '0.035'))
    boston = table(files['240sitetables1'])[1:]
    assert len(boston) == 30 and [int(row[0]) for row in boston if row[-1].startswith('NA')] == [4, 11]
    assert sum(row[-2] == 'Yes' for row in boston) == sum(row[-2] == 'Yes' and row[-1].isdigit() for row in boston) == 14
    assert [int(row[0]) for row in boston if row[3] == 'Abdomen'] == [4, 5]
    assert any(row[0] == 'Local invasion' and row[1:] == ['7', '2', 'NA 2', '0', '1']
               for row in table(files['240sitetables2']))
    assert all(t in unescape(files['nc41644428'].decode()) for t in ('15/16', '7/14', '2/14', '14例获得随访'))
    assert all(t in files['3preview'] for t in (b'28 months after', b'12 months after'))
    assert 'Progress/29 m' in ' '.join(re.sub('<[^>]*>', ' ', files['3jiangweb'].decode()).split())
    assert json.loads(files['cr1'])['message']['page'] == 'S1732-S1733'
    print('Verified 39 versions, 42 cached responses and selected original cells and passages.')


if __name__ == '__main__':
    imaging()
    pathology()
    sources(Path(sys.argv[1]) if len(sys.argv) == 2 else None)
