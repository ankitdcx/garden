"""GSL-UT research prototype; standard library only. Not a GSL compiler.
Usage: python gsl_core_translator.py [demo|test|encode INPUT OUTPUT|decode INPUT OUTPUT|interpret INPUT].
Wire version GUT1 fixes this codebook. Source claims are not verified facts.
"""
import re, zlib, json, random, sys
from dataclasses import dataclass

OBJECTS = ('TIME','SPACE','THING','EVENT','ACTION','AGENCY','RULE','VALUE','CONTEXT','CLAIM')
RELATIONS = ('identifies','causes','governs','values','frames','acts','obeys','assesses','contextualizes','controls','partOf','dependsOn','owns','delegates','references','derivedFrom','equivalentTo','contradicts','supports','blocks','hasHypothesis','supersedes','conflictsWith','originatesFrom')
MAGIC=b'GUT1'
MAX=1_000_000
@dataclass(frozen=True)
class Template:
    pattern: bytes
    surface: bytes
    kinds: str
    predicate: str
    types: tuple

# Domain predicates are not additions to the canonical relation registry.
# Slots retain exact spelling. Numeric slots accept canonical unsigned decimals only.
NAME=rb'([A-Z][A-Za-z-]{0,39})'
NUM=rb'(0|[1-9][0-9]{0,8})'
WORD=rb'([A-Za-z][A-Za-z-]{0,39})'
TEMPLATES=(
 Template(NAME+rb' owns a '+WORD+rb' in '+NAME+rb'\.', b'%s owns a %s in %s.', 'sss', 'owns', ('THING','THING','SPACE')),
 Template(rb'The '+WORD+rb' opens at '+NUM+rb' am\.', b'The %s opens at %s am.', 'sn', 'openingTime', ('THING','TIME')),
 Template(rb'It employs '+NUM+rb' workers\.', b'It employs %s workers.', 'n', 'employeeCount', ('VALUE',)),
 Template(rb'It produces '+NUM+rb' '+WORD+rb' per day\.', b'It produces %s %s per day.', 'ns', 'productionRate', ('VALUE','THING')),
 Template(rb'Each '+WORD+rb' sells for '+NUM+rb' rupees\.', b'Each %s sells for %s rupees.', 'sn', 'salePrice', ('THING','VALUE')),
)

def vint(n):
    if n<0: raise ValueError('negative')
    out=bytearray()
    while n>=128: out.append((n&127)|128); n>>=7
    out.append(n); return bytes(out)

def readv(data,p):
    n=0
    for i in range(5):
        if p>=len(data): raise ValueError('truncated varint')
        x=data[p]; p+=1; n|=(x&127)<<(7*i)
        if x<128:
            if i and x==0: raise ValueError('noncanonical varint')
            return n,p
    raise ValueError('oversize varint')

def blob(s): return vint(len(s))+s

def readblob(d,p):
    n,p=readv(d,p)
    if n>MAX or p+n>len(d): raise ValueError('invalid blob')
    return d[p:p+n],p+n

def segments(data):
    # Exact byte partition; unfamiliar punctuation, Unicode and layouts fall back.
    # Include one ASCII space in each preceding sentence when present.
    for m in re.finditer(rb'[^.!?\n]*[.!?](?: )?|[^.!?\n]+|\n',data):
        s=m.group(); found=False
        for i,t in enumerate(TEMPLATES,1):
            tail=s.endswith(b' '); body=s[:-1] if tail else s
            a=re.fullmatch(t.pattern,body)
            if a:
                yield i, a.groups(), tail; found=True; break
        if not found: yield 0,(s,),False

def encode(data):
    if not isinstance(data,bytes) or len(data)>MAX: raise ValueError('expected bounded bytes')
    out=bytearray(MAGIC+b'\x01')
    for i,args,tail in segments(data):
        out.append(i | (0x80 if tail else 0))
        if not i: out.extend(blob(args[0])); continue
        for k,a in zip(TEMPLATES[i-1].kinds,args):
            out.extend(vint(int(a)) if k=='n' else blob(a))
    raw=MAGIC+b'\x00'+data
    return bytes(out) if len(out)<len(raw) else raw

def records(packet):
    if not packet.startswith(MAGIC) or len(packet)<5 or len(packet)>MAX+5: raise ValueError('invalid packet')
    if packet[4]==0:
        yield from segments(packet[5:]); return
    if packet[4]!=1: raise ValueError('unknown mode')
    p=5
    while p<len(packet):
        code=packet[p]; p+=1; i=code&127; tail=bool(code&128)
        if i==0:
            if tail: raise ValueError('raw flag')
            a,p=readblob(packet,p); yield 0,(a,),False; continue
        if i>len(TEMPLATES): raise ValueError('unknown template')
        t=TEMPLATES[i-1]; args=[]
        for k in t.kinds:
            if k=='n':
                a,p=readv(packet,p); args.append(str(a).encode())
            else:
                a,p=readblob(packet,p); args.append(a)
        m=re.fullmatch(t.pattern,t.surface%tuple(args))
        if not m or m.groups()!=tuple(args): raise ValueError('invalid arguments')
        yield i,tuple(args),tail

def decode(packet):
    if packet.startswith(MAGIC+b'\x00') and len(packet)<=MAX+5: return packet[5:]
    out=bytearray()
    for i,args,tail in records(packet):
        out.extend((TEMPLATES[i-1].surface%args + (b' ' if tail else b'')) if i else args[0])
        if len(out)>MAX: raise ValueError('output limit')
    return bytes(out)

def semantic_view(packet):
    # Source-derived claim candidates, not verified facts. No effectful execution.
    out=[]
    def claim(pred, args, i, qualifiers=None):
        out.append({'object':'CLAIM','predicate':pred,'relation_kind':'core' if pred in RELATIONS else 'domain',
                    'args':args,'source_template':i,'status':'source_assertion_unverified',
                    'qualifiers':qualifiers or {}})
    for i,args,tail in records(packet):
        if not i: out.append({'raw':args[0].decode('utf8','backslashreplace')}); continue
        t=TEMPLATES[i-1]
        v=[int(a) if k=='n' else a.decode() for k,a in zip(t.kinds,args)]
        if i==1:
            claim('owns',[('THING',v[0]),('THING',v[1])],i)
            claim('locatedIn',[('THING',v[1]),('SPACE',v[2])],i)
        elif i==2:
            claim('openingTime',[('THING',v[0]),('TIME',v[1])],i,{'meridiem':'am','timezone':'unknown'})
        elif i==3:
            claim('employeeCount',[('VALUE',v[0])],i,{'subject':'It (unresolved)','unit':'workers'})
        elif i==4:
            claim('productionRate',[('VALUE',v[0]),('THING',v[1])],i,{'subject':'It (unresolved)','period':'day'})
        elif i==5:
            claim('salePrice',[('THING',v[0]),('VALUE',v[1])],i,{'unit':'rupees per item'})
    return out

PARAGRAPHS=(
 'Mira owns a bakery in Pune. The bakery opens at 7 am. It employs 12 workers. It produces 240 loaves per day. Each loaf sells for 40 rupees.',
 'Nina owns a workshop in Jaipur. The workshop opens at 9 am. It employs 18 workers. It produces 90 lamps per day. Each lamp sells for 350 rupees.',
 'Arun owns a cafe in Kochi. The cafe opens at 8 am. It employs 6 workers. It produces 120 sandwiches per day. Each sandwich sells for 80 rupees.',
 'Leena owns a factory in Surat. The factory opens at 6 am. It employs 40 workers. It produces 500 shirts per day. Each shirt sells for 250 rupees.',
)

def test():
    rng=random.Random(8127)
    cases=[p.encode() for p in PARAGRAPHS]+[b'',b'...?!\x00',b'It employs 001 workers.', 'नमस्ते 🌱\r\n café'.encode(), b'It employs 9 workers.  It employs 10 workers.\n',b'\xff\x00\r\n', b'It produces 10.5 chairs per day.']
    for i in range(1000):
        cases.append(rng.randbytes(rng.randrange(0,600)))
        cases.append(f'It employs {rng.randrange(1000000)} workers. It produces {rng.randrange(1000000)} chairs per day.'.encode())
    for s in cases:
        e=encode(s); assert decode(e)==s; assert len(e)<=len(s)+5
    for bad in (b'',MAGIC+b'\x03',MAGIC+b'\x01\x7f',MAGIC+b'\x01\x03\x80'):
        try: decode(bad)
        except ValueError: pass
        else: raise AssertionError('malformed packet accepted')
    return len(cases)

def main():
    rng=random.Random(20261216); p=rng.choice(PARAGRAPHS).encode(); packet=encode(p)
    codebook=json.dumps([{'pattern':t.pattern.decode(),'surface':t.surface.decode(),'kinds':t.kinds,'predicate':t.predicate,'types':t.types} for t in TEMPLATES],separators=(',',':')).encode()
    print(json.dumps({'original':p.decode(),'decoded':decode(packet).decode(),'exact':decode(packet)==p,'raw_bytes':len(p),'packet_bytes':len(packet),'zlib_bytes':len(zlib.compress(p,9)),'template_registry_json_bytes':len(codebook),'registry_zlib_bytes':len(zlib.compress(codebook,9)),'packet_hex':packet.hex(),'records':[ [i,[a.decode('utf8','backslashreplace') for a in args],tail] for i,args,tail in records(packet)],'semantic_view':semantic_view(packet),'roundtrip_cases':test()},indent=2))
if __name__=='__main__':
    from pathlib import Path
    argv=sys.argv[1:]
    if not argv or argv==['demo']: main()
    elif argv in (['test'],['--test']): print(f'{test()} round-trip cases passed')
    elif len(argv)==3 and argv[0] in ('encode','decode'):
        transform=encode if argv[0]=='encode' else decode
        Path(argv[2]).write_bytes(transform(Path(argv[1]).read_bytes()))
    elif len(argv)==2 and argv[0]=='interpret':
        print(json.dumps(semantic_view(Path(argv[1]).read_bytes()),indent=2))
    else: raise SystemExit(__doc__)

