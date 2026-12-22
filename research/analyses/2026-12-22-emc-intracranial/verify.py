"""Replay the public comparisons. Optionally verify the previously cached originals."""
from ast import literal_eval
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import comb, prod, isclose
from pathlib import Path
import csv
import json
import sys

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / name).open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def exact(a, b):
    """Two-sided probability ordering on fixed margins, including equal masses."""
    totals = [x + y for x, y in zip(a, b, strict=True)]
    n = sum(b)
    denominator = comb(sum(totals), n)

    def weight(v):
        return prod(comb(t, j) for t, j in zip(totals, v, strict=True))

    observed = weight(b)
    masses = [
        weight(v)
        for v in product(*(range(min(t, n) + 1) for t in totals))
        if sum(v) == n
    ]
    assert sum(masses) == denominator
    return sum(m for m in masses if m <= observed) / denominator


def pearson(a, b):
    n, m = sum(a), sum(b)
    return sum((m*x-n*y)**2 / (n*m*(x+y)) for x, y in zip(a, b, strict=True))


def checks():
    # Dulou Tables 1–2 in print order. Missing and deaths stay separate.
    previous = [(None, 'died'), (13, 'N'), (18, 'N'), (22, 'Y'), (37, 'N'),
                (None, 'died'), (20, 'Y'), (36, 'N'), (None, 'NR')]
    assert Counter(v for t, v in previous if t and 13 <= t <= 37) == {'Y': 2, 'N': 4}
    assert 10 - 3 == 7 != 5
    assert 3 * 21 + 4 == 67  # elapsed days first to last dose if on schedule
    assert 1000 * 5 * 4 / 1000 == 20 and 60 / 30 == 2
    # Drilon Table 2, ordered surgery alone then surgery and radiation.
    assert [round(100 * sum(x) / (51 + 22)) for x in [(18,9),(10,9),(23,13)]] == [37,26,49]
    z = rows("zhu.csv")
    assert len(z) == len({x['ref'] for x in z}) == 16
    assert Counter(x['reconstruction'] for x in z) == {'in':11,'early':2,'unknown':3}
    core = [x for x in z if x['reconstruction'] == 'in']
    assert Counter(x['surgery'] for x in core) == {'GTR':9,'PR':1,'STR':1}
    g = [x for x in core if x['surgery'] == 'GTR']
    assert Counter((x['initial_rt'], x['recurrence']) for x in g) == {
        ('none listed','Y'):4,('none listed','N'):1,('pre','Y'):1,('post','N'):3}
    assert {x['ref'] for x in z if x['initial_rt']=='post' and x['recurrence']=='NA'} == {'18'}
    # Conditional on surgery as origin, recurrence by month 3 and no earlier loss.
    post = sorted(int(x['follow_up'].split()[0]) for x in g if x['initial_rt']=='post')
    assert post == [12,20,36] and post[0] > 3
    assert Fraction(len(post),len(post)+1) == Fraction(3,4) > Fraction(1,2)
    # S1 via the archived extraction and a second transcription.
    tests = [r for r in rows('../2026-12-17-emc-checkpoint/cranialaudit/tests.csv') if r['table']=='S1']
    blind = rows('../2026-12-17-emc-comparisons/images/blind.csv')[-15:]
    assert len(tests) == 15
    for x, y in zip(tests, blind, strict=True):
        a, b = literal_eval(x['counts'])
        assert [a,b] == [list(map(int,y[key].split())) for key in ['n1','n2']]
        u,v = [[round(f) for f in row] for row in literal_eval(x['percentages'])]
        assert round(pearson(u,v),3) == float(y['printed']) == float(x['printed'])
        assert round(pearson(a,b),3) != float(y['printed'])
        assert isclose(exact(a,b),float(x['exact_P']),rel_tol=1e-7)
    assert sum(float(x['exact_P']) < .05 for x in tests)==4
    assert sum(float(x['exact_P']) < .05/15 for x in tests)==2
    assert sum(x['printed_P']=='<0.001' for x in tests)==10
    assert sum(float(x['exact_P']) < .001 for x in tests)==1
    t2 = [exact([7,1,9],[0,n,10-n]) for n in [8,9,7,6]]
    assert [round(x,6) for x in t2] == [.000324,.000041,.001110,.003543]
    # Myxoid S1 reference numbers, not individual identifiers.
    ct = {4,5,9,10,11,20,24,25}
    mr = {4,5,9,10,25,30,34,35,36,41,42,44,47,48}
    assert ct & mr == {4,5,9,10,25}
    assert not {9,10,24} & {4,30,35,36,42,44}
    assert len(ct|mr|{49})==18
    print('T2 exact P for 8, 9, 7, 6 high:', *(f'{p:.8f}' for p in t2))
    # Wang Table II, 12 historical cases only. Omit unavailable marker pairs.
    pairs = ['??','--','?+','-+','-+','--','--','++','+?','-+','-+','-+']
    def count():
        observed = [x for x in pairs if '?' not in x]
        return observed.count('++'),observed.count('--'),len(observed)
    assert count()==(1,3,9)
    pairs[7]='--'
    assert count()==(0,4,9)
    pairs[8]='++'
    assert count()==(1,4,10)
    ev = rows('evidence.csv')
    review = rows('challenge.csv')
    assert len(ev)==len(set(x['id'] for x in ev))==20
    assert {x['id'] for x in review} == {x['id'] for x in ev}|{'Dulou','Shi'}
    assert len(review) == len(ev) + 2 and all(x["adjudication"] for x in review)
    assert len({x["record"] for x in rows("routes.csv")}) == 17
    assert len({x["record"] for x in ev}) == 6
    assert sum(r['routed']=='Yes' for r in review)==15
    assert {r['root'] for r in rows('judgments.csv') if r['grade']=='Major'} == {
        'dulou-survival','dulou-relapses','dulou-drilon-endpoint','zhu-rt',
        'selvaraj-ifosfamide','qin-dulou-margin'}


def originals(cache):
    import re
    import fitz
    from lxml import etree, html
    from docx import Document
    items = json.loads((HERE/'sources.json').read_text())
    for item in items:
        p=cache/item['key']
        assert sha256(p.read_bytes()).hexdigest()==item['sha256']
    meta = html.parse(cache/'dul55page')
    assert meta.xpath('//meta[@name="citation_pdf_url"]/@content')==[items[0]['url']]
    pdf=fitz.open(cache/'dul55',filetype='pdf')
    assert len(pdf)==6 and pdf.embfile_count()==0
    text=[' '.join(page.get_text().split()) for page in pdf]
    assert '10.5114/ninp.2012.27176' in text[0]
    assert '60 Gy, in 30 daily fractions' in text[1]
    assert 'ten months after surgery' in text[2] and text[3].count('5 months')>=2
    assert 'Homogeneous hyperintense' in text[4]
    assert 'Three of them experienced' in text[4] and '37% of patients' in text[4]
    assert 'developed distant metas- tases within a median time of 3.3 years' in text[5]
    drilon = etree.parse(cache/'drilon')
    table = drilon.xpath('//table-wrap[@id="T2"]//tr')
    cells = [[''.join(c.itertext()) for c in tr] for tr in table]
    assert cells[3][:5] == ['Local','35% (18)','41% (9)','37% (27)','3.3']
    assert cells[4][:5] == ['Distant','20% (10)','41% (9)','26% (19)','3.2']
    def body(key):
        return ' '.join(''.join(etree.parse(cache/key).xpath('//body')[0].itertext()).split())
    assert 'total removal of the tumor with functionally safe wide excision' in body('qin')
    assert 'temozolomide after resection' in body('qin') and 'more than 20 months' in body('qin')
    assert 'ifosfamide and temozolomide was administered in two patients' in body('selvaraj')
    assert 'Four of the 9 patients who underwent GTR also underwent postoperative RT' in body('zhu')
    assert '25% (n = 1, 1/4), and the PFS was 36 mo' in body('zhu')
    s=etree.parse(cache/'zhu')
    for tr,r in zip(s.xpath('//table-wrap')[0].xpath('.//tr')[1:],rows('zhu.csv'),strict=True):
        cells=[' '.join(''.join(c.itertext()).split()) for c in tr]
        assert cells[8].startswith(r['surgery'])
        assert cells[9]==r['recurrence'] and cells[-1]==r['follow_up']
        if r['ref']!='index':
            assert '['+r['ref']+']' in cells[0]
    d=Document(cache/'shi-s1')
    refs={}
    for j,tr in enumerate(d.tables[0].rows[1:],1):
        ids=set()
        for a,b in re.findall(r'(\d+)(?:-(\d+))?',tr.cells[5].text.partition('[')[2]):
            ids.update(range(int(a),int(b or a)+1))
        refs[j]=ids
    assert set.union(*(refs[i] for i in range(1,11)))=={4,5,9,10,11,20,24,25}
    assert set.union(*(refs[i] for i in range(12,24)))=={4,5,9,10,25,30,34,35,36,41,42,44,47,48}
    assert refs[17]=={36,44} and refs[30]=={25} and refs[30]<=refs[16]&refs[28]
    assert refs[9]=={9,10,24} and refs[22]=={4,30,35,36,42,44}
    print('Source hashes, article, treatment rows and S1 citation sets verified.')


if __name__=='__main__':
    checks()
    if len(sys.argv)>1:
        originals(Path(sys.argv[1]))
