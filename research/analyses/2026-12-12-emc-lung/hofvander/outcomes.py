"""Descriptive, outcome-linked follow-up. Read-only source data, aggregate output."""
from hashlib import sha256
from itertools import permutations, product
import json
from io import BytesIO
import os
from pathlib import Path
from urllib.request import urlopen
import pandas as pd
import openpyxl

root = Path(os.environ.get('EMC_PILOT', Path(__file__).resolve().parents[1]))
manifest = root.parents[1] / "autonomy" / "atlas-hofvander-validation-2026-09-06" / "metadata-manifest.json"
with manifest.open() as f:
    audit = json.load(f)
base = ("https://raw.githubusercontent.com/JakobHofvander/"
        "Transcriptomic_subgroups_in_soft_tissue_tumors_correlate_with_morphologic_subtype_genomic_features/"
        "v1.0.1/source_data/")


def read(name):
    if 'HOF_DATA' in os.environ:
        data = (Path(os.environ['HOF_DATA']) / name).read_bytes()
    else:
        data = urlopen(base + name, timeout=150).read()
    if sha256(data).hexdigest() != audit['source_files']['source_data/' + name]['sha256']:
        raise ValueError(name)
    return pd.read_csv(BytesIO(data), sep='\t', index_col=0)


meta = read('meta_data.txt')
mat = read('tpm_matrix.tsv')
if not (len(meta) == len(mat.columns) == 704 and mat.index.is_unique and set(meta.index) == set(mat.columns)):
    raise ValueError('Matrix alignment')
emc = [s for s in audit['samples'] if s['role'] == 'EMC']
all_primary = [s['sample_id'] for s in emc if s['primary_lesion']]
eligible = [s['sample_id'] for s in emc if s['eligible']]
if (len(emc), len(all_primary), len(eligible)) != (13, 12, 9):
    raise ValueError('Sample selection')
time = meta.MFS_months_10
event = meta.Met_10
if any(time.isna() != event.isna()):
    raise ValueError('Partial annotations')
if not all(meta.loc[[s['sample_id'] for s in emc], 'Diagnosis'] == 'Extraskeletal myxoid chondrosarcoma'):
    raise ValueError('Conflicting diagnosis')
complete = [k for k in eligible if pd.notna(time[k])]
unknown = [k for k in eligible if pd.isna(time[k])]
s1 = 'ccr-25-3740_supplementary_table_s1_suppts1.xlsx'
raw = urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC13133608.1/' + s1, timeout=60).read()
if sha256(raw).hexdigest() != audit['source_files'][s1]['sha256']:
    raise ValueError('Table S1 version mismatch')
records = {str(row[0]).split('_')[0]: row for row in openpyxl.load_workbook(
    BytesIO(raw), read_only=True, data_only=True).active.values if row[1] == 'Extraskeletal myxoid chondrosarcoma'}
if set(records) != {s['sample_id'] for s in emc} or not all(records[k][11] == 'NFUD' for k in unknown):
    raise ValueError('Table S1 alignment')
sizes = {k: records[k][8] for k in complete if isinstance(records[k][8], (float, int))}
thigh = {k for k in complete if records[k][7] == 'Thigh'}
print('Size available', len(sizes), 'followed thigh primaries', len(thigh))
groups = {
    "eligible": eligible,
    "complete_only": complete,
    "all_primaries": all_primary,
    "excluding_2019": [k for k in eligible if meta.at[k, 'sequencing_year'] != 2019]
}
print('Eligible event months:', sorted(int(time[k]) for k in complete if event[k] == 1))
print('Censoring months:', sorted(int(time[k]) for k in complete if event[k] == 0))
print('Missing follow-up:', len(unknown))
if not all(time[k] >= 12 or event[k] == 1 for k in complete):
    raise ValueError('Unknown 12-month states')
for prefix, alias in [('', False), ('figure_', False), ('', True)]:
    signs = pd.read_csv(root / 'inputs' / (prefix + 'signs.csv')).set_index('gene').direction
    mapping = pd.read_csv(root / 'results' / (prefix + 'mapping.csv'), index_col=0)
    if not (mapping.fold_sign == signs.reindex(mapping.index)).all():
        raise ValueError('Panel disagreement')
    for view in ('all', 'no_lung_peaks'):
        panel = mapping.loc[mapping.in_MET500]
        if view == 'no_lung_peaks':
            panel = panel.loc[panel.peak_tissue != 'Lung']
        available_mat = mat.rename(index={'TAFA3': 'FAM19A3'}) if alias else mat
        avail = panel.index.intersection(available_mat.index)
        print('broad_with_alias' if alias else prefix or 'broad', view, len(avail), '/', len(panel), 'missing', sorted(set(panel.index)-set(avail)))
        pos = [g for g in avail if signs[g] == 1]
        neg = [g for g in avail if signs[g] == -1]
        for label, members in groups.items():
            x = available_mat.loc[avail, members].T
            if x.isna().any().any():
                raise ValueError('Missing measurement')
            rank = x.rank(method='average', pct=True)
            score = (rank[pos].mean(axis=1) - (rank[neg].mean(axis=1) if neg else 0)).round(12)
            observed = [k for k in members if pd.notna(time[k]) and time[k] > 0]
            events = sorted((time[k], k) for k in observed if event[k] == 1)
            pairs = []
            detail = []
            for month, k in events:
                later = [score[j] for j in observed if time[j] > month]
                win = [float(score[k] > v) + .5*(score[k] == v) for v in later]
                detail.append(f'{int(month)}mo {sum(win):g}/{len(win)}')
                pairs.extend(win)
            print(label, len(members), 'ranked', len(observed), 'followed', f'{sum(pairs):g}/{len(pairs)}', ', '.join(detail))
            if label == 'eligible':
                # Null benchmark conditional on these six observed follow-ups.
                event_pairs = [(i, j) for _, i in events for j in observed if time[j] > time[i]]
                for group, vals in [('known size', sizes), ('thigh', thigh)]:
                    chosen = [(i, j) for i, j in event_pairs if i in vals and j in vals]
                    def count_higher(table):
                        return sum(float(table[i] > table[j]) + .5*(table[i] == table[j]) for i, j in chosen)
                    print(group, 'subset', f'{count_higher(score):g}/{len(chosen)}')
                    if group == 'known size':
                        print('Size only benchmark', f'{count_higher(sizes):g}/{len(chosen)}')
                wins = []
                for perm in permutations(score[observed].tolist()):
                    test = dict(zip(observed, perm))
                    wins.append(sum(float(test[i] > test[j]) + .5*(test[i] == test[j]) for i, j in event_pairs))
                print('Score permutations at least as high', sum(v >= sum(pairs) for v in wins), '/', len(wins))
                scenarios = []
                for values in product([False, True], repeat=len(unknown)):
                    states = dict(zip(unknown, values))
                    states.update({k: event[k] == 1 and time[k] <= 12 for k in complete})
                    comparisons = [float(score[i] > score[j]) + .5*(score[i] == score[j])
                                   for i in eligible if states[i] for j in eligible if not states[j]]
                    scenarios.append(sum(comparisons)/len(comparisons))
                print('12-month scenarios', len(scenarios), 'range %.3f to %.3f' % (min(scenarios), max(scenarios)))
