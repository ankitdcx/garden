import gsl_ncl as n, random, zlib, bz2, lzma, json, time, statistics
from pathlib import Path
rng=random.Random(19381)
def doc(i, unseen=False):
    a=rng.randrange(1,9999)/100; b=rng.randrange(1,999); c=rng.randrange(1,999); d=rng.randrange(1,80); e=rng.randrange(1,80)
    if unseen:
        return (f'At site {i}, demand reached {a:.2f} kWh yesterday. The shift lead says output might be cut by {d} percent, provided storage is ready; no execution was approved. An engineer projects savings of {e}%, with no guarantee.').encode()
    return (f'On {i%28+1} March 2025, the sensor reported {a:.2f} kWh at Plant {chr(65+i%26)}, while the operator reported {b} kWh. If demand exceeds {c} kWh and the battery is available, the controller may reduce output by {d}%; otherwise, output must remain unchanged. The analyst estimates a {e}% saving, but the estimate is not guaranteed. The manager approved the proposal, not its execution.').encode()
train=[doc(i) for i in range(300)]; test=[doc(i+1000) for i in range(1000)]; unseen=[doc(i+2000,True) for i in range(1000)]
dictb=b'\n'.join(train)[-len(n.REG):]
def zdict(x):
    c=zlib.compressobj(9,zdict=dictb); return c.compress(x)+c.flush()
def zddecode(x):
    d=zlib.decompressobj(zdict=dictb); return d.decompress(x)+d.flush()
methods={'raw':(lambda x:x,lambda x:x,0),'zlib9':(lambda x:zlib.compress(x,9),zlib.decompress,0),'zlib9_dict':(zdict,zddecode,len(zlib.compress(dictb,9))),'ncl':(n.encode,n.decode,len(zlib.compress(n.REG,9)))}
def run(xs):
    out={}
    for name,(enc,dec,overhead) in methods.items():
        ps=[enc(x) for x in xs]; assert all(dec(p)==x for p,x in zip(ps,xs)); vals=[]
        for _ in range(3):
            t=time.perf_counter(); tmp=[enc(x) for x in xs]; ys=[dec(p) for p in tmp]; vals.append((time.perf_counter()-t)*1000)
        out[name]={'payload_bytes':sum(map(len,ps)),'shared_compressed_bytes':overhead,'total_bytes':sum(map(len,ps))+overhead,'median_encode_decode_ms':round(statistics.median(vals),3),'roundtrip':len(xs)}
    return out
out={'train_documents':len(train),'dictionary_raw_bytes':len(dictb),'registry_raw_bytes':len(n.REG),'structured':run(test),'unseen_surface':run(unseen),'original_example':run([n.PARA]),'note':'Synthetic held-out values, not unseen schema for structured set; dictionary uses only generated training docs; templates fixed by prior example; codecs not production tuned; timings include encode+decode, not training or neural processing.'}
Path('/mnt/data/ncl_review_benchmark.json').write_text(json.dumps(out,indent=2)); print(json.dumps(out,indent=2))
