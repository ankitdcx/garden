"""Finite examples for G16-GSL-MAP-001. Pure functions. No production authority."""
from collections import defaultdict, deque
from fractions import Fraction
from itertools import combinations
import json
import re

def joint(rows):
    """Complete triples only. Keep each parcel and inspection together."""
    groups = defaultdict(dict)
    for parcel, event, role, value in rows:
        if not parcel or not event or role not in ('A','B','C') or type(value) is not bool:
            return None
        record = groups[parcel,event]
        if role in record:
            return None
        record[role] = value
    if not groups or any(len(g)!=3 for g in groups.values()):
        return None
    return Fraction(sum(all(g.values()) for g in groups.values()), len(groups))

def pair_summary(flags):
    return tuple(tuple(sorted((v[i],v[j]) for v in flags))
                 for i,j in combinations(range(3),2))

def classify_claim(mode, withdrawn=False, qualifier_unknown=False):
    if qualifier_unknown:
        return 'INSUFFICIENT_CONTEXT'
    if withdrawn:
        return 'WITHDRAWN'
    return {'report':'UNVERIFIED','fiction':'STORY_ONLY','denial':'DENIED_BY_SPEAKER',
            'forecast':'PREDICTED'}.get(mode,'AMBIGUOUS')

def refund(amount, cap, performer, scope, revoked, settled):
    """Toy single grant and independently supplied settlement. Never a permission."""
    if any(type(x) is not int or x<0 for x in (amount,cap)):
        raise ValueError('invalid amount')
    if type(settled) is not bool and settled is not None:
        raise ValueError('invalid settlement')
    result = 'UNKNOWN' if settled is None else ('OBSERVED' if settled else 'NOT_SETTLED')
    if amount>cap or revoked is True or (scope is not None and scope!='refund'):
        relation='OUTSIDE_GRANT'
    elif scope is None or revoked is not False or not performer:
        relation='HOLD'
    else:
        relation='CHECK_LIVE_GATES'
    return performer, result, relation

def probability(x):
    if type(x) not in (int,Fraction) or not 0<=x<=1:
        raise ValueError('exact probability required')
    return Fraction(x)

def overlap(p,q,common_scope):
    if common_scope is not True:
        return None
    p,q=probability(p),probability(q)
    return max(0,p+q-1),min(p,q)

def partition(entries, disjoint, common_scope):
    """IDs must be unique. Only use a qualified common population."""
    if disjoint is not True or common_scope is not True or not entries:
        return None
    if len({k for k,v in entries})!=len(entries):
        raise ValueError('repeated outcome')
    return probability(1-sum(probability(x) for _,x in entries))

def historical(records, valid_at, known_by):
    """Single fact, authoritative corrections ordered by recording time."""
    hits=[(r,v) for start,end,r,v in records if start<=valid_at<end and r<=known_by]
    if not hits:
        return 'UNKNOWN'
    last=max(r for r,v in hits)
    values={v for r,v in hits if r==last}
    return next(iter(values)) if len(values)==1 else 'CONFLICT'

def affected(edges, changed):
    """None signals an unknown edge list. Return no reusable closure on that path."""
    seen=set(changed)
    queue=deque(sorted(seen))
    while queue:
        node=queue.popleft()
        if edges.get(node) is None:
            return None
        for dest in sorted(edges[node]):
            if dest not in seen:
                queue.append(dest)
                seen.add(dest)
    return sorted(seen)

def canonical(value):
    """Finite fixture keys, separate from GardenCanonicalEncoding."""
    return json.dumps(value,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))

def check(cases, encode, reference, read_view, queries, budget):
    """Compare same-task observations under ordered updates, with explicit frontier.
    Cases and query IDs are strings. Callbacks must be pure and bounded.
    The encoded input includes all allowed side information.
    """
    if type(budget) is not int or budget<0 or not cases or not queries or len(set(queries))!=len(queries):
        raise ValueError('invalid fixture scope or budget')
    witness={}
    losses=[]
    rows=0
    for q in sorted(queries):
        for name in sorted(cases):
            if rows>=budget:
                return dict(coverage='INCOMPLETE',next=[q,name],checked=rows,losses=losses)
            x=cases[name]
            view=encode(x)
            wanted=reference(x,q)
            got=read_view(view,q)
            key=q,canonical(view)
            if key in witness:
                prev,expected=witness[key]
                if canonical(expected)!=canonical(wanted):
                    losses.append(dict(kind='COLLISION',pair=[prev,name],query=q,
                                       expected=[expected,wanted]))
            else:
                witness[key]=name,wanted
            if canonical(got)!=canonical(wanted):
                losses.append(dict(kind='WRONG_ANSWER',case=name,query=q,expected=wanted,actual=got))
            rows+=1
    return dict(coverage='FIXTURES_EXHAUSTED',next=None,checked=rows,losses=losses)

def parse_status(frontends, resolved=None):
    if not frontends or any(not group for group in frontends):
        return 'INSUFFICIENT_CONTEXT'
    sets=[set(g) for g in frontends]
    common=set.intersection(*sets)
    if not common:
        return 'NO_CONSENSUS'
    if resolved is not None:
        return 'RESOLVED' if resolved in common else 'NO_CONSENSUS'
    return 'RESOLVED' if len(set.union(*sets))==1 else 'AMBIGUOUS'

DIGITS=r'[0-9](?:_?[0-9])*'
DURATION=re.compile(rf'{DIGITS}(?:\.{DIGITS}(?:[eE][+-]?{DIGITS})?)?(?:ns|us|ms|s|min|h|d)')
def duration_literal(s):
    return bool(DURATION.fullmatch(s))

def depth_ok(x):
    """Structural JSON depth only. The array under $set counts as a child."""
    todo=[(x,0)]
    while todo:
        item,d=todo.pop()
        if d>64:
            return False
        if isinstance(item,(list,dict)):
            values=item.values() if isinstance(item,dict) else item
            todo.extend((v,d+1) for v in values)
    return True

def span_check(text, segments):
    """Pre-freeze check over a partition of Unicode code-point offsets.
    BOUND needs a binding ID, EXCLUDED a reason, UNKNOWN a follow-up ID.
    Semantic overlap lives in the referenced bindings, not in the partition.
    """
    at=0
    if not text:
        return 'INSUFFICIENT_CONTEXT'
    partial=False
    for a,b,kind,ref in segments:
        if type(a) is not int or type(b) is not int or a!=at or not a<b<=len(text):
            return 'BAD_SPAN'
        if kind not in ('BOUND','EXCLUDED','UNKNOWN') or not isinstance(ref,str) or not ref.strip():
            return 'BAD_BINDING'
        partial |= kind=='UNKNOWN'
        at=b
    return 'PARTIAL' if partial or at<len(text) else 'ALL_SPANS_ACCOUNTED'

def mentions(source_id, names, qualified_ids):
    """Keep unique occurrence IDs. Only supplied, prequalified links resolve identity."""
    if not source_id or any(type(k) is not int or k<0 or k>=len(names)
                            or not isinstance(v,str) or not v for k,v in qualified_ids.items()):
        raise ValueError('invalid mention binding')
    return [dict(mention=[source_id,i],label=name,entity=qualified_ids.get(i))
            for i,name in enumerate(names)]

def route(*, fidelity, material_open, live_checks_current, prohibited, bounded_approved=False):
    """Use gate for a proposed action. The history remains separately available."""
    if prohibited is True:
        return 'REJECT'
    if prohibited is not False or material_open is not False or live_checks_current is not True:
        return 'HOLD'
    if fidelity=='EXACT' or (fidelity=='BOUNDED' and bounded_approved is True):
        return 'CHECK_LIVE_GATES'
    return 'HOLD'

def demo():
    """Failure only becomes visible after a source withdrawal."""
    cases={'shared':{'a':'feed1','b':'feed1'},'distinct':{'a':'feed1','b':'feed2'}}
    def expected(x,q):
        return any(s!='feed1' for s in x.values()) if q=='withdraw_feed1' else bool(x)
    def read(x,q):
        return bool(set(x.values())-({'feed1'} if q=='withdraw_feed1' else set()))
    qs=('before','withdraw_feed1')
    return {'lossy':check(cases,lambda x:len(x),expected,lambda n,q:n>0,qs,4),
            'preserved':check(cases,lambda x:dict(x),expected,read,qs,4)}
if __name__=='__main__':
    print(json.dumps(demo(),indent=2))
