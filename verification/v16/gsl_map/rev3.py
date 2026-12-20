"""MAP-001 r3. Small deterministic fixtures. No natural-language or authority engine."""
from dataclasses import dataclass, asdict
from fractions import Fraction as F
from itertools import product
import json
import mapping as m

def key(term,env=()):
    """Represent the typed unary fragment with binder positions and resolved IDs."""
    if len(env)>32:
        raise ValueError('binder budget')
    match term:
        case ('forall'|'exists') as op, str(name), str(sort), body:
            return (op,sort,key(body,((name,sort),)+env))
        case 'var',str(name),str(sort):
            for n,(v,t) in enumerate(env):
                if v==name:
                    if t!=sort: raise ValueError('type mismatch')
                    return ('bound',n,t)
            raise ValueError('unresolved variable')
        case 'ref',str(entity),str(sort) if entity and sort:
            return ('ref',entity,sort)
        case 'pred',str(symbol),arg if symbol:
            return ('pred',symbol,key(arg,env))
        case 'implies',a,b:
            return ('implies',key(a,env),key(b,env))
    raise ValueError('untyped expression')

def proposition(term,registry,scope):
    if not registry or not scope: raise ValueError('missing binding')
    return registry,scope,key(term)

@dataclass(frozen=True)
class Measure:
    space:str
    measure:str
    conditioning:str
    setting:str
    population:str
    period:str
    basis:str

def bounds(a,p,b,q,compatible):
    if (not isinstance(a,Measure) or a!=b or compatible is not True
        or not all(isinstance(x,str) and x.strip() and x!='UNKNOWN' for x in asdict(a).values())):
        return 'UNSUPPORTED_JOINT'
    return m.overlap(p,q,True)

def relative_spread(delta):
    if type(delta) not in (int,F) or not 0<=delta<1:raise ValueError('range')
    return 2*F(delta)/(1-delta)

def envelope(e0,steps):
    """Each step contains (certified sensitivity, local error bound)."""
    if type(e0) not in (F,int) or e0<0: return None
    for L,local in steps:
        if any(type(v) not in (F,int) or v<0 for v in (L,local)):return None
        e0=L*e0+local
    return e0

def replay(start,steps,domains,cap):
    """Pure integer example with separate domains at all boundaries."""
    if (type(cap) is not int or cap<0 or len(domains)!=len(steps)+1 or
        any(type(lo) is not int or type(hi) is not int or lo>hi for lo,hi in domains)):
        return 'INVALID',()
    trace=[]
    x=start
    for i,(lo,hi) in enumerate(domains):
        if type(x) is not int or not lo<=x<=hi:
            return 'OUT_OF_SCOPE',tuple(trace+[x])
        trace.append(x)
        if i<len(steps):
            if i>=cap:return 'INCOMPLETE',tuple(trace)
            if steps[i]=='double':x*=2
            elif steps[i]=='plus1':x+=1
            else:return 'OUT_OF_SCOPE',tuple(trace)
    return 'COMPLETE',tuple(trace)

def stratum(level,reads,quotes=()):
    """Only evaluation references descend. A quotation never evaluates its target."""
    if type(level) is not int or level<0:return 'MALFORMED'
    if any(r is None for r in reads):return 'INCOMPLETE'
    if any(type(r) is not int or r<0 for r in reads):return 'MALFORMED'
    if any(r>=level for r in reads):return 'UNGROUNDED'
    return 'WELL_STRATIFIED'

def fixed_forecast(response,domain,budget):
    """Finite response map. An exhaustive no-fixed-point result is scope-limited."""
    if not domain or len(set(domain))!=len(domain) or set(response)!=set(domain):
        return 'INCOMPLETE'
    if budget<len(domain) or any(y not in response for y in response.values()):
        return 'INCOMPLETE'
    found=tuple(x for x in domain if response[x]==x)
    return found or 'NO_STABLE_PREDICTION'

def compare(actual,expected,independence,required,qualified):
    """Independent reference coverage, never truth adjudication."""
    if (not required or expected is None or qualified is not True
        or any(independence.get(axis)!='INDEPENDENT' for axis in required)):
        return 'UNASSESSED'
    return 'MATCH' if type(actual)==type(expected) and actual==expected else 'MISMATCH'

def late(policy,occurred,arrived,watermark):
    if arrived<occurred: return 'CLOCK_UNRESOLVED'
    if occurred>watermark:return 'NORMAL'
    return {'STRICT':'QUARANTINE_HOLD','CORRECT':'INVALIDATE_REPLAY',
            'BRANCH':'FORK_HOLD'}.get(policy,'HOLD')

def fault_experiment():
    """One intended energy value and one intended time repeated in 24 contexts."""
    rows=[]
    for i in range(24):
        # integer watt-hours, seconds relative to UTC. Source oracle uses exact ratios.
        for mutation in ['none','unit','offset','both']:
            wh=1000*(i+1)
            local=36000+i
            expected=(F(wh,1000),local-19800)
            factor=1 if mutation in ('unit','both') else 1000
            offset=0 if mutation in ('offset','both') else 19800
            actual=(F(wh,factor),local-offset)
            # A second converter derives kWh via joules and time via minutes.
            # It consults the same corrupted unit/clock metadata.
            energy_j=wh*(3600 if factor==1000 else 3600000)
            offset_minutes=offset//60
            shared=(F(energy_j,3600000),local-60*offset_minutes)
            rows.append((mutation,actual,expected,shared))
    return {'controls':24,'mutated':72,
        'observed_mismatch_with_known_labels':sum(a!=b for _,a,b,_ in rows),
        'control_mismatches':sum(a!=b for k,a,b,_ in rows if k=='none'),
        'common_mode_mismatches':sum(a!=shared for _,a,_,shared in rows),
        'independent_verdict':compare(1,1,{'author':'SHARED'},['author'],True)}

def relative_grid():
    n=0
    for dx,x,y,z in product([F(0),F(1,10),F(1,2),F(3,4)],range(1,17),range(1,17),range(1,17)):
        if abs(x-z)<=dx*x and abs(y-z)<=dx*y:
            n+=1
            if F(abs(x-y),min(x,y))>relative_spread(dx):
                raise AssertionError((dx,x,y,z))
    return n

if __name__=='__main__':
    print(json.dumps({'faults':fault_experiment(),'relative_admissible_grid':relative_grid(),
                      'relative_tolerance_half_max_spread':str(relative_spread(F(1,2))),
                      'step_domain':replay(60,['double','double'],[(0,100)]*3,2),
                      'forecast':fixed_forecast({0:1,1:0},[0,1],2)},indent=2))
