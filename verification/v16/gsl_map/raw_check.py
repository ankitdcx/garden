"""MAP-001 Rev 4. Two synthetic probes plus a pinned Annexure index workload.
Run with the canonical Annexure text path as argument for the corpus measurement.
"""
from collections import Counter
from fractions import Fraction as F
from datetime import datetime,timezone
from pathlib import Path
from time import perf_counter_ns
from statistics import median
import sys, json, hashlib, re

ANNEXURE='56aa88e3c63e8ec8540175c0fad7d9d06ead021c49756cb281f4276a5c8bd084'
def source_view(raw):
    count,unit,ts=raw.split()
    dt=datetime.fromisoformat(ts)
    if dt.utcoffset() is None or unit not in ('Wh','kWh'):raise ValueError('unqualified source')
    return F(count)/(1000 if unit=='Wh' else 1),dt.astimezone(timezone.utc).isoformat()

def drift():
    counts=Counter()
    for i in range(24):
        wh=(i+1)*1000
        for mode in ('control','unit','offset','both','upstream'):
            unit_bad=mode in ('unit','both','upstream')
            clock_bad=mode in ('offset','both','upstream')
            original=f'{wh} Wh 2026-01-{i+1:02}T10:00:00+05:30'
            raw=original if mode!='upstream' else original.replace(' Wh ',' kWh ').replace('+05:30','+00:00')
            divisor=1 if unit_bad else 1000
            seconds=0 if clock_bad else 19800
            hour,mins=divmod((36000-seconds)//60,60)
            derived=(F(wh,divisor),f'2026-01-{i+1:02}T{hour:02}:{mins:02}:00+00:00')
            joules=wh*(3600000 if divisor==1 else 3600)
            h,m=divmod(10*60-seconds//60,60)
            other=F(joules,3600000),datetime(2026,1,i+1,h,m,tzinfo=timezone.utc).isoformat()
            group=mode if mode in ('control','upstream') else 'metadata'
            shared=other!=derived
            direct=source_view(raw)!=derived
            counts[group+'_n']+=1
            counts[group+'_fixture_errors']+=source_view(original)!=derived
            counts[group+'_shared_flags']+=shared
            counts[group+'_source_flags']+=direct
            counts[group+'_joint_misses']+=(source_view(original)!=derived and not (shared or direct))
    return dict(counts)

def shrink(seq,still_fails,budget):
    """Deletion minimization for a deterministic, bounded, side-effect-free predicate."""
    seq=tuple(seq)
    if type(budget) is not int or budget<1:return seq,'INCOMPLETE',0
    if not still_fails(seq):return seq,'NO_WITNESS',1
    used=1
    while seq:
        for i in range(len(seq)):
            if used>=budget:return seq,'INCOMPLETE',used
            smaller=seq[:i]+seq[i+1:]
            used+=1
            if still_fails(smaller):
                seq=smaller
                break
        else:break
    return seq,'DELETION_MINIMAL',used

def build_index(data):
    # Physical occurrence ID is the ordinal, never the human label alone.
    index=[]
    pos=0
    for line in data.split(b'\n'):
        if line.startswith(b'@D|'):
            index.append((pos,pos+len(line)))
        pos+=len(line)+1
    return index

def raw_scan(data):
    # Re-scan the bytes. No derived offsets or cached labels.
    return re.findall(rb'(?m)^@D\|[^\n]*',data)

def lookup(data,idx):return [data[a:b] for a,b in idx]

def benchmark(fn):
    times=[]
    for i in range(25):
        t=perf_counter_ns()
        fn()
        times.append(perf_counter_ns()-t)
    return int(median(times))

def corpus(file):
    data=Path(file).read_bytes()
    if hashlib.sha256(data).hexdigest()!=ANNEXURE:raise ValueError('wrong source version')
    idx=build_index(data)
    raw=raw_scan(data)
    if lookup(data,idx)!=raw:raise ValueError('clean mismatch')
    n=len(idx)
    labels=[r.split(b'|',2)[1] for r in raw]
    base=lambda:lookup(data,idx)
    audit=lambda:base()==raw_scan(data)
    out=dict(definition_lines=n,distinct_labels=len(set(labels)),clean_mismatches=0,
             median_ns_25={'index_read':benchmark(base),'raw_scan':benchmark(lambda:raw_scan(data)),
                           'index_and_scan_compare':benchmark(audit)})
    # Same record ID, wrong physical offset. Adversarial, deterministic injection.
    corrupt=list(idx)
    for i in range(n):corrupt[i]=idx[(i+1)%n]
    faulty=lookup(data,corrupt)
    shared=[memoryview(data)[start:stop].tobytes() for start,stop in corrupt]
    out.update(injected_offsets=n,shared_offset_flags=sum(x!=y for x,y in zip(faulty,shared)),
               direct_flags=sum(x!=y for x,y in zip(faulty,raw)))
    # Reconciliation on re-reading all bytes. Does not claim source truth.
    out['rebuilt_mismatches']=sum(x!=y for x,y in zip(lookup(data,build_index(data)),raw))
    return out
if __name__=='__main__':
    result={'energy_time':drift()}
    if len(sys.argv)>1:result['annexure']=corpus(sys.argv[1])
    print(json.dumps(result,indent=2))
