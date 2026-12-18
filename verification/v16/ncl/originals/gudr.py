"""GUDR1 research codec. Python 3.10+, standard library. Byte-exact, bounded,
self-contained packets; no arbitrary code execution. Optional legacy GSL template
mode uses the immutable GUT1 registry in gsl_core_translator.py.
"""
import re, struct, zlib, bz2, lzma, sys, json, random, time, statistics
from pathlib import Path
try:
    import gsl_core_translator as gsl
except ImportError:
    gsl=None
MAGIC=b'GDR1'; LIMIT=8*1024*1024; ROWS=500_000; I64=2**63-1
MODES=['RAW','ZLIB','BZIP2','LZMA','REPEAT','TEXT_RANGE','U32_RANGE','TABLE','GSL_TEMPLATE']
SEPS=[b',',b', ',b'\n',b' ']; NUM=re.compile(rb'-?(?:0|[1-9][0-9]*)'); SLOT=re.compile(rb'-?[0-9]+')

def uv(n):
    if not 0<=n<2**64: raise ValueError('uint64')
    out=bytearray()
    while n>=128: out.append((n&127)|128); n>>=7
    out.append(n); return bytes(out)
def sv(n):
    if not -2**63<=n<=I64: raise ValueError('int64')
    return uv((n<<1)^(n>>63))
def blob(x): return uv(len(x))+x
class Reader:
    def __init__(self,b): self.b=b; self.p=0
    def take(self,n):
        if n<0 or n>LIMIT or self.p+n>len(self.b): raise ValueError('truncated/oversized field')
        x=self.b[self.p:self.p+n]; self.p+=n; return x
    def u(self):
        x=0
        for i in range(10):
            a=self.take(1)[0]; x|=(a&127)<<(7*i)
            if a<128:
                if x>=2**64 or (i and not a): raise ValueError('invalid varint')
                return x
        raise ValueError('invalid varint')
    def s(self):
        x=self.u(); return (x>>1)^-(x&1)
    def blob(self): return self.take(self.u())
    def end(self):
        if self.p!=len(self.b): raise ValueError('trailing bytes')
def count(n):
    if not 1<=n<=ROWS: raise ValueError('row bound')
    return n
def intbytes(b):
    if len(b)>20 or not NUM.fullmatch(b): raise ValueError('not canonical integer')
    x=int(b)
    if not -2**63<=x<=I64 or str(x).encode()!=b: raise ValueError('int bounds/canonical')
    return x
def progression(a):
    if len(a)<2: return None
    s=a[1]-a[0]
    if not -2**63<=s<=I64: return None
    return (a[0],s) if all(x==a[0]+i*s for i,x in enumerate(a)) else None
def seq(a,s,n):
    count(n)
    if not -2**63<=a+s*(n-1)<=I64: raise ValueError('range overflow')
    return range(a,a+s*n,s) if s else (a for _ in range(n))
def packet(mode,payload,raw):
    return MAGIC+bytes([mode])+uv(len(raw))+struct.pack('<I',zlib.crc32(raw))+payload

def candidates(b,strong=True):
    yield 0,b
    yield 1,zlib.compress(b,9 if strong else 3)
    if strong:
        yield 2,bz2.compress(b); yield 3,lzma.compress(b,preset=3)
    n=len(b)
    if n>=2:
        # Bounded candidate search; exact verification before encoding.
        start=1; prefix=b[:min(16,n)]
        for _ in range(24):
            p=b.find(prefix,start)
            if p<0: break
            if n%p==0 and p<=n//2 and b[:p]*(n//p)==b:
                yield 4,uv(n//p)+blob(b[:p]); break
            start=p+1
    if n>=4 and b[:1] in b'-0123456789':
        for i,sep in enumerate(SEPS):
            if b.count(sep)<2 or b.count(sep)>=ROWS: continue
            try:
                xs=[intbytes(x) for x in b.split(sep)]; pr=progression(xs)
                if pr: yield 5,bytes([i])+uv(len(xs))+sv(pr[0])+sv(pr[1])
            except ValueError: pass
    if n>=12 and n%4==0 and n//4<=ROWS:
        a,c=struct.unpack_from('<II',b); s=c-a
        if all(v==a+i*s for i,(v,) in enumerate(struct.iter_unpack('<I',b))):
            yield 6,uv(n//4)+uv(a)+sv(s)
    # Self-contained learned numeric-row template. Exact LF delimiters required.
    if b.endswith(b'\n') and 3<=b.count(b'\n')<=ROWS:
        lines=b[:-1].split(b'\n'); first=lines[0]
        if len(first)<=4096:
            parts=SLOT.split(first); k=len(parts)-1
            if 1<=k<=32 and len(lines)*k<=ROWS:
                cols=[[] for _ in range(k)]
                try:
                    for line in lines:
                        if SLOT.split(line)!=parts: raise ValueError('shape')
                        for col,x in zip(cols,SLOT.findall(line)): col.append(intbytes(x))
                    out=bytearray(uv(len(lines))+uv(k)+b''.join(blob(p) for p in parts))
                    for col in cols:
                        pr=progression(col)
                        if pr: out.extend(b'\0'+sv(pr[0])+sv(pr[1]))
                        else: out.extend(b'\1'+b''.join(sv(v) for v in col))
                    yield 7,bytes(out)
                except ValueError: pass
    if gsl and n<=gsl.MAX and b' owns a ' in b:
        p=gsl.encode(b)
        if p.startswith(b'GUT1\1'): yield 8,p

def encode(b,strong=True):
    if not isinstance(b,bytes) or len(b)>LIMIT: raise ValueError('bounded bytes required')
    mode,p=min(candidates(b,strong),key=lambda x:len(x[1]))
    return packet(mode,p,b)
def header(p):
    if len(p)>LIMIT+32 or not p.startswith(MAGIC): raise ValueError('packet')
    r=Reader(p[4:]); mode=r.take(1)[0]; n=r.u(); crc=struct.unpack('<I',r.take(4))[0]
    if n>LIMIT or mode>=len(MODES): raise ValueError('header')
    return mode,n,crc,r.b[r.p:]
def compressed(mode,b,n):
    if mode==1:
        d=zlib.decompressobj(); x=d.decompress(b,n+1)
        if not d.eof or d.unconsumed_tail or d.unused_data: raise ValueError('compressed frame')
    else:
        d=bz2.BZ2Decompressor() if mode==2 else lzma.LZMADecompressor(memlimit=128*1024*1024)
        x=d.decompress(b,max_length=n+1)
        if not d.eof or d.unused_data: raise ValueError('compressed frame')
    return x

def range_fields(mode,b):
    r=Reader(b); sep=r.take(1)[0] if mode==5 else None
    if sep is not None and sep>=len(SEPS): raise ValueError('separator')
    n=count(r.u()); a=r.s() if mode==5 else r.u(); s=r.s(); r.end()
    end=a+(n-1)*s
    if mode==6 and not (0<=min(a,end)<=max(a,end)<2**32): raise ValueError('u32 range')
    if mode==5 and not -2**63<=end<=I64: raise ValueError('range')
    return sep,n,a,s

def table_fields(b):
    r=Reader(b); n=count(r.u()); k=r.u()
    if not 1<=k<=32 or n*k>ROWS: raise ValueError('table bounds')
    parts=[r.blob() for _ in range(k+1)]; cols=[]
    for _ in range(k):
        tag=r.take(1)[0]
        if tag==0:
            a,s=r.s(),r.s(); seq(a,s,n); cols.append((a,s))
        elif tag==1: cols.append([r.s() for _ in range(n)])
        else: raise ValueError('column tag')
    r.end(); return n,parts,cols

def decode(p):
    mode,n,crc,b=header(p); r=Reader(b)
    try:
        if mode==0: x=b
        elif mode in (1,2,3): x=compressed(mode,b,n)
        elif mode==4:
            k=r.u(); pat=r.blob(); r.end()
            if not pat or k*len(pat)!=n: raise ValueError('repeat bounds')
            x=pat*k
        elif mode in (5,6):
            sep,k,a,s=range_fields(mode,b)
            if mode==6:
                if 4*k!=n: raise ValueError('range size')
                x=b''.join(struct.pack('<I',v) for v in seq(a,s,k))
            else:
                out=bytearray()
                for i,v in enumerate(seq(a,s,k)):
                    out.extend((SEPS[sep] if i else b'')+str(v).encode())
                    if len(out)>n: raise ValueError('range size')
                x=bytes(out)
        elif mode==7:
            k,parts,cols=table_fields(b); out=bytearray()
            for i in range(k):
                for j,col in enumerate(cols):
                    out.extend(parts[j]); out.extend(str(col[0]+i*col[1] if isinstance(col,tuple) else col[i]).encode())
                    if len(out)>n: raise ValueError('table size')
                out.extend(parts[-1]+b'\n')
                if len(out)>n: raise ValueError('table size')
            x=bytes(out)
        elif mode==8:
            if not gsl: raise ValueError('GUT1 registry unavailable')
            x=gsl.decode(b)
        else: raise ValueError('mode')
    except (zlib.error,lzma.LZMAError,OSError,EOFError,struct.error) as e: raise ValueError('invalid payload') from e
    if len(x)!=n or zlib.crc32(x)!=crc: raise ValueError('length/checksum mismatch')
    return x

def direct_sum(p,column=None,*,trusted=False):
    """Exact arithmetic only on declared range/table formats. Untrusted input
    requires full decode/check first; CRC is not authentication. For a trusted
    already-validated immutable packet, no materialization is needed."""
    if not trusted: decode(p)
    mode,n,crc,b=header(p)
    if mode in (5,6):
        _,k,a,s=range_fields(mode,b); return k*(2*a+(k-1)*s)//2
    if mode==7 and column is not None:
        k,parts,cols=table_fields(b)
        if not 0<=column<len(cols): raise ValueError('column')
        c=cols[column]; return k*(2*c[0]+(k-1)*c[1])//2 if isinstance(c,tuple) else sum(c)
    raise ValueError('no supported direct sum for chosen representation')

def demo():
    rng=random.Random(20261216)
    para=b'Mira owns a bakery in Pune. The bakery opens at 7 am. It employs 12 workers. It produces 240 loaves per day. Each loaf sells for 40 rupees.'
    cases={'paragraph':para,'irregular_text':b'The wind changed abruptly; perhaps it was nothing. I left the window open, then regretted it.\n', 'unicode_emoji':('नमस्ते 🌱 café!\n'*1000).encode(), 'integer_text':b', '.join(str(i).encode() for i in range(1,100001)), 'binary_u32':b''.join(struct.pack('<I',i) for i in range(100000)), 'numeric_logs':b''.join(f'id={i} temp={20+i*2} count={100-i}\n'.encode() for i in range(10000)), 'image_pixels':b'\xff\x00\x00'*100000, 'audio_pcm':b'\0\0'*100000,'program_code':b'def f(x):\n    return x*x+1\n'*1000,'random_bytes':rng.randbytes(65536),'compressed_bytes':zlib.compress(rng.randbytes(65536))}
    result=[]
    for name,b in cases.items():
        t=time.perf_counter(); p=encode(b); enc=time.perf_counter()-t
        t=time.perf_counter(); x=decode(p); dec=time.perf_counter()-t; assert x==b
        base={'zlib':len(zlib.compress(b,9)),'bzip2':len(bz2.compress(b)),'lzma':len(lzma.compress(b,preset=3)),'raw':len(b)}
        mode=MODES[header(p)[0]]; row={'case':name,'raw':len(b),'packet':len(p),'mode':mode,'baselines':base,'best_baseline':min(base.values()),'encode_ms':round(enc*1000,3),'decode_ms':round(dec*1000,3),'exact':True}
        if mode in ('TEXT_RANGE','U32_RANGE','TABLE'):
            v=direct_sum(p,1 if mode=='TABLE' else None, trusted=True)
            expected={'integer_text':sum(range(1,100001)),'binary_u32':sum(range(100000)),'numeric_logs':sum(20+2*i for i in range(10000))}[name]; assert v==expected; row['direct_sum']=v
        result.append(row)
    for i in range(1000):
        b=rng.randbytes(rng.randrange(0,2048)) if i%2 else rng.choice([b'abc',b'\0',b'\xff\x10'])*rng.randrange(0,1000)
        p=encode(b,strong=False); assert decode(p)==b; assert len(p)<=len(b)+13
    # Independently checked structured cases; retain exact spelling on fallback.
    for i in range(100):
        a=rng.randrange(-10000,10000); step=rng.randrange(-20,21); n=rng.randrange(3,200)
        vals=[a+j*step for j in range(n)]; b=b', '.join(str(v).encode() for v in vals)
        p=encode(b,strong=False); assert decode(p)==b
        if header(p)[0]==5: assert direct_sum(p,trusted=True)==sum(vals)
        b=b''.join(f'id={j} value={v}\n'.encode() for j,v in enumerate(vals)); p=encode(b,strong=False); assert decode(p)==b
        if header(p)[0]==7: assert direct_sum(p,1,trusted=True)==sum(vals)
    raw=cases['integer_text']; p=encode(raw); ordinary=lzma.compress(raw,preset=3); decode(p)
    def timing(f):
        samples=[]
        for _ in range(11):
            t=time.perf_counter_ns(); assert f()==5000050000; samples.append(time.perf_counter_ns()-t)
        return statistics.median(samples)/1e6
    query={'functional_validated_packet_ms':timing(lambda:direct_sum(p,trusted=True)), 'lzma_decode_and_parse_ms':timing(lambda:sum(map(int,lzma.decompress(ordinary).split(b', ')))), 'conventional_range_formula_ms':timing(lambda:100000*100001//2)}
    malformed=0
    for p in (b'', b'GDR1\xff', encode(b'abc')[:-1],encode(b'abc')+b'x',packet(4,uv(2**64-1)+blob(b'x'),b'x'),packet(5,b'\x00'+uv(ROWS+1)+sv(0)+sv(1),b'x')):
        try: decode(p)
        except ValueError: malformed+=1
        else: raise AssertionError('bad packet accepted')
    return {'cases':result,'random_roundtrips':1000,'structured_roundtrips':200,'query_median_ms':query,'malformed_rejected':malformed,'original_paragraph':para.decode(),'decoded_paragraph':decode(encode(para)).decode(),'scope':'synthetic; strong selector uses standard codecs plus functional candidates; registry/code overhead excluded, packet framing included'}
if __name__=='__main__':
    a=sys.argv[1:]
    if not a or a==['demo']: print(json.dumps(demo(),indent=2))
    elif len(a)==3 and a[0] in ('encode','decode'): Path(a[2]).write_bytes((encode if a[0]=='encode' else decode)(Path(a[1]).read_bytes()))
    else: raise SystemExit('Usage: gudr.py [demo|encode INPUT OUTPUT|decode INPUT OUTPUT]')
