from raw_check import *
from math import comb
from random import Random
from struct import Struct
import zlib,sys
def storage(n=1000,fixture=None):
    rel=['owns','controls','acts','governs','assesses','supports','references','blocks']
    modes=['REPORTED','OBSERVED','BELIEVED','INFERRED']
    rows=[]; frames=[]; shared=[]
    for i in range(n):
        t=['s'+str(i%97),rel[i%8],'o'+str(i%43),'doc'+str(i%31)]
        f=[modes[(i//7)%4],'agent'+str(i%5),'context'+str(i%3)]
        if fixture is not None:t,f=fixture[i][:4],fixture[i][4:]
        rows.append(t+[f])
        if f not in frames:frames.append(f)
        shared.append(t+[frames.index(f)])
    cols=list(zip(*[x[:4]+x[4] for x in rows]))
    ds=[list(dict.fromkeys(c)) for c in cols]
    codes=[[d.index(v) for v in c] for c,d in zip(cols,ds)]
    def js(x):return json.dumps(x,separators=(',',':')).encode()
    binary=js(ds)+b'\n'+bytes(i for col in codes for i in col)
    # Same ordered fields, column dictionaries fully charged. Fixed known 7-column schema.
    h,body=binary.split(b'\n',1)
    m=len(body)//7
    dec=[[d[body[j*m+i]] for j,d in enumerate(json.loads(h))] for i in range(m)]
    assert [a[:4]+[a[4:]] for a in dec]==rows
    assert [a[:4]+[frames[a[4]]] for a in shared]==rows
    return {k:[len(v),len(zlib.compress(v,9))] for k,v in
            [('inline',js(rows)),('shared',js([frames,shared])),('col_dict_json',js([ds,codes])),('col_dict_u8',binary)]}
def coverage_storage():
    import csv
    with open("data/coverage.csv") as h:
        a=[[r[0],"mapsTo",r[1],"coverage.csv#"+str(i),"REPORT","coverage.csv","v13.5"] for i,r in enumerate(list(csv.reader(h))[1:],2)]
    return storage(len(a),a)
def bench():
    data=(Path(__file__).resolve().parents[3] / 'canonical/current/Garden_Annexure_v15.5_FULL_2026-09-12.txt').read_bytes()
    assert hashlib.sha256(data).hexdigest()==ANNEXURE
    index=build_index(data)
    n=len(index)
    # Build once from independent regex extraction. Keep protected separately.
    stamp=lambda b: hashlib.sha256(b).digest()
    def manifest():
        return (stamp(data),tuple(m.span() for m in re.finditer(rb'(?m)^@D\|[^\n]*',data)))
    digest,spans=manifest()
    assert n==2240 and spans==tuple(index)
    base=lambda:lookup(data,index)
    def direct():return base()==raw_scan(data)
    def pinned():return stamp(data)==digest and tuple(index)==spans and len(base())==n
    def offsets():return tuple(index)==spans and len(base())==n
    def cached():return lookup(data,spans)
    def stamped():return stamp(data)==digest and len(cached())==n
    def count_flags(ix,b):
        expected=raw_scan(b)
        x=lookup(b,ix)
        return dict(shared=sum(a!=v for a,v in zip(x,lookup(b,ix))),
                    direct=sum(a!=v for a,v in zip(x,expected)),
                    span_diffs=sum(a!=v for a,v in zip(ix,spans)),source_changed=stamp(b)!=digest)
    rng=Random(164)
    groups={}
    for k in [0,1,23,112,2240]:
        bad=index.copy()
        for i in rng.sample(range(n),k):bad[i]=index[(i+1)%n]
        group=count_flags(bad,data)
        assert group['direct']==group['span_diffs']==k
        group['sample300_detection_probability']=1-comb(n-k,300)/comb(n,300)
        group['hits_in_1000_samples']=sum(any(index[i]!=bad[i] for i in rng.sample(range(n),300)) for _ in range(1000))
        groups[k]=group
    altered=bytearray(data)
    altered[index[0][0]+6]=ord('X')
    assert altered!=data
    def sampled():
        # Discrete sampling includes selecting the sample. Still return the full index read.
        return all(spans[i]==index[i] for i in rng.sample(range(n),300)) and len(base())==n
    funcs=dict(read=base,read_and_scan=direct,build_manifest=manifest,read_and_verify_all=pinned,
               read_and_verify_spans_only=offsets,read_and_sample_spans=sampled,
               read_trusted_spans=cached,read_trusted_spans_and_check_source=stamped)
    assert direct() and pinned() and stamped() and sampled() and offsets() and base()==cached()
    times={name:[] for name in funcs}
    for _ in range(51):
        for name in rng.sample(list(funcs),len(funcs)):
            start=perf_counter_ns()
            funcs[name]()
            times[name].append(perf_counter_ns()-start)
    compact=b''.join(Struct('>II').pack(*pair) for pair in spans)+digest
    assert len(compact)==n*8+32
    return dict(annexure_bytes=len(data),source_sha256=digest.hex(),n=n,manifest_packed_bytes=len(compact),
                live_span_bytes_approx=sys.getsizeof(spans)+sum(sys.getsizeof(x)+sum(map(sys.getsizeof,x)) for x in spans)+sys.getsizeof(digest),
                ns_medians={k:median(v) for k,v in times.items()},raw_times_ns=times,
                offset_mutations=groups,post_freeze_source_mutation=count_flags(index,bytes(altered)),
                original_drift=drift(),bytes_raw_zlib9=storage(),coverage50_bytes=coverage_storage())
if __name__=='__main__':print(json.dumps(bench(),indent=2))
