"""Descriptive audit of two archived cultures. Run from any directory with Python 3.12 and rdata 1.1.0."""
from pathlib import Path
from collections import defaultdict
from urllib.request import urlopen
import hashlib, re, json, csv, gzip, shutil, tempfile, sys
import rdata

if not __debug__:
    raise RuntimeError("Run without -O so input checks are active.")

HERE = Path(__file__).resolve().parent
INPUTS = HERE.parent / 'inputs'
RUNS = ['SRR3380704','SRR3380705']
BASE = 'https://duffel.rail.bio/recount3/human/'
GEO = 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc='
FTP = 'https://ftp.ncbi.nlm.nih.gov/geo/'
FILES = {
 'gtf.gz': (BASE+'annotations/gene_sums/human.gene_sums.G026.gtf.gz','2d1bdff8d91e08f1291fd47850d9d61cfa6768cc3a4cb8516775a873b007d0f6'),
 'recount.gz': (BASE+'data_sources/sra/gene_sums/67/SRP073267/sra.gene_sums.SRP073267.G026.gz','a72ac3d6e8cc133166c57553e9000023954f2fe20ec71ce2179a1410f9722958'),
 'e.gtf.gz': (BASE+'annotations/exon_sums/human.exon_sums.G026.gtf.gz','e3b45b59c4e5d68ea6a6ffadb872b6f6e98e3cbb6c5b53d6c058c978e5dde2d8'),
 'exons.gz': (BASE+'data_sources/sra/exon_sums/67/SRP073267/sra.exon_sums.SRP073267.G026.gz','00373710ca93c9687eb4a2b43bae72d278337183231efc029c95cf8a9e95e34f'),
 'rb.rds': ('https://api.refine.bio/v1/computed_files/2790460/','a93bb0913d72711024593212cf9a9a111b70d04fb89b67a1d66be8f63d92dd51'),
 'usz.tsv.gz': (FTP+'series/GSE221nnn/GSE221532/suppl/GSE221532_201222_raw_counts.tsv.gz','0cac20dc5652b9dd9c65554442d8753ed3e23251cbdad064f73ffd594013eb7d'),
 'mayo.gz': (FTP+'samples/GSM2113nnn/GSM2113301/suppl/GSM2113301_V1-34.In-Frame_Fusions.txt.gz','9f76a2e2df892d6b7f91da6d3255e1414909716339907ee70c0edcb58d1fa94b'),
 'mayo.soft': (GEO+'GSM2113301&targ=self&form=text&view=full',None),
 'usz.soft': (GEO+'GSM6883080&targ=self&form=text&view=full',None),
 'runs.csv': ('https://trace.ncbi.nlm.nih.gov/Traces/sra-db-be/runinfo?acc=SRX1703825',None)
}

def load_data(cache):
    for name,(url,digest) in FILES.items():
        f=cache/name
        if not f.exists():
            if name=='rb.rds':
                with urlopen(url,timeout=120) as r:
                    url=json.load(r)['download_url']
            with urlopen(url,timeout=180) as r, f.open('wb') as out:
                shutil.copyfileobj(r,out)
        if digest and hashlib.sha256(f.read_bytes()).hexdigest()!=digest:
            raise ValueError('Check changed or incomplete data in '+name)
    for name,strings in [('mayo.soft',['V1-34','Cell culture','extraskeletal myxoid chondrosarcoma','SRX1703825']),
                         ('usz.soft',['USZ-22_EMC2','treatment: no treatment','patient-derived sarcoma cell models','GSE221532'])]:
        assert all(x in (cache/name).read_text() for x in strings)
    with gzip.open(cache/'mayo.gz','rt') as f:
        assert any(line.startswith('EWSR1-NR4A3\t') for line in f)
    with (cache/'runs.csv').open() as f:
        samples=list(csv.DictReader(f))
        assert len(samples)==2 and sorted(r['Run'] for r in samples)==RUNS
        assert all(r['SampleName']=='GSM2113301' and r['Experiment']=='SRX1703825' for r in samples)

def write(name,rows):
    with (HERE/name).open('w',newline='') as out:
        w=csv.writer(out,lineterminator='\n')
        w.writerows(rows)

def read_counts(path,columns):
    with gzip.open(path,'rt') as f:
        reader=csv.reader((s for s in f if not s.startswith('#')),delimiter='\t')
        h=next(reader)
        assert all(h.count(c)==1 for c in columns)
        indexes=[h.index(c) for c in columns]
        for row in reader:
            yield row[0],tuple(float(row[i]) for i in indexes)

def sftpb_check(cache):
    # Distinct GENCODE 26 exon intervals; overlapping alternatives merged before counting.
    exons={}
    with gzip.open(cache/'e.gtf.gz','rt') as f:
        for s in f:
            if 'gene_id "ENSG00000168878.16"' in s:
                assert 'gene_name "SFTPB"' in s
                fields=s.split('\t')
                exons[re.search(r'recount_exon_id "([^"]+)"',s)[1]]=tuple(map(int,fields[3:5]))
    seen={}
    with gzip.open(cache/'exons.gz','rt') as f:
        head=next(line for line in f if not line.startswith('#')).strip().split('\t')
        cols=[head.index(r) for r in RUNS]
        for line in f:
            if not line.startswith('chr2|856'):continue
            row=line.rstrip().split('\t')
            if row[0] in exons:
                v=tuple(int(row[c]) for c in cols)
                assert seen.setdefault(row[0],v)==v
    assert set(seen)==set(exons)
    groups=[]
    for k,(start,end) in sorted(exons.items(),key=lambda x:x[1]):
        if not groups or groups[-1][1]<start:
            groups.append([start,end,False,False])
        g=groups[-1]
        g[1]=max(g[1],end)
        for j,value in enumerate(seen[k]):
            g[2+j] |= value>0
    print('SFTPB non-overlapping exonic regions with some coverage in both runs',sum(a and b for _,_,a,b in groups),'of',len(groups))
    write('sftpb_regions.csv',[['chr2_start_GRCh38_1based','end_inclusive','coverage_both_runs','coverage_either_run']]+
          [[start,end,int(a and b),int(a or b)] for start,end,a,b in groups])

def analysis(cache):
    groups={'surfactant':['SFTPA2','SFTPA1','SFTPC','SFTPB'],
            'other_lung':['SLC34A2','AGER','SCGB1A1','SFTPD'],
            'vascular_examples':['VEGFA','VEGFC','NOTCH3'],
            'receptors':['KDR','FLT1','FLT4','PDGFRA','PDGFRB','KIT','FGFR1','FGFR4'],
            'context':['PECAM1','VWF','PTPRB','EMCN','NR4A3','GAPDH','RPLP0']}
    # The panel files are shared with the main site pilot.
    for label,file,n in [('2-1','signs',200),('2-4','angiogenesis_signs',52),('2-7','prpd_signs',200)]:
        with (INPUTS/(file+'.csv')).open() as f:
            names=[r['gene'] for r in csv.DictReader(f)]
        assert len(names)==len(set(names))==n
        groups[label]=names
    genes=list(dict.fromkeys(g for names in groups.values() for g in names))
    symbols=defaultdict(set)
    with gzip.open(cache/'gtf.gz','rt') as f:
        for line in f:
            if not re.match(r'^chr(?:[1-9]|1[0-9]|2[0-2]|X|Y|M)\t',line):continue
            symbols[re.search(r'gene_name "([^"]+)"',line)[1]].add(re.search(r'gene_id "([^"]+)"',line)[1])
    z=dict(read_counts(cache/'usz.tsv.gz',['USZ-22_EMC2']))
    assert len(z)==54507
    zsum=sum(v[0] for v in z.values())
    rc=dict(read_counts(cache/'recount.gz',RUNS))
    assert len(rc)==63856
    q=rdata.read_rds(cache/'rb.rds')
    assert q['countsFromAbundance'].item()=='no'
    fr=q['counts'].sel(dim_1=[r+'_output' for r in RUNS]).to_pandas()
    assert fr.index.is_unique
    totals=fr.sum().to_numpy()
    print('Within-source sums',totals,zsum)
    rows=[['symbol','sets','unique_G026_id','Mayo_refinebio_estimated_fragments_pooled',
           'Mayo_pooled_cpm','Mayo_min_run_cpm','Mayo_max_run_cpm','Mayo_recount3_pooled_covered_bases',
           'Mayo_recount3_positive_both_runs','USZ22_GEO_assigned_count','USZ22_cpm']]
    metrics={}
    for g in genes:
        full=next(iter(symbols[g])) if len(symbols[g])==1 else ''
        ens=full.split('.')[0]
        m1=m2=zv=None
        out=[g,'|'.join(k for k,v in groups.items() if g in v),full]
        if ens in fr.index:
            counts=fr.loc[ens].to_numpy()
            m1,m2=sorted(counts/totals*1e6)
            out+=[round(counts.sum(),4),round(counts.sum()/totals.sum()*1e6,5),round(m1,5),round(m2,5)]
        else:out+=['']*4
        out+=([int(sum(rc[full])),int(min(rc[full])>0)] if full in rc else ['',''])
        if g in z:
            zv=z[g][0]/zsum*1e6
            out+=[z[g][0],round(zv,5)]
        else:out+=['','']
        metrics[g]=(m1,zv)
        rows.append(out)
    write('cultures.csv',rows)
    summary=[['set','genes','threshold','Mayo_mapped','Mayo_both_runs','USZ22_mapped','USZ22_above','both_mapped','both_above']]
    for group,names in groups.items():
        for threshold in [0,0.1,1,5,10]:
            a,b=zip(*(metrics[g] for g in names))
            valid=lambda x:x is not None
            above=lambda x:valid(x) and (x>=threshold if threshold else x>0)
            summary.append([group,len(names),'>0' if not threshold else '>='+str(threshold),
                sum(map(valid,a)),sum(map(above,a)),sum(map(valid,b)),sum(map(above,b)),
                sum(valid(x) and valid(y) for x,y in zip(a,b)),sum(above(x) and above(y) for x,y in zip(a,b))])
    write('summary.csv',summary)
    vascular=[r for r in rows[1:] if '2-4' in r[1].split('|') and min(metrics[r[0]])>=1]
    assert len(vascular)==24 and all(r[8]==1 for r in vascular)
    sftpb_check(cache)

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        cache=Path(sys.argv[1]) if len(sys.argv)>1 else Path(tmp)
        cache.mkdir(exist_ok=True,parents=True)
        load_data(cache)
        analysis(cache)
