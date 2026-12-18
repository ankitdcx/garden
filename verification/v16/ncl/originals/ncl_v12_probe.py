"""Controlled-domain probe, not a neural benchmark or canonical GSL runtime.
Run python ncl_v12_probe.py. Standard library only.
"""
import re, random, time, statistics, json
from fractions import Fraction
from decimal import Decimal
from pathlib import Path
from dataclasses import dataclass

N=r'(?:[0-9]{1,5}\.[0-9]{2})'
RX=re.compile(rf'Plant ([A-Z][0-9]{{3}}): daily demand ({N}|unknown) kWh; daily threshold ({N}) kWh; baseline daily consumption ({N}) kWh; reduction ({N})%; valid exemption (yes|no|unknown)\.')

def cents(t):
    a,b=t.split('.'); return int(a)*100+int(b)

def parse(text):
    if len(text)>256: raise ValueError('length')
    m=RX.fullmatch(text)
    if not m: raise ValueError('grammar')
    ident,d,t,b,p,e=m.groups(); p=cents(p)
    if p>10000: raise ValueError('percentage')
    return ident,None if d=='unknown' else cents(d),cents(t),cents(b),p,e

# Strong generic hybrid: shared parser + exact arithmetic, no neural call.
def hybrid(text):
    _,d,t,b,p,e=parse(text)
    if e=='yes' or (d is not None and d<=t): return ('NOT_REQUIRED',None)
    if e=='unknown' or d is None: return ('UNKNOWN',None)
    return ('REQUIRED',Fraction(b*(10000-p),1000000))

# A candidate typed working IR. CLAIM and RULE here are labels, not a
# certification that the actual Garden runtime has accepted these objects.
@dataclass(frozen=True,slots=True)
class Value:
    amount:int|None
    unit:str
@dataclass(frozen=True,slots=True)
class Claim:
    site:str
    demand:Value
    threshold:Value
    baseline:Value
    percent:Value
    exemption:str
@dataclass(frozen=True,slots=True)
class Rule:
    scope:str
    condition:tuple
    conclusion:tuple
RULE=Rule('daily',('AND',('GT','demand','threshold'),('NOT','exemption')),('MUST','REDUCE','baseline','percent'))

def lower(text):
    i,d,t,b,p,e=parse(text)
    return Claim(i,Value(d,'kWh/day'),Value(t,'kWh/day'),Value(b,'kWh/day'),Value(p,'%'),e)

def evaluate(c):
    # Three-valued condition: false dominates unknown in conjunction.
    def ev(node):
        op,*a=node
        if op=='GT':
            x,y=(getattr(c,k).amount for k in a)
            return None if x is None or y is None else x>y
        if op=='NOT': return {'yes':False,'no':True,'unknown':None}[getattr(c,a[0])]
        if op=='AND':
            x,y=map(ev,a)
            return False if x is False or y is False else (None if x is None or y is None else True)
        raise ValueError('unsupported operator')
    z=ev(RULE.condition)
    if z is not True: return ('UNKNOWN' if z is None else 'NOT_REQUIRED',None)
    return ('REQUIRED',Fraction(c.baseline.amount*(10000-c.percent.amount),1000000))

def typed(text): return evaluate(lower(text))

def compiled(text):
    c=lower(text)
    d,t,b,p,e=c.demand.amount,c.threshold.amount,c.baseline.amount,c.percent.amount,c.exemption
    if e=='yes' or (d is not None and d<=t): return ('NOT_REQUIRED',None)
    if e=='unknown' or d is None: return ('UNKNOWN',None)
    return ('REQUIRED',Fraction(b*(10000-p),1000000))

def make(n,seed):
    r=random.Random(seed); data=[]; truth=[]
    def s(x):return f'{x//100}.{x%100:02}'
    for _ in range(n):
        t=r.randrange(0,20001); d=r.choice([t,max(0,t-1),t+1,r.randrange(0,25001),None]); b=r.randrange(0,50001); p=r.choice([0,10000,r.randrange(10001)]); e=r.choice(['yes','no','unknown'])
        text=f'Plant {r.choice("ABCD")}{r.randrange(1000):03}: daily demand {"unknown" if d is None else s(d)} kWh; daily threshold {s(t)} kWh; baseline daily consumption {s(b)} kWh; reduction {s(p)}%; valid exemption {e}.'
        # Independent truth table plus Decimal arithmetic, no parser used.
        demand_state='unknown' if d is None else ('above' if d>t else 'at_or_below')
        table={('above','no'):'REQUIRED',('above','yes'):'NOT_REQUIRED',('above','unknown'):'UNKNOWN',('at_or_below','no'):'NOT_REQUIRED',('at_or_below','yes'):'NOT_REQUIRED',('at_or_below','unknown'):'NOT_REQUIRED',('unknown','no'):'UNKNOWN',('unknown','yes'):'NOT_REQUIRED',('unknown','unknown'):'UNKNOWN'}
        outcome=table[demand_state,e]
        target=Fraction(Decimal(s(b))*(1-Decimal(s(p))/100)) if outcome=='REQUIRED' else None
        data.append(text);truth.append((outcome,target))
    return data,truth

def main():
    data,truth=make(20000,161226); arms={'hybrid':hybrid,'typed_interpreted':typed,'typed_compiled':compiled}
    result={'scope':'synthetic controlled language, pure rule evaluation, not neural or full GSL','records':len(data),'input_bytes':sum(len(t.encode()) for t in data),'seed':161226,'arms':{},'timing_excludes':'archive IO, external verification, neural processing and model training; includes parse and computation'}
    for k,f in arms.items():
        out=list(map(f,data)); result['arms'][k]={'correct':sum(a==b for a,b in zip(out,truth)), 'neural_calls':0,'timings_ms':[]}
    invalid=[data[0]+' extra','X'*257,'',data[0].replace('kWh','MW',1), re.sub(r'reduction [0-9.]+%', 'reduction 100.01%',data[0]), data[0].replace('valid exemption','exemption')]
    for k,f in arms.items():
        bad=0
        for t in invalid:
            try:f(t)
            except ValueError:bad+=1
        result['arms'][k]['malformed_rejected']=bad
    r=random.Random(1)
    for i in range(9):
        order=list(arms);r.shuffle(order)
        for k in order:
            f=arms[k]; start=time.perf_counter_ns(); out=list(map(f,data));elapsed=(time.perf_counter_ns()-start)/1e6
            assert out==truth
            result['arms'][k]['timings_ms'].append(round(elapsed,3))
    for a in result['arms'].values(): a['median_ms']=statistics.median(a['timings_ms'])
    result['status_counts']={s:sum(t[0]==s for t in truth) for s in ('REQUIRED','NOT_REQUIRED','UNKNOWN')}
    result['example']={'text':data[0],'result':str(truth[0])}
    dest=Path(__file__).with_name('ncl_v12_probe_results.json');dest.write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
if __name__=='__main__': main()
