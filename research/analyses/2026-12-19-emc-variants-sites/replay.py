"""Reproduce the packet's constrained counts, with optional original-source checks."""
import csv
import hashlib
from html import unescape
from itertools import product
from pathlib import Path
import json
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def rows(file):
    with file.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def text(data):
    body = re.sub(r'<(script|style).*?</\1>', '', data.decode(), flags=re.S | re.I)
    return ' '.join(unescape(re.sub('<[^>]+>', ' ', body)).split())


def scenarios():
    # One fusion per index tumor and no patient-level mapping in the abstract.
    # Index by fusion, fix the two NR4A3 calls, vary the two unknown joins.
    patients = set(range(3))
    nr4a3 = {0, 1}
    overlap = set()
    for biphasic, without_spread in product(range(3), repeat=2):
        pure = patients - {biphasic}
        spread = patients - {without_spread}
        assert pure & nr4a3 and spread & nr4a3 and pure & spread
        overlap.add(len(pure & nr4a3 & spread))
    assert overlap == {0, 1, 2}
    patterns = ['solid', 'solid', 'rhabdoid', 'biphasic', 'spindle']
    retained = [patterns[:n] + patterns[n+1:] for n in range(5)]
    assert all(len(r) == 4 and 'solid' in r for r in retained)
    assert {len(set(r)) for r in retained} == {3, 4}
    # Shi's historical review. An unavailable case is different from a negative.
    differences = [round(100 * (a / b - 26 / 66), 2) for a, b in [(6, 14), (5, 13), (5, 14)]]
    assert differences == [3.46, -0.93, -3.68]
    assert min(n for n in range(8) if (1 + n) / 20 > 13 / 67) == 3
    print('Possible triple overlaps', sorted(overlap), 'and recurrence differences in points', differences)


def verify(cache):
    files = {}
    records = {r['record'] for r in rows(HERE / 'decisions.csv')}
    checks = {r['id']: r['record'] for r in rows(HERE / 'evidence.csv')}
    assert len(records) == 6 and len(checks) == 10 and set(checks.values()) == records
    assert checks == {r['id']: r['record'] for r in rows(HERE / 'challenge.csv')}
    assert all(len({r['area'] for r in rows(HERE / 'coverage.csv') if r['record'] == k}) == 6 for k in records)
    routes = list(json.loads((HERE / 'sources.json').read_text()).values())
    assert len({r['url'] for r in routes}) == len(routes) == 33
    assert sum(bool(r['sha256']) for r in routes) == 32
    assert len(rows(HERE / 'discovery.csv')) == 15
    versions = rows(HERE / 'versions.csv')
    assert len(versions) == 31
    folders = dict(cranialaudit='1217-1702', penile='1217-1832', presentation='1218-0332', variants='1218-0458')
    for row in versions:
        item, digest, m = row['item'], row['sha256'], row['manifest']
        if m == 'emc-source-pool':
            path = Path(m) / 'objects' / digest
        else:
            ref = json.loads((ROOT / m).read_text())['items'][item]
            assert (ref['sha256'], ref['url']) == (digest, row['url'])
            folder = Path(m).parent.name
            path = Path('emc-' + folders[folder]) / folder / 'raw' / item
        if cache:
            data = (cache / path).read_bytes()
            assert hashlib.sha256(data).hexdigest() == digest and len(data) == int(row['bytes'])
            files[item] = data
            if item.startswith('MED'):
                assert any(x['id'] == item[3:] for x in json.loads(data)['resultList']['result'])
    if not cache:
        print('Verified manifests. Cached originals not requested.')
        return
    images, captions = set(), {}
    for r in routes:
        if not r['sha256']:
            assert r['status'] == '403'
            continue
        data = (cache / 'emc-source-pool/priority1635/objects' / r['sha256']).read_bytes()
        assert hashlib.sha256(data).hexdigest() == r['sha256'] and len(data) == r['size']
        if 'media.springernature' in r['url']:
            assert data.startswith(b'\x89PNG') and r['url'][6:].encode() in files['OikeDOI']
            images.add(int(re.search(r'Fig(\d+)_HTML', r['url'])[1]))
        elif '/figures/' in r['url']:
            captions[int(r['url'][-1])] = text(data)
    assert images == set(captions) == set(range(1, 7))
    assert 'popliteal vein' in captions[1] and 'internal wall' in captions[5]
    assert 'EWSR1' in captions[6] and 'break-apart signal' in captions[6]
    assert all('PFV right profunda femoris artery' in captions[i] for i in (1, 4))
    # Citation mapping is a manual reading of the cited titles and authors.
    # Verify row assignments against the two displayed tables.
    shi = text(files['table1'])
    assert '26(39.39)' in shi and '6(42.86) [ 12 , 75 , 76 , 77 , 78 , 81 ]' in shi
    assert '1(7.69) [ 76 ]' in shi
    linked = {3: 75, 4: 76, 5: 84, 6: 77, 10: 78, 11: 81, 15: 12}
    raw_rows = re.findall(rb'<tr[^>]*>.*?</tr>', files['PMC11226283'], flags=re.S)
    narayanan = [text(row) for row in raw_rows[1:19]]
    assert len(narayanan) == 18
    assert 'Sala' in narayanan[4] and 'Sorimachi' in narayanan[9]
    positive = {i for i, line in enumerate(narayanan, 1) if ', recurrence,' in line}
    reported = {12, 75, 76, 77, 78, 81}
    assert len(positive) == 6 and {linked[i] for i in positive} ^ reported == {78, 84}
    assert '14 months' in text(files['pm'])
    print('Verified 31 originals, 32 responses, six figures, six captions and both recurrence lists.')


if __name__ == '__main__':
    scenarios()
    verify(Path(sys.argv[1]) if len(sys.argv) == 2 else None)
