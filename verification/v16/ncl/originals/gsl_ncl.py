"""GSL-NCL v0.2 experimental reversible frame codec, not canonical GSL or a neural model.
Python standard library. Run: python gsl_ncl.py [demo|test|encode IN OUT|decode IN OUT]
All frame semantics are source assertions, not verified facts. No external effects.
"""
import re, json, hashlib, zlib, bz2, lzma, random, sys
from fractions import Fraction
from pathlib import Path
from dataclasses import dataclass
OBJECTS=('TIME','SPACE','THING','EVENT','ACTION','AGENCY','RULE','VALUE','CONTEXT','CLAIM')
RELATIONS=('identifies','causes','governs','values','frames','acts','obeys','assesses','contextualizes','controls','partOf','dependsOn','owns','delegates','references','derivedFrom','equivalentTo','contradicts','supports','blocks','hasHypothesis','supersedes','conflictsWith','originatesFrom')
MAX=1_000_000; MAXFIELD=4096; MAXDIG=64
MAGIC=b'NCL2'
N=rb'([+-]?[0-9]{1,32}(?:\.[0-9]{1,32})?)'
S=rb'([A-Za-z][A-Za-z0-9 -]{0,79}?)'
D=rb'([0-9]{1,2} [A-Za-z]+ [0-9]{4})'
U=rb'([A-Za-z][A-Za-z0-9/]{0,15})'
@dataclass(frozen=True)
class Template:
    name:str; pattern:bytes; surface:bytes; kinds:str; slots:tuple
T=(
Template('REPORT_PAIR', b'On '+D+b', the '+S+b' reported '+N+b' '+U+b' at '+S+b', while the '+S+b' reported '+N+b' '+U+rb'\.', b'On %s, the %s reported %s %s at %s, while the %s reported %s %s.', 'ssnsssns', ('date','source1','value1','unit1','site','source2','value2','unit2')),
Template('CONDITIONAL_PERMISSION',b'If '+S+b' exceeds '+N+b' '+U+b' and the '+S+b' is available, the '+S+b' may reduce '+S+b' by '+N+rb'%; otherwise, '+S+rb' must remain unchanged\.', b'If %s exceeds %s %s and the %s is available, the %s may reduce %s by %s%%; otherwise, %s must remain unchanged.', 'snssssns',('metric','threshold','unit','resource','actor','target','percent','otherwise_target')),
Template('UNCERTAIN_ESTIMATE',b'The '+S+b' estimates a '+N+b'% '+S+rb', but the estimate is not guaranteed\.',b'The %s estimates a %s%% %s, but the estimate is not guaranteed.','sns',('source','percent','metric')),
Template('APPROVAL_EXCLUSION',b'The '+S+b' approved the '+S+b', not its '+S+rb'\.',b'The %s approved the %s, not its %s.','sss',('actor','object','excluded')),
)
REG=json.dumps({'objects':OBJECTS,'relations':RELATIONS,'templates':[(x.name,x.pattern.decode(),x.surface.decode(),x.kinds,x.slots) for x in T],'numeric':'sign, whole_width, scale, coefficient; unsigned canonical base128'},separators=(',',':')).encode()
ROOT=hashlib.sha256(REG).digest()
# Exact synthetic test paragraph; no assertions about real entities.
PARA=(b'On 3 March 2025, the sensor reported 72.50 kWh at Plant A, while the operator reported 70 kWh. '
 b'If demand exceeds 80 kWh and the battery is available, the controller may reduce output by 10%; otherwise, output must remain unchanged. '
 b'The analyst estimates a 15% saving, but the estimate is not guaranteed. '
 b'The manager approved the proposal, not its execution.')
def v(n):
    if not isinstance(n,int) or n<0 or n.bit_length()>224: raise ValueError('integer range')
    b=bytearray()
    while n>=128: b.append((n&127)|128); n>>=7
    b.append(n); return bytes(b)
def rv(b,p):
    n=0
    for i in range(32):
        if p>=len(b): raise ValueError('truncated integer')
        x=b[p]; p+=1; n|=(x&127)<<(7*i)
        if x<128:
            if i and x==0: raise ValueError('noncanonical integer')
            return n,p
    raise ValueError('integer range')
def blob(x): return v(len(x))+x
def rb(b,p,limit=MAX):
    n,p=rv(b,p)
    if n>limit or p+n>len(b): raise ValueError('bad length')
    return b[p:p+n],p+n

def num(x):
    if not re.fullmatch(N,x): raise ValueError('number grammar')
    sign=0
    if x[:1] in (b'+',b'-'): sign=1 if x[:1]==b'+' else 2; x=x[1:]
    whole,_,frac=x.partition(b'.')
    return sign,len(whole),len(frac),int(whole+frac)
def numwire(x):
    a,w,s,c=num(x); return bytes([a])+v(w)+v(s)+v(c)
def numtext(a,w,s,c):
    if a not in (0,1,2) or not 1<=w<=32 or not 0<=s<=32 or c>=10**(w+s): raise ValueError('number shape')
    t=str(c).zfill(w+s).encode(); return (b'',b'+',b'-')[a]+(t[:-s]+b'.'+t[-s:] if s else t)
def rnum(b,p):
    if p>=len(b): raise ValueError('truncated sign')
    a=b[p]; w,p=rv(b,p+1); s,p=rv(b,p); c,p=rv(b,p); return numtext(a,w,s,c),p

def partition(x):
    parts=re.split(rb'(?<=[.!?])(?=\s|$)',x)
    for s in parts:
        if not s: continue
        gap=s.startswith(b' '); body=s[1:] if gap else s
        for i,t in enumerate(T,1):
            m=re.fullmatch(t.pattern,body)
            if m and t.surface%m.groups()==body:
                yield i,gap,m.groups(); break
        else: yield 0,False,(s,)
def render(i,gap,a): return (b' ' if gap else b'')+T[i-1].surface%a if i else a[0]
def encode(x):
    if not isinstance(x,bytes) or len(x)>MAX: raise ValueError('input size')
    records=list(partition(x)); p=bytearray(MAGIC+ROOT+b'\x01')
    for i,gap,a in records:
        p.append(i|(128 if gap else 0))
        if not i: p.extend(blob(a[0])); continue
        for k,s in zip(T[i-1].kinds,a): p.extend(numwire(s) if k=='n' else blob(s))
    raw=MAGIC+ROOT+b'\x00'+x
    return bytes(p) if len(p)<len(raw) else raw

def records(p):
    if len(p)<37 or len(p)>MAX+37 or p[:4]!=MAGIC or p[4:36]!=ROOT: raise ValueError('header or registry')
    if p[36]==0: yield 0,False,(p[37:],); return
    if p[36]!=1: raise ValueError('mode')
    pos=37
    while pos<len(p):
        c=p[pos]; pos+=1; i=c&127; gap=bool(c&128)
        if i==0:
            if gap: raise ValueError('raw flag')
            a,pos=rb(p,pos); yield 0,False,(a,); continue
        if i>len(T): raise ValueError('unknown frame')
        t=T[i-1]; a=[]
        for k in t.kinds:
            s,pos=rnum(p,pos) if k=='n' else rb(p,pos,MAXFIELD); a.append(s)
        a=tuple(a); m=re.fullmatch(t.pattern,t.surface%a)
        if not m or m.groups()!=a: raise ValueError('invalid frame slots')
        yield i,gap,a

def decode(p):
    out=bytearray()
    for i,gap,a in records(p):
        out.extend(render(i,gap,a))
        if len(out)>MAX: raise ValueError('output size')
    return bytes(out)
def numeric(x):
    a,w,s,c=num(x); return Fraction((-1 if a==2 else 1)*c,10**s)

def inspect(p):
    """Frame-level provenance; semantic interpretation is a bounded template hypothesis."""
    out=[]; offset=0
    for i,gap,a in records(p):
        surf=render(i,gap,a); span=[offset,offset+len(surf)]; offset+=len(surf)
        if not i: out.append({'frame':'RAW','span':span,'semantic_status':'UNKNOWN'}); continue
        t=T[i-1]; fields={k:s.decode() for k,s in zip(t.slots,a)}
        nums={key:str(numeric(s)) for key,k,s in zip(t.slots,t.kinds,a) if k=='n'}
        obj={1:['TIME','THING','SPACE','VALUE','CLAIM'],2:['RULE','VALUE','THING','ACTION','CONTEXT'],3:['THING','CLAIM','VALUE'],4:['THING','ACTION','CLAIM']}[i]
        # These interpretations are intentionally conservative; no actual GSL compiler invoked.
        notes={1:'Two attributed reports; matching measured subject/time/scope not established. No contradiction or verified measurement inferred.',2:'Conditional permission and alternative obligation; no action authorization or execution inferred.',3:'Attributed estimate, explicitly not guaranteed.',4:'Reported approval of proposal; exclusion of execution approval is not an authority grant.'}[i]
        out.append({'frame':t.name,'source_span_bytes':span,'objects':obj,'fields':fields,'exact_numbers':nums,'semantic_status':'SOURCE_ASSERTION_CANDIDATE','notes':notes})
    return out

def receipt(x,p):
    y=decode(p); frames=inspect(p)
    assert x==y
    return {'registry_sha256':ROOT.hex(),'source_sha256':hashlib.sha256(x).hexdigest(),'decoded_sha256':hashlib.sha256(y).hexdigest(),'exact_byte_comparison':x==y,'source_bytes':len(x),'packet_bytes':len(p),'frame_count':len(frames),'frames':frames,'semantic_equivalence':'UNKNOWN beyond template-level candidate interpretations','authority':'NO_EFFECTS','neural_compute_saving':'UNTESTED'}

def test():
    rng=random.Random(416); cases=[PARA,b'',b'\xff\r\n', 'हिन्दी café 😀\n'.encode(), b'Unfamiliar text.  Multiple spaces!\n',b'The analyst estimates a -0.00% saving, but the estimate is not guaranteed.']
    for i in range(1000):
        cases.append(rng.randbytes(rng.randrange(0,400)))
        n=('%s%03d.%02d'%(rng.choice(['','+','-']),rng.randrange(1000),rng.randrange(100))).encode()
        cases.append(b'The analyst estimates a '+n+b'% saving, but the estimate is not guaranteed.')
        cases.append(b'Unknown prefix. '+PARA+b'\n'+rng.randbytes(rng.randrange(0,40)))
        assert numtext(*num(n))==n
    for x in cases:
        p=encode(x); assert decode(p)==x; assert len(p)<=len(x)+37
    bad=[b'',MAGIC+bytes(32)+b'\0',MAGIC+ROOT+b'\x09',MAGIC+ROOT+b'\x01\x7f',MAGIC+ROOT+b'\x01\x03\x80',MAGIC+ROOT+b'\x01\x80',MAGIC+ROOT+b'\x01\x00\xff']
    for p in bad:
        try: decode(p)
        except ValueError: pass
        else: raise AssertionError('bad packet accepted')
    return {'round_trips':len(cases),'numeric_lexical_round_trips':1000,'malformed_packets_rejected':len(bad)}
def main():
    p=encode(PARA); r=receipt(PARA,p); r.update({'original':PARA.decode(),'decoded':decode(p).decode(),'packet_hex':p.hex(),'baseline_bytes':{'raw':len(PARA),'zlib9':len(zlib.compress(PARA,9)),'bzip2':len(bz2.compress(PARA)),'lzma':len(lzma.compress(PARA))},'registry_bytes':len(REG),'registry_zlib9_bytes':len(zlib.compress(REG,9)),'tests':test()})
    print(json.dumps(r,indent=2,ensure_ascii=False))
if __name__=='__main__':
    a=sys.argv[1:]
    if not a or a==['demo']:main()
    elif a==['test']:print(test())
    elif len(a)==3 and a[0] in ('encode','decode'):Path(a[2]).write_bytes((encode if a[0]=='encode' else decode)(Path(a[1]).read_bytes()))
    else:raise SystemExit(__doc__)
