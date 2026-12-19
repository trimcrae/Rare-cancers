"""Recompute published contrasts and check saved versions if a scratch root is supplied."""
import csv
from decimal import Decimal
from hashlib import sha256
from html import unescape
from io import BytesIO
import json
from math import exp, sqrt
from pathlib import Path
import re
import subprocess
import sys
from xml.etree import ElementTree
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def surgery():
    # S2. Counts ordered surgery, no surgery. Contrast with reference in same block.
    blocks = [
        ((240, 42), [(140, 17, 1.44, .79, 2.63)]),
        ((118, 34), [(66, 5, 3.80, 1.42, 10.19), (196, 20, 2.82, 1.55, 5.13)]),
        ((203, 26), [(177, 33, .69, .40, 1.19)]),
        ((221, 29), [(47, 3, 2.06, .60, 7.03), (100, 23, .57, .31, 1.04),
                     (12, 4, .39, .12, 1.30)]),
        ((252, 8), [(99, 14, .22, .09, .55), (29, 37, .02, .01, .06)]),
        ((49, 2), [(111, 10, .45, .10, 2.15), (29, 5, .24, .04, 1.30),
                   (26, 3, .35, .06, 2.25)]),
        ((119, 10), [(224, 30, .63, .30, 1.33)]),
        ((350, 39), [(30, 20, .17, .09, .32)]),
        ((237, 30), [(143, 29, .62, .36, 1.08)]),
    ]
    n = 0
    for ((c, d), contrasts), total in zip(blocks, [439]*5 + [235, 383, 439, 439], strict=True):
        assert c + d + sum(a + b for a, b, *_ in contrasts) == total
        for a, b, *printed in contrasts:
            odds = a*d/(b*c)
            factor = exp(1.95996398454*sqrt(1/a+1/b+1/c+1/d))
            assert [round(x, 2) for x in (odds, odds/factor, odds*factor)] == printed
            n += 1
    assert n == 15


def contrasts():
    assert 791 - sum([295, 11, 29, 6, 10, 1]) == 439
    assert (252+8, 99+14, 29+37) == (260, 113, 66)
    assert 46+203+91+11 == 351 == 373-22
    assert 373+66 == 439 and 351+29 == 380
    for a, b in [
        ([231,142],[51,15]), ([66,188,119],[5,28,33]), ([199,174],[30,36]),
        ([213,48,97,15],[37,2,26,1]), ([47,109,29,23,165],[4,12,5,6,39]),
        ([120,212,41],[9,42,15]), ([345,28],[44,22]), ([22,351],[37,29]),
        ([229,144],[38,28])
    ]:
        assert (sum(a),sum(b)) == (373,66)
    assert round((439*38 - 204*56)/sqrt(204*56*235*383), 3) == .164
    assert 204+56-38 == 222 and 165+41-(373-192) == 25
    assert 192 == 185+7
    for value, df, target in [(9.40,8,.310),(3.44,6,.752)]:
        term = tail = exp(-value/2)
        for i in range(1, df//2):
            term *= value/(2*i)
            tail += term
        assert round(tail, 3) == target
    # Direction and exclusion of the null are distinct tests.
    all_lrd = [(1.76,.75,4.15),(1.72,.89,3.30)]
    operated = [(2.54,1.07,6.08),(2.32,1.16,4.61),(2.16,1.06,4.39)]
    assert all(lo < 1 < est < hi for est,lo,hi in all_lrd)
    assert all(1 < lo < est < hi for est,lo,hi in operated)
    assert [a-b for a,b in zip((96,71),(82,39))] == [14,32]
    assert [Decimal('43.8')-v for v in (71,39)] == [Decimal('-27.2'),Decimal('4.8')]
    assert (3/30,(3+3)/30,round(3/27,3)) == (.1,.2,.111)
    assert 21+9 == 30 and round(100*23/30) == 77
    assert [round(100*n/9,1) for n in (9,7,6,2)] == [100,77.8,66.7,22.2]
    assert 6+1 == 7 and 2+1+1+1 == 5
    assert round((7*8.4-2.5-15)/5,2) == 8.26
    assert round(475/9,2) == 52.78
    checks = {x['id']:x for x in rows('evidence.csv')}
    assert len(checks) == len(rows('challenge.csv')) == len(rows('evidence.csv'))
    assert all(checks[x['id']]['record'] == x['record'] for x in rows('challenge.csv'))
    assert {x['finding'] for x in rows('corrections.csv')} == {
        x['finding'] for x in rows('impact.csv') if x['grade']=='Major'
    } == {'rec37-12-31','wagner-imputed-chemotherapy'}
    for d in rows('decisions.csv'):
        k = d['record']
        assert len([x for x in rows('coverage.csv') if x['record']==k]) == 6
        assert sum(x['record']==k for x in checks.values()) == int(d['new_checks'])
    print('Verified stage counts, 15 surgery odds ratios and intervals, survival comparisons and review coverage.')


def verify(root):
    manifest = json.loads((HERE/'sources.json').read_text())
    cache = root/'emc-source-pool'/'priority1635'/'objects'
    old = {x['item']:root/x['file'] for x in rows('versions.csv')}
    for x in rows('versions.csv'):
        raw = old[x['item']].read_bytes()
        assert sha256(raw).hexdigest() == x['sha256'] and len(raw)==int(x['bytes'])
    files = {}
    for tag,x in manifest.items():
        if x['sha256']:
            raw = (cache/x['sha256']).read_bytes()
            assert sha256(raw).hexdigest()==x['sha256'] and len(raw)==x['size']
            files[tag] = raw
    assert {x['sha256'] for x in rows('references.csv')} <= {x['sha256'] for x in rows('versions.csv')}
    page = ' '.join(unescape(re.sub('<[^>]+>', ' ', files['S18'].decode())).split())
    for phrase in ['only when the analysis was conducted using MI', '1.76 (0.75–4.15)',
                   '2.54 (1.07–6.08)', '71% (58%–80%)', '39% (26%–52%)', '82% (76%–87%)', '96% (93%–98%)']:
        assert phrase in page, phrase
    with ZipFile(BytesIO(files['S53'])) as z:
        doc = ElementTree.fromstring(z.read('word/document.xml'))
    word = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    tables = [''.join(t.text or '' for t in x.iter(word+'t')) for x in doc.iter(word+'tbl')]
    assert len(tables)==4 and 'Surgical Treatment' in tables[1]
    assert '1.72 (0.89-3.30)' in tables[2]
    assert all(x in tables[3] for x in ('2.32 (1.16-4.61)','2.16 (1.06-4.39)'))
    assert files['S41'].startswith(b'%PDF')
    assert all(files[x].startswith(bytes.fromhex('ffd8ff')) for x in ('S54','S55'))
    def pdf(item):
        return ' '.join(subprocess.check_output(['pdftotext',str(old[item]),'-']).decode().split())
    brown = pdf('Brown')
    assert all(s in brown for s in ['Wagner','96%', '71%', '43.8%'])
    assert '3413225' in pdf('ct20')
    print(f'Verified {len(old)} source entries and {len(files)} new response bodies. Read raster displays visually.')


if __name__ == '__main__':
    surgery()
    contrasts()
    if len(sys.argv) > 1:
        verify(Path(sys.argv[1]))
