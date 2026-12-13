"""Independent reproduction of split counts and an exploratory single-panel check."""

import csv
import hashlib
import json
import sqlite3
import sys
from fractions import Fraction
from pathlib import Path
from statistics import median


def run(packet, raw, clinical):
    db = sqlite3.connect(":memory:")
    db.executescript("""
 create table sample(s text primary key,p text unique,c text,n text,g text,b text);
 create table entry(s text, v text);
 create table panel(s text primary key,g text);
 create table seq(s text primary key);
 create table term(c text primary key,n text);
 """)
    met = json.loads((packet / "reuse/sources.json").read_text())

    def verify(f):
        b = f.read_bytes()
        assert hashlib.sha256(b).hexdigest() == met[f.name]["sha256"]
        return b.decode("utf-8-sig")

    def load(f, fields, table):
        txt = verify(f)
        rr = csv.reader(
            (l for l in txt.splitlines() if l and not l.startswith("#")), delimiter="\t"
        )
        h = next(rr)
        cols = [h.index(v) for v in fields.split()]
        db.executemany(
            "insert into " + table + " values (" + ",".join(["?"] * len(cols)) + ")",
            ([x[k] for k in cols] for x in rr),
        )

    load(
        clinical,
        "SAMPLE_ID PATIENT_ID ONCOTREE_CODE CANCER_TYPE_DETAILED GENE_PANEL CANCER_TYPE",
        "sample",
    )
    load(
        raw / "data_mutations.txt",
        "Tumor_Sample_Barcode Variant_Classification",
        "entry",
    )
    load(raw / "data_gene_panel_matrix.txt", "SAMPLE_ID mutations", "panel")
    seq = next(
        x
        for x in verify(raw / "cases_sequenced.txt").splitlines()
        if x.startswith("case_list_ids:")
    )
    db.executemany(
        "insert into seq values (?)", ((x,) for x in seq.split(":", 1)[1].split())
    )
    term = json.loads((packet / "labels/terms.json").read_text())
    db.executemany("insert into term values(?,?)", ((c, v[0]) for c, v in term.items()))

    def one(q):
        return db.execute(q).fetchone()

    assert all(
        one("select count(*) from " + t) == (42714,)
        for t in [
            "sample",
            "seq",
            "panel",
            "sample join panel using(s,g) join seq using(s)",
        ]
    )
    assert one(
        "select count(*), count(distinct s) from entry join seq using(s)"
    ) == one("select count(*), count(distinct s) from entry")
    print(
        "entries",
        one("select count(*), count(distinct s) from entry"),
        "unique terms",
        one("select count(*) from (select n from term group by n having count(*)=1)"),
    )
    db.executescript("""
 create table analyzed as select t.*,m.s is not null as has_entry from sample t left join (select distinct s from entry) m using(s);
 create index code_idx on analyzed(c);
 create index name_idx on analyzed(n);
 """)
    q = """
 with selected as (select * from analyzed where ? is null or g=?),
 a as (select c,count(*) as n,sum(has_entry) as k from selected group by c),
 b as (select n,count(*) as m,sum(has_entry) as j from selected group by n),
 ab as (select c,n,count(*) as i from selected group by c,n)
 select t.c,t.n,coalesce(a.n,0),coalesce(b.m,0),coalesce(ab.i,0),coalesce(a.k,0),coalesce(b.j,0)
 from (select c,n from term group by n having count(*)=1) t
 left join a on t.c=a.c left join b on t.n=b.n left join ab on t.n=ab.n and t.c=ab.c order by t.c
 """

    def analyze(panel):
        return list(db.execute(q, (panel, panel)))

    calc = analyze(None)
    actual = [
        [
            c,
            t,
            str(n),
            str(m),
            str(i),
            str(k) if n >= 10 else "",
            str(j) if m >= 10 else "",
        ]
        for c, t, n, m, i, k, j in calc
        if max(n, m) >= 20 or c == "EMCHS"
    ]
    saved = list(
        csv.reader((packet / "reuse/selections.csv").read_text().splitlines())
    )[1:]
    assert len(actual) == 188 and actual == saved
    print("Equal fields", sum(len(row) for row in actual))
    largest = one("select g from analyzed group by g order by count(*) desc,g limit 1")[
        0
    ]
    print(
        "panels",
        list(db.execute("select g,count(*) from analyzed group by g order by 2 desc")),
    )
    for panel in [None, largest]:
        allrows = analyze(panel)
        for cutoff in [20, 50, 100] if not panel else [20]:
            a = [
                (n, m, i, k, j)
                for _, _, n, m, i, k, j in allrows
                if max(m, n) >= cutoff
            ]
            print(
                panel,
                cutoff,
                len(a),
                "different",
                sum(n != i or m != i for n, m, i, k, j in a),
                "name zero",
                sum(m == 0 for n, m, i, k, j in a),
                "code zero",
                sum(n == 0 for n, m, i, k, j in a),
            )
            for match in [False, True]:
                gaps = [
                    100 * abs(Fraction(k, n) - Fraction(j, m))
                    for n, m, i, k, j in a
                    if min(n, m) >= cutoff and (not match or i)
                ]
                print(
                    "require overlap",
                    match,
                    len(gaps),
                    "median, max, >=5",
                    round(float(median(gaps)), 3),
                    round(float(max(gaps)), 3),
                    sum(x >= 5 for x in gaps),
                )
    print(
        "Exact code to label membership",
        sum(n == m == i and n >= 20 for _, _, n, m, i, k, j in calc),
    )

    # Sensitivity to different capitalization, whitespace or an ancestor code.
    print(
        "Exact increases with simple normalization",
        one("""
    select count(*) from sample s join term t using(c)
    where s.n != t.n and lower(trim(s.n))=lower(trim(t.n))
    """),
    )
    db.execute("create table parent(c text primary key,p text)")
    db.executemany(
        "insert into parent values (?,?)", ((k, v[1]) for k, v in term.items())
    )
    db.executescript("""
    create table clean as
    with recursive ancestors(c,p) as (
     select c,p from parent
     union select a.c,t.p from ancestors a join parent t on t.c=a.p
    ), namekey as (
     select n,min(c) as k from term group by n having count(*)=1
    )
    select s.* from analyzed s join term t using(c)
    left join namekey m on m.n=s.n
    left join ancestors a on a.c=s.c and a.p=m.k
    left join ancestors b on b.c=m.k and b.p=s.c
    where s.n=t.n or (m.k is not null and a.c is null and b.c is null);
    """)
    print("Records retained", one("select count(*) from clean"))
    summary = []
    for c, t, n, m, i, k, j in db.execute(
        q.replace("from analyzed", "from clean"), (largest, largest)
    ):
        if min(n, m) >= 20 and i > 0:
            summary.append(abs(Fraction(k, n) - Fraction(j, m)) * 100)
    print(
        "Combined sensitivity count, >=5, median, max",
        len(summary),
        sum(v >= 5 for v in summary),
        float(median(summary)),
        float(max(summary)),
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    run(*[Path(a) for a in sys.argv[1:]])
