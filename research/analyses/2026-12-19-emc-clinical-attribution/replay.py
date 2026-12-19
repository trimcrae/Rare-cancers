"""Run the denominator checks alone, or also verify saved sources with a scratch root."""
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import re
import subprocess
import sys
from html import unescape

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def exact(x, n):
    """Invert the two binomial tails, handling zero successes explicitly."""
    def limit(k, target):
        if k < 0:
            return 0
        if k == n:
            return 100
        lo, hi = 0.0, 1.0
        for _ in range(65):
            p = (hi + lo) / 2
            cdf = sum(math.comb(n, j) * p**j * (1-p)**(n-j) for j in range(k+1))
            if cdf > target:
                lo = p
            else:
                hi = p
        return round(50 * (lo + hi), 1)
    return limit(x-1, .975), limit(x, .025)


def compare():
    # Table 4 arms in display order, then pooled. All participants stay in ORR.
    groups = [(1,3,5,8,1), (0,0,3,3,0), (1,4,10,8,1), (0,0,6,4,2)]
    assert tuple(map(sum, zip(*groups))) == (2,7,24,23,4)
    den = [sum(g) for g in groups] + [60]
    assert den == [18,6,24,12,60] and 52 + 3 + 5 == 60
    responders = [sum(g[:2]) for g in groups] + [9]
    durable = [5,3,8,2,18]
    assert sum(durable[:4]) == durable[-1]
    assert [exact(x,n) for x,n in zip(responders,den)] == [
        (6.4,47.6),(0,45.9),(7.1,42.2),(0,26.5),(7.1,26.6)]
    assert [exact(x,n) for x,n in zip(durable,den)] == [
        (9.7,53.5),(11.8,88.2),(15.6,55.3),(2.1,48.4),(18.8,43.2)]
    assert 12+48 == 60 and 9+26+3 == 38
    assert 16+6+24+12 == 58 and 5+1+15+9 == 30 and 3+1+7+4 == 15
    assert 17 - sum([1,1,1,3,2,1,1]) == 7
    assert (round(100/6,1), round(100/60,2)) == (16.7,1.67)
    assert 1+14*4 == 57 < 59 and 84.3*7/30.4375 < 22 < 23.5
    assert 18*2 == 36 and 68 < 5.75*12 <= 69 < 5.85*12
    assert round(100*(2200-122-269)/(2200-122),2) == 87.05
    evidence, decisions = rows('evidence.csv'), rows('decisions.csv')
    assert len(evidence) == 12 and len(decisions) == 7
    assert {r['id'] for r in evidence} == {r['id'] for r in rows('challenge.csv')}
    for d in decisions:
        assert int(d['new_checks']) == sum(r['record']==d['record'] for r in evidence)
    major = [r for r in rows('impact.csv') if r['grade']=='Major']
    assert len(major) == 1 and major[0]['finding']=='cemiplimab-emc-dose'
    pair = [r for r in evidence if r['id'] in major[0]['support'].split('|')]
    assert {r['record'] for r in pair} == {'PMID:29158368','PMID:31796520'}
    assert sum(d['decision']=='Access exhausted' for d in decisions) == 3
    assert len(rows('coverage.csv')) == 6*len(decisions)
    print('Verified denominators, ten exact intervals, challenge coverage and shared finding.')


def originals(scratch):
    import openpyxl
    versions, data = rows('versions.csv'), {}
    for r in versions:
        path = scratch / r['file']
        b = path.read_bytes()
        assert len(b) == int(r['bytes']) and hashlib.sha256(b).hexdigest()==r['sha256']
        if r['manifest'] != 'emc-source-pool':
            old = json.loads((HERE.parents[2]/r['manifest']).read_text())['items'][r['item']]
            assert (old['url'],old['sha256']) == (r['url'],r['sha256'])
        else:
            assert r['item'][3:] in [x['id'] for x in json.loads(b)['resultList']['result']]
        data[r['item']] = path
    routes = list(json.loads((HERE/'sources.json').read_text()).values())
    assert len({r['url'] for r in routes}) == len(routes) == 23
    for r in routes:
        if not r['sha256']:
            assert r['status'] in ('404','URLError')
            continue
        b = (scratch/'emc-source-pool/priority1635/objects'/r['sha256']).read_bytes()
        assert len(b)==r['size'] and hashlib.sha256(b).hexdigest()==r['sha256']
        if r['record']=='PMID:31796520' and r['format']=='HTML' and r['size']>300000:
            html = re.sub(r'<(script|style).*?</\1>', '', b.decode(), flags=re.S|re.I)
            article = ' '.join(unescape(re.sub('<[^>]+>', ' ', html)).split())
            assert '10.1158/1078-0432.CCR-19-2609'.lower() in html.lower()
    assert 'no intrapatient dose escalation was permitted' in article
    assert '10 mg/kg every 2 weeks. The latter patient, with extraskeletal myxoid' in article
    assert 'five doses of cemiplimab (previously published as a case report' in article
    assert 'September 1, 2017' in article and 'NCT02383212' in article
    assert '15.0 (7.1–26.6)' in article and '30.0 (18.8–43.2)' in article

    def pdf(key, start, end):
        text = subprocess.check_output(['pdftotext','-layout','-f',str(start),'-l',str(end),str(data[key]),'-'])
        return ' '.join(text.decode().split())

    case = pdf('eppdf',1,2)
    assert '3 mg/kg) every 2 weeks' in case and 'NCT02383212' in case
    assert '18% reduction' in case
    safety = pdf('ts0',4,4)
    assert 'With an outcome of death 0 0 0 0 1 (16.7) 1 (1.67) 1 (1.7) 1 (1.7)' in safety
    fda = pdf('fda',96,97)
    assert 'day 59' in fda and 'bronchopneumonia' in fda and 'anti-HuD' in fda
    study = json.loads(data['api'].read_text())['protocolSection']
    assert study['identificationModule']['nctId']=='NCT02383212'
    assert {'Up to 72 weeks','Up to 249 weeks'} <= {
        x['timeFrame'] for x in study['outcomesModule']['secondaryOutcomes']}
    notice = json.loads(data['crossmark'].read_text())['message']
    assert notice['update-to'][0]['DOI'].lower().endswith('30319-5')
    book = openpyxl.load_workbook(io.BytesIO(data['esm2'].read_bytes()),read_only=True,data_only=True)
    table = list(book['Patient cohort'].values)[1:]
    assert len(table)==len({r[0] for r in table})==2200
    util = [r[13] for r in table if r[13]!='NA, Molecular only']
    assert len(util)==2078 and util.count('No')==269 and util.count('Diagnosis')==402
    assert util.count('Change/refine diagnosis')==13 and sum(r[6]=='Sarcoma' for r in table)==114
    assert {(r[0],r[6],r[13]) for r in table if r[0] in {2179,2186}} == {
        (2179,'Molecular only','Targetable'), (2186,'Molecular only','Diagnosis')}
    book.close()
    print('Verified 42 prior files, 20 new responses, both dose statements, safety table, registry, notice and RNA data.')


if __name__ == '__main__':
    compare()
    if len(sys.argv) > 1:
        originals(Path(sys.argv[1]))
