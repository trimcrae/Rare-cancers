"""Recalculate conditional bounds and verify the public packet, optionally against a local cache."""
import csv
from fractions import Fraction
import hashlib
import html
import json
from pathlib import Path
import sys
import unicodedata

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SUB = HERE.parent / '2026-12-17-emc-comparisons/subtype'


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def bounds():
    rows = {(r['feature'], r['stratum'], r['endpoint']): (int(r['events']), int(r['n']))
            for r in read(SUB / 'endpoints.csv')}
    # Same 27 people and the same two marker classifications across outcomes.
    # x counts p53-positive patients above the Ki67 cut. Enumerate feasible
    # margins without requiring local and distant events in the same people.
    possible = {}
    for x in range(5):
        pairs = {}
        for endpoint in ('DSS', 'LRFS', 'MFS'):
            assert rows['p53', '1', endpoint] == (4, 4)
            neg, n = rows['p53', '0', endpoint]
            high, nh = rows['Ki67', '> 5%', endpoint]
            low, nl = rows['Ki67', '≤ 5%', endpoint]
            assert high + low == neg + 4 and nh + nl == n + 4 == 27
            a, b = high - x, low - (4 - x)
            if not (0 <= a <= nh - x and 0 <= b <= nl - (4 - x)):
                break
            pairs[endpoint] = ((a, nh - x), (b, nl - (4 - x)))
        else:
            possible[x] = pairs
    assert list(possible) == [2, 3, 4]
    for x, p in possible.items():
        print('High Ki67 among four p53 positives', x, p)
    for e in ('DSS', 'LRFS', 'MFS'):
        gap = min(Fraction(*p[e][0]) - Fraction(*p[e][1]) for p in possible.values())
        assert gap == (Fraction(7, 60) if e == 'DSS' else Fraction(1, 40))
        print(e, 'minimum crude event difference (percentage points)', round(float(100 * gap), 2))
    assert [round(100 * (11 + 1) / n, 1) for n in (18, 15)] == [66.7, 80.0]
    assert [round(100 * 19 / n, 1) for n in (31, 19 + 7)] == [61.3, 73.1]
    pairings = [(r, ema) for r in (0, 1) for ema in (0, 1)]
    assert sum(r == ema for r, ema in pairings) == 2 and len(pairings) == 4


def verify(cache=None):
    records = {r['record']: r for r in read(HERE / 'decisions.csv')}
    checks = {r['id']: r['record'] for r in read(HERE / 'evidence.csv')}
    assert len(records) == 10 and len(checks) == 12 and set(checks.values()) == set(records)
    assert {r['id']: r['record'] for r in read(HERE / 'challenge.csv')} == checks
    for k, d in records.items():
        assert d['challenger'] and d['challenge'] and d['gap'] and d['reopen']
        assert d['decision'] == 'Access exhausted' and d['status'] in ('Partial', 'Inaccessible')
        assert list(checks.values()).count(k) == int(d['new_checks'])
        assert len({r['area'] for r in read(HERE / 'coverage.csv') if r['record'] == k}) == 6
    sources = list(json.loads((HERE / 'sources.json').read_text()).values())
    assert {r['record'] for r in sources} == set(records)
    assert len({r['url'] for r in sources}) == len(sources) == 47
    assert sum(bool(r['sha256']) for r in sources) == 39
    versions = read(HERE / 'versions.csv')
    assert len(versions) == 42
    directories = dict(urology='1217-2003', subtype='1217-1832', headneck='1217-1832',
                       breastmix='1217-1832', radiation='1218-0927', geis='1218-0805',
                       response='1218-1235', lung='1216-20')
    files = {}
    for entry in versions:
        m, item, digest = entry['manifest'], entry['item'], entry['sha256']
        if m.endswith('sources.json'):
            ref = json.loads((ROOT / m).read_text())['items'][item]
            assert (ref['url'], ref['sha256']) == (entry['url'], digest)
            area = Path(m).parent.name
            file = Path('emc-' + directories[area]) / area / 'raw' / item
        else:
            if m.endswith('.csv'):
                assert any(r['record'] == item and r['sha256'] == digest and r['url'] == entry['url']
                           for r in read(ROOT / m))
            file = Path('emc-source-pool/objects') / digest
        if cache:
            data = (cache / file).read_bytes()
            assert len(data) == int(entry['bytes']) and hashlib.sha256(data).hexdigest() == digest
            files[item] = data
            if item.startswith('MED'):
                assert any(x['id'] == item[3:] for x in json.loads(data)['resultList']['result'])
    if cache:
        for r in sources:
            if r['sha256']:
                data = (cache / 'emc-source-pool/priority1635/objects' / r['sha256']).read_bytes()
                assert len(data) == r['size'] and hashlib.sha256(data).hexdigest() == r['sha256']
        thesis = json.loads(files['thesis'])['metadata']
        names = [x['value'] for x in thesis['dc.description.collaborator']]
        assert {'Hafsa CHAHDI', 'Bouchaib CHAFRY'} <= set(names)
        abstract = thesis['dc.description.abstract'][0]['value']
        french = html.unescape(html.unescape(files['chfr'].decode()))
        for text in (french, abstract):
            normalized = ' '.join(unicodedata.normalize('NFC', text).lower().split())
            for phrase in ['jeune patiente de 18 ans', 'douleurs pelviennes depuis 5 mois',
                           'masse endopelvienne infiltrante', 'biopsie chirurgicale',
                           'exérèse chirurgicale incomplète', 'radiothérapie']:
                assert phrase in normalized, phrase
    print('10 decisions, 12 checks, 47 routes, 42 source versions.',
          'Cached bytes verified.' if cache else 'Local bytes not requested.')


if __name__ == '__main__':
    bounds()
    verify(Path(sys.argv[1]) if len(sys.argv) == 2 else None)
