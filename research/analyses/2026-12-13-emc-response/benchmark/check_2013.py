"""Cross-check a published aggregate survival figure, not patient reconstruction."""
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
from urllib.request import urlopen

source = 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3879193/fullTextXML'
if len(sys.argv) == 3:
    article = Path(sys.argv[1]).read_bytes()
    figures = Path(sys.argv[2])
else:
    article = urlopen(source, timeout=60).read()
    figures = next(parent/'modalities'/'km-figure-readings.json'
                   for parent in Path(__file__).resolve().parents
                   if (parent/'modalities'/'km-figure-readings.json').exists())

tree = ET.fromstring(article)
table = tree.find(".//table-wrap[@id='T2']")
data = [[''.join(cell.itertext()).strip() for cell in tr.findall('td')]
        for tr in table.iter('tr') if tr.findall('td')]
if len(data) != 11 or 'censored at the time of surgical resection' not in ''.join(table.itertext()):
    raise ValueError("Unexpected Table 2")
times = [int(r[-1].rstrip('*')) for r in data]
starred = [r[-1].endswith('*') for r in data]
print("Table 2 exit times", sorted(times))
print("Starred surgical censor times", sorted(t for t,c in zip(times,starred) if c))
for lung in (True, False):
    selected = [r for r in data if (r[-3].lower() == 'lung') == lung]
    print("Only lung listed" if lung else "Other patterns", sorted(Counter(r[-2] for r in selected).items()))
    print("Initially localized subset", sorted(Counter(r[-2] for r in selected if r[-4]=='localized disease').items()))
stored = json.loads(figures.read_text())
key = 'stacchiotti2013_pfs_anthracycline'
recipe = next(x for x in stored['recipes'] if x['id']==key)
read = next(x for x in stored['readings'] if x['id']==key)
post = [[t,sum(v>t for v in times)] for t,_ in recipe['risk_table_printed']]
if post != recipe['risk_table_printed']:
    raise ValueError("Unexpected risk row")
print("After exits", post)
# Adjacent digitized points bracket each vertical drop. Locate drop by a fall
# exceeding 5 percentage points, then compare every observed plateau coordinate.
points = []
previous = 1
month = None
for t,y in read['digitized']:
    if previous-y>.05:
        month = round(t)
    if month is not None:
        points.append((month,y))
    previous = y
# Include the plateau at month seven. It extends from the drop near
# month five until the next visible drop near month eight.
points.append((7,next(y for t,y in read['digitized'] if 7.9<t<8 and y>.4)))
print("Reference plateaus", points)
months = sorted(set(times))


def summarize(censors):
    s = Fraction(1)
    curve = {}
    for month in months:
        n = sum(t>=month for t in times)
        d = sum(t==month and not c for t,c in zip(times,censors))
        s *= Fraction(n-d,n)
        curve[month] = s
    err = max(abs(float(curve[max(t for t in curve if t<=m)]) - y) for m,y in points)
    return err,curve


def describe(label, censors):
    error, curve = summarize(censors)
    print(label, "censor times", sorted(t for t,c in zip(times,censors) if c))
    print("Step values", {m:round(float(curve[m]),6) for m in months},
          "maximum error", round(error,6), "six-month value", curve[5],
          "median", next((m for m in months if curve[m]<=.5),None))


describe("Unstarred as events", starred)
profiles = []
fixed = []
for status in product((False, True), repeat=len(data)):
    error, curve = summarize(status)
    profiles.append((error, status))
    if all(not c or s for c,s in zip(starred,status)):
        fixed.append((error,curve[5]))
print("Holding surgical censors", len(fixed), "minimum six-month value", min(x[1] for x in fixed),
      "best max error",round(min(x[0] for x in fixed),6))
print("Status assignments", len(profiles))
for tol in [.005,.01,.02,.05]:
    feasible = [s for e,s in profiles if e<=tol]
    patterns = {tuple(sorted(t for t,c in zip(times,s) if c)) for s in feasible}
    print("Tolerance", tol, "assignments", len(feasible), "distinct censor-time patterns", len(patterns))
describe("Closest figure fit at fixed times", min(profiles)[1])

# Separate cross-check of the line in mid-plateau columns on the committed crop.
from statistics import median

from PIL import Image

image = Image.open(figures.parent / 'figures' / recipe['image']).convert('RGB')
x1,x2 = recipe['x_pix']
t1,t2 = recipe['x_val']
y0,y1 = recipe['y_pix']
estimates = []
for t in [2.5,3.5,4.5,5.5,6,6.5,7.5,8.5,9.5]:
    x = round(x1 + (t-t1)*(x2-x1)/(t2-t1))
    ys = []
    for y in range(175,1135):
        red,green,blue = image.getpixel((x,y))
        if blue>100 and blue-max(red,green)>70:
            ys.append(y)
    estimates.append((t,round((y0-median(ys))/(y0-y1),6)))
print("Mid-plateau crop estimates", estimates)

# The nearest-month intervals on either side of the six-month landmark
# are disjoint. A month-4 event at 4.5 precedes a month-5 censor tied there.
def survival_at_six(rows):
    survival = Fraction(1)
    n = len(rows)
    for t,c in sorted(rows):  # events before censors at a tie
        if t > 6:
            break
        if not c:
            survival *= Fraction(n-1,n)
        n -= 1
    return survival,n


print('Nearest-month lower bound by six months (all unstarred failures)')
for label,skip in [('whole series',False),('omit early nonevaluable case',True)]:
    rows = [(t,c) for t,c,r in zip(times,starred,data) if not (skip and r[-2]=='NV')]
    print(label, survival_at_six(rows))
print('Whole series, unobserved binary outcomes after two early surgeries:',
      [str(Fraction(5+m,11)) for m in range(3)])

# Extreme timing perturbations for closed +/- one-month errors. To minimize
# S(6), use all unstarred rows as events, order the two early surgeries as early as
# allowed, and place events as late as allowed up to the landmark.
for enforce_risk in [False,True]:
    rows = []
    for t,c in zip(times,starred):
        if c:
            rows.append((t if t == 7 else t-1,True))
        elif t == 7 and not enforce_risk:
            rows.append((6,False))
        else:
            rows.append((t+1,False))
    print("One-month stress, retain five after month six", enforce_risk, survival_at_six(rows))
