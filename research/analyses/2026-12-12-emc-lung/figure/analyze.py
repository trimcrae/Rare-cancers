"""Descriptive review of Stacchiotti et al. (2019), Supplementary Fig 2C.
Python 3.10+, standard library. No fitting, no network requests, no individual predictions.
"""
import csv, hashlib, sys
from pathlib import Path
from fractions import Fraction as F
from statistics import mean, median

here = Path(__file__).resolve().parent
if len(sys.argv) == 2:
    assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest() == 'd4c465946c1a167b0e142835e362d2b69fd9936d3b869684b3ae5215ec423b7d', 'PDF differs from reviewed version'
    print('Matched source PDF checksum. Transcription requires visual review.')
elif len(sys.argv) != 1:
    raise SystemExit('Usage: python analyze.py [path_to_supplement.pdf]')

def read(filename):
    with (here / filename).open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def write(filename, headers, rows):
    with (here / filename).open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(headers)
        w.writerows(rows)

meta = read('labels.csv')
cases = [r['sample'] for r in meta]
assert cases == '82 80 42 72 50 23 32 12 40 70'.split()
genes = read('values.csv')
matrix = {r['gene']:{k:int(r[k]) for k in cases} for r in genes}
assert len(genes) == len(matrix) == 10
assert all(float(r['fold_change']) > 0 for r in genes)
assert all(list(r)[5:] == cases for r in genes)
partners = {r['sample']:r['NR4A3_partner'] for r in meta}
group = {r['sample']:r['RECIST'] for r in meta}
positive = [r['sample'] for r in meta if r['group']=='Dimensional response']
negative = [r['sample'] for r in meta if r['group']=='No dimensional response']
assert positive + negative == cases and len(positive)==len(negative)==5
assert [k for k in cases if partners[k]=='TAF'] == ['12','70']

def keep_ews(ids):
    return [k for k in ids if partners[k]=='EWS']

pr, sd, pd = ([k for k in cases if group[k]==g] for g in ('PR','SD','PD'))
assert [len(x) for x in (pr,sd,pd)] == [4,4,2]
def rank(x, ids, k):
    # Equivalent to ascending average ranks divided by the number of cases.
    lo = sum(x[i]<x[k] for i in ids)
    eq = sum(x[i]==x[k] for i in ids)
    return F(2*lo+eq+1, 2*len(ids))

def comparisons(x, a, b):
    wins = sum(x[i]>x[j] for i in a for j in b)
    ties = sum(x[i]==x[j] for i in a for j in b)
    return wins, ties, len(a)*len(b), F(2*wins+ties,2*len(a)*len(b))

def ratio(x,a,b):
    ref = mean(x[k] for k in b)
    return round(mean(x[k] for k in a) / ref, 4) if ref else 'undefined'

def f(v):
    return round(float(v), 6)

panels=[('dimensional',positive,negative), ('dimensional_EWS',keep_ews(positive),keep_ews(negative)),
        ('PR_PD',pr,pd), ('PR_PD_EWS',keep_ews(pr),keep_ews(pd)),
        ('PR_nonPR',pr,sd+pd), ('PR_nonPR_EWS',keep_ews(pr),keep_ews(sd+pd)),
        ('PR_SD',pr,sd), ('SD_PD',sd,pd)]
summary=[]; deletions=[]; indiv=[]; scores=[]
for panel,a,b in panels:
    for kind,drop in [('none','')]+[('sample',k) for k in a+b]+[('gene',g) for g in matrix]:
        left=[k for k in a if kind!='sample' or k!=drop]
        right=[k for k in b if kind!='sample' or k!=drop]
        if not left or not right:
            deletions.append([panel,kind,drop,len(left),len(right),'','','','undefined',''])
            continue
        pool=left+right
        use=[g for g in matrix if kind!='gene' or g!=drop]
        values={k:mean(rank(matrix[g],pool,k) for g in use) for k in pool}
        w,t,n,p=comparisons(values,left,right)
        gap=mean(values[k] for k in left)-mean(values[k] for k in right)
        result=[len(left),len(right),w,t,n,f(p),f(gap)]
        if kind!='none':
            deletions.append([panel,kind,drop]+result)
            continue
        summary.append([panel]+result)
        for k in pool:
            scores.append([panel,k,'first' if k in left else 'second',f(values[k])])
        for g,x in matrix.items():
            w1,t1,n1,p1=comparisons(x,left,right)
            ratios=[ratio(x,[i for i in left if i!=k],[i for i in right if i!=k]) for k in pool
                    if (len(left)>1 or k not in left) and (len(right)>1 or k not in right)]
            valid=[x for x in ratios if x!='undefined']
            indiv.append([panel,g,w1,t1,n1,f(p1),median(x[k] for k in left),median(x[k] for k in right),
                          ratio(x,left,right),min(valid),max(valid)])
fields=['n_first','n_second','strict_wins','ties','pairs','pair_fraction','mean_score_difference']
write('contrasts.csv',['contrast']+fields,summary)
write('deletions.csv',['contrast','omitted_type','omitted_id']+fields,deletions)
write('scores.csv',['contrast','sample','group_in_contrast','mean_percentile_rank'],scores)
write('genes.csv',['contrast','gene','strict_wins','ties','pairs','pair_fraction','median_first','median_second',
                   'ratio_of_printed_means','sample_deletion_min_ratio','sample_deletion_max_ratio'],indiv)
for r in summary:
    print(r[0],r[1:6],r[6:], end='  ')
    for kind in ['sample','gene']:
        arr=[row[-2] for row in deletions if row[0]==r[0] and row[1]==kind and row[-2]!='undefined']
        print(kind,min(arr),max(arr),end='  ')
    print()
