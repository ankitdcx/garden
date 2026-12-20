"""Pure, finite examples for MAP-001 revision 4. No effect authority."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from graphlib import TopologicalSorter,CycleError
import json
import rev3

def normalize(term,registry,senses,bindings):
    """Fragment: forall/exists, implies, pred, ref and var. Already typed input.
    Bindings connect local free symbols to immutable (entity, sort) pairs.
    """
    count=0
    if not registry or not senses:raise ValueError('missing interpretation')
    def resolve(node,depth):
        nonlocal count
        count+=1
        if depth>30 or count>256:raise ValueError('INCOMPLETE')
        match node:
            case 'var',str(name),str(sort) if name and sort:return tuple(node)
            case 'ref',str(name),str(sort) if name and sort:
                if name not in bindings or bindings[name][1]!=sort:raise ValueError('UNRESOLVED')
                return 'ref',bindings[name][0],sort
            case 'pred',str(symbol),arg if symbol:return 'pred',symbol,resolve(arg,depth+1)
            case 'implies',a,b:return 'implies',resolve(a,depth+1),resolve(b,depth+1)
            case ('forall'|'exists') as op,str(v),str(sort),body if v and sort:
                return op,v,sort,resolve(body,depth+1)
            case _:raise ValueError('UNSUPPORTED')
    return rev3.proposition(resolve(term,0),registry,senses)

def export_content(stack):
    """An empty path is direct assertion, not validation of world truth."""
    if len(stack)>16:return 'INCOMPLETE'
    if any(op!='KNOW' or factive is not True for op,factive in stack):return 'KEEP_CONTEXT'
    return 'LOCAL_ENTAILMENT'

def levels(deps):
    """Only evaluative references are supplied. Quotation and process loops are separate."""
    if len(deps)>128 or any(v is None or len(v)>128 or any(x not in deps for x in v)
                            for v in deps.values()):return 'INCOMPLETE'
    out={}
    try:
        for v in TopologicalSorter(deps).static_order():
            out[v]=max((out[x]+1 for x in deps[v]),default=0)
    except CycleError:return 'UNGROUNDED'
    return out

def conditional(p,q,mass,same_measure):
    """Inputs p and q are already conditioned on the SAME event."""
    if same_measure is not True or type(mass) not in (int,F) or not 0<mass<=1:
        return 'UNSUPPORTED_JOINT'
    return rev3.m.overlap(p,q,True)

def triple(a,b,c,ab,ac,bc):
    """Sharp interval for P(ABC) for three binary events, given six marginals."""
    if any(type(x) not in (int,F) or not 0<=x<=1 for x in [a,b,c,ab,ac,bc]):
        return 'INVALID'
    lo=max(0,ab+ac-a,ab+bc-b,ac+bc-c)
    hi=min(ab,ac,bc,1-a-b-c+ab+ac+bc)
    return 'INCOHERENT' if lo>hi else (lo,hi)

def sensitivity(center,error,domain,L,eta,threshold):
    if any(type(x) not in (int,F) for x in (center,error,*domain,L,eta,threshold)):
        return 'HOLD'
    if min(error,L,eta)<0 or center-error<domain[0] or center+error>domain[1]:
        return 'HOLD'
    # threshold uses strict greater-than on the pre-state
    if center-error<=threshold<center+error:return 'HOLD'
    return L*error+eta

def first_failure(steps):
    """Return observed index, whether earlier checks are missing and trace status."""
    gap=False
    for i,s in enumerate(steps):
        if s=='FAIL':return i,gap,'LOSS'
        if s!='PASS':gap=True
    return None,gap,'INCOMPLETE' if gap else 'NO_OBSERVED_FAILURE'

def triage(row):
    """Structural ceiling for a toy deployment requiring proof or finite exhaustion.
    Real use additionally requires qualified evidence, owner checks and live gates.
    """
    evidence,run,fidelity,use=row
    if use=='REJECT':return 'REJECTION_RECORDED'
    if fidelity=='LOSS':return 'INVALID_COMBINATION'
    if use=='HOLD':return 'HELD'
    if (run=='COMPLETE' and evidence in ('PROVED','EXHAUSTIVE_FINITE')
        and fidelity in ('EXACT','BOUNDED')):return 'ELIGIBLE_FOR_REVIEW_ONLY'
    return 'INVALID_COMBINATION'

def matrix():
    axes=(['PROVED','EXHAUSTIVE_FINITE','SAMPLED','REVIEWED','UNASSESSED'],
          ['COMPLETE','INCOMPLETE','INVALID','OUT_OF_SCOPE'],
          ['EXACT','BOUNDED','LOSS','UNKNOWN','CONFLICT'],['HOLD','REJECT','REFER'])
    return [(row,triage(row)) for row in product(*axes)]
if __name__=='__main__':
    print(json.dumps(dict(Counter(v for _,v in matrix())),indent=2))
