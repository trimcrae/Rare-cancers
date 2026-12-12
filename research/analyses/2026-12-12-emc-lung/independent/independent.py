"""Replay the GSE220538 check with Python, pandas and NumPy. Aggregate outputs only."""
import argparse
import csv
import gzip
import hashlib
from collections import Counter
from io import BytesIO, StringIO
from pathlib import Path
from urllib.request import urlopen

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
BASE = 'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE220nnn/GSE220538/'
FILES = {
    'tpm.gz': ('suppl/GSE220538_tpm_metvsprimary_all.txt.gz',
               '006675ec79870a77d5a47cede2bca6b2a2dfeee4928a35143e3f4ca97ee6ff4a'),
    'matrix.gz': ('matrix/GSE220538_series_matrix.txt.gz',
                  '2573b5a6be2da9b377eb895f53af285c6a13d4d80069f71ddb6b00c2c70966e9'),
}
SURF = ['SFTPA1', 'SFTPA2', 'SFTPB', 'SFTPC']


def fetch(name, cache):
    url, expected = FILES[name]
    if cache:
        raw = (cache / name).read_bytes()
    else:
        with urlopen(BASE + url, timeout=90) as response:
            raw = response.read()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f'Source changed, recheck {name}')
    return gzip.decompress(raw)


def specimens(cache):
    metadata = dict((r[0], r[1:]) for r in csv.reader(
        StringIO(fetch('matrix.gz', cache).decode()), delimiter='\t') if r)
    x = pd.read_csv(BytesIO(fetch('tpm.gz', cache)), index_col=0).T
    assert x.shape == (38, 38048) and x.columns.is_unique and x.index.is_unique
    assert np.isfinite(x).all().all() and (x >= 0).all().all()
    m = x.index.to_series().str.extract(r'^OS-(\d+)-(?:LM\d*|[RB]C?\d*\(([ML])\))$')
    m.columns = ['id', 'group']
    m['group'] = m.group.fillna('lung')
    assert m.id.nunique() == 28 and m.id.notna().all()
    assert m.group.value_counts().to_dict() == {'lung': 10, 'M': 14, 'L': 14}
    # Table 1 of Heim et al. defines local recurrence C. The matrix also
    # appends C to some ordinary biopsy/resection codes, so use Table 1.
    m['recurrence'] = (m.id.isin(['17', '23', '29']) & m.index.str.contains('C'))
    assert m.recurrence.sum() == 5
    paired = set(m.id[m.group == 'lung']) & set(m.id[m.group != 'lung'])
    assert paired == {'06', '07', '23', '29'}
    assert all(m.groupby('id')['group'].apply(lambda g: not ('L' in set(g) and 'M' in set(g))))
    labels = metadata['!Sample_description']
    sources = metadata['!Sample_source_name_ch1']
    assert len(labels) == len(sources) == 38
    # Check participant and group multiplicities even where collection codes differ.
    geo = [(s.split('-')[1], 'lung' if '-LM' in s else s[-2]) for s in labels]
    assert Counter(geo) == Counter(zip(m.id, m.group))
    assert [lab for lab, src in zip(labels, sources)
            if ('-LM' in lab) != ('lung' in src)] == ['OS-06-R(M)']
    return x, m


def panels(parent, measured):
    for prefix, name, size in [('', 'broad', 200), ('angiogenesis_', 'vascular', 52),
                               ('figure_', 'figure', 10), ('prpd_', 'PR_PD', 200)]:
        signs = pd.read_csv(parent / 'inputs' / (prefix + 'signs.csv')).set_index('gene')
        ids = pd.read_csv(parent / 'results' / (prefix + 'mapping.csv')).set_index('symbol')
        assert signs.index.is_unique and ids.index.is_unique and len(signs) == size
        a = signs.join(ids)
        assert (a.direction == a.fold_sign).all() and a.direction.isin([-1, 1]).all()
        b = a[a.ens.isin(measured)]
        assert b.ens.is_unique
        print(name, 'unmapped symbols:', ', '.join(a.index.difference(b.index)) or 'none')
        yield name, b
        if name == 'broad':
            yield 'surfactants', b.loc[SURF]
            yield 'broad_no_surf', b.drop(SURF)
        yield name + '_no_lung_peak', b[b.peak_tissue != 'Lung']


def summarize(x, m, panel_map):
    rows = []
    for subset, keep in [('all', m.id.notna()), ('omit_conflict', m.id != '06'),
                         ('omit_recurrences', ~m.recurrence)]:
        sub = m[keep]
        # Rank numerators stay integral for exact tie comparisons.
        ranks2 = 2 * x.loc[keep].rank(method='average')
        for name, a in panel_map.items():
            pos, neg = [a.loc[a.direction == direction, 'ens'] for direction in [1, -1]]
            scale = 2 * len(sub) * len(pos) * max(1, len(neg))
            scores = (ranks2[pos].sum(axis=1) * max(1, len(neg))
                      - ranks2[neg].sum(axis=1) * len(pos))
            for unit in ['specimen', 'person']:
                s = sub.assign(score=scores).set_index('id')
                if unit == 'person':
                    s = s.groupby(['id', 'group']).score.median().reset_index('group')
                lung, local_m, local_l = [s.score[s.group == g] for g in ['lung', 'M', 'L']]
                local = pd.concat([local_m, local_l])
                tests = [('lung-local_M', lung, local_m), ('local_M-local_L', local_m, local_l),
                         ('lung-all_local', lung, local)]
                if unit == 'person':
                    common = lung.index.intersection(local_m.index)
                    tests.append(('paired_lung-local_M', lung[common], local_m[common]))
                for contrast, left, right in tests:
                    delta = ((left - right).values if contrast.startswith('paired')
                             else np.subtract.outer(left.values, right.values).ravel())
                    higher, ties = int((delta > 0).sum()), int((delta == 0).sum())
                    rows.append([subset, unit, name, len(pos), len(neg), contrast,
                                 len(left), len(right), higher, ties, len(delta),
                                 (higher + ties / 2) / len(delta), np.median(delta) / scale])
    columns = ('subset unit panel positive negative contrast n_left n_right higher ties '
               'comparisons fraction_higher median_pair_difference').split()
    return pd.DataFrame(rows, columns=columns)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--parent', type=Path, default=HERE.parent)
    ap.add_argument('--cache', type=Path, help='Optional local tpm.gz and matrix.gz')
    ap.add_argument('--write', action='store_true', help='Replace aggregate report')
    args = ap.parse_args()
    x, meta = specimens(args.cache)
    out = summarize(x, meta, dict(panels(args.parent, x.columns)))
    target = HERE / 'independent.csv'
    table = out.to_csv(index=False, float_format='%.8f', lineterminator='\n')
    if args.write:
        target.write_text(table)
    elif target.read_text() != table:
        raise ValueError('Replay differs from aggregate report')
    print(len(out), 'aggregate rows', 'written' if args.write else 'verified')
