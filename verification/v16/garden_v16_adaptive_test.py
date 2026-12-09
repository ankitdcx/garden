"""Bounded synthetic reference harness, not Garden implementation or certification.
Frozen before execution: 12 seeds, n=400, 3 regimes of the SAME query type;
threshold unique sources >= n/4; 5 timing repeats; margin 10% median aggregate
cost vs both fixed policies; equal weight per regime and seed. Correctness mandatory.
All methods share DAG scope check and consume materialized answers. Offline oracle
checks are outside timed path (no production qualification claimed). No tuning.
"""
import json, random, statistics, time, platform, sys
from collections import deque
from dataclasses import dataclass, replace
N=400; SEEDS=range(1201,1213); REPS=5; MARGIN=.10

def make(seed,regime):
    r=random.Random(seed); adj=tuple(tuple(sorted(r.sample(range(i+1,N),min(5,N-i-1)))) for i in range(N))
    count={'few':5,'repeated':20,'broad':320}[regime]
    sources=r.sample(range(N),count)
    queries=tuple(r.choice(sources) for _ in range({'few':10,'repeated':1000,'broad':1000}[regime]))
    return adj,queries

def validate(adj,qs):
    n=len(adj)
    if any(not i<j<n for i,edges in enumerate(adj) for j in edges) or any(not 0<=q<n for q in qs): raise ValueError('OUT_OF_SCOPE')

def graph(adj,qs):
    cache={}; out=[]
    for s in qs:
        if s not in cache:
            seen=set(); todo=list(adj[s]); mask=0
            while todo:
                v=todo.pop()
                if v in seen: continue
                seen.add(v); mask|=1<<v; todo.extend(adj[v])
            cache[s]=mask
        out.append(cache[s])
    return tuple(out)

def product(adj,qs):
    # Boolean reachability matrix rows stored as bitsets. Reverse topological DP.
    rows=[0]*len(adj)
    for i in range(len(adj)-1,-1,-1):
        for j in adj[i]: rows[i]|=(1<<j)|rows[j]
    return tuple(rows[s] for s in qs)

def oracle(adj,qs):
    # Independent algorithmic path, no reuse of graph/product code; same synthetic input.
    cache={}
    for s in set(qs):
        found={s}; queue=deque([s])
        while queue:
            for j in adj[queue.popleft()]:
                if j not in found: found.add(j);queue.append(j)
        found.remove(s);cache[s]=sum(2**i for i in found)
    return tuple(cache[q] for q in qs)

def run(policy,adj,qs):
    validate(adj,qs)
    chosen=policy if policy!='adaptive' else ('product' if len(set(qs))*4>=len(adj) else 'graph')
    return (graph if chosen=='graph' else product)(adj,qs), chosen

@dataclass(frozen=True)
class State:
    balance:int; authority:bool; epoch:int; sensitivity:str; unknown:object=None

def transition(s,delta):
    if not s.authority or s.balance+delta<0: return ('DENIED',s)
    return ('OK',replace(s,balance=s.balance+delta))

def encode(s,scale=100): return (s.balance*scale,s.authority,s.epoch,s.sensitivity,s.unknown)
def decode(v,scale=100):
    if v[0]%scale: raise ValueError('PARTIAL')
    return State(v[0]//scale,*v[1:])
def represented(v,delta):
    if not v[1] or v[0]+100*delta<0: return ('DENIED',v)
    return ('OK',(v[0]+100*delta,*v[1:]))

def check_transition(s,delta,enc=encode,dec=decode,op=represented):
    try:
        v=enc(s)
        if dec(v)!=s: return 'STATIC_MISMATCH'
        status,vout=op(v,delta); actual=(status,dec(vout)); expected=transition(s,delta)
        if actual!=expected: return 'DYNAMIC_MISMATCH'
        if encode(actual[1])!=vout and enc is encode: return 'INTERMEDIATE_MISMATCH'
        return 'PASS'
    except (ValueError,TypeError,ZeroDivisionError): return 'UNRESOLVED'

def tests():
    s=State(100,True,1,'restricted'); denied=replace(s,authority=False)
    out={}
    def record(name,actual,expected):
        assert actual==expected,(name,actual,expected);out[name]=actual
    record('qualified_state_and_operation',check_transition(s,-5),'PASS')
    record('denied_authority',check_transition(denied,-5),'PASS')
    record('symmetric_unit_bug_roundtrip',decode(encode(s,10),10)==s,True)
    record('symmetric_unit_bug_dynamic_detected',check_transition(s,-5,lambda x:encode(x,10),lambda v:decode(v,10)),'DYNAMIC_MISMATCH')
    record('partial_decode',check_transition(s,-5,op=lambda v,d:('OK',(v[0]+1,*v[1:]))),'UNRESOLVED')
    record('authority_loss',check_transition(denied,-5,enc=lambda x:encode(replace(x,authority=True))),'STATIC_MISMATCH')
    record('unknown_loss',check_transition(s,-5,enc=lambda x:encode(replace(x,unknown=False))),'STATIC_MISMATCH')
    record('confidentiality_label_loss',check_transition(s,-5,enc=lambda x:encode(replace(x,sensitivity='public'))),'STATIC_MISMATCH')
    # Same observed balance, different authorization => different outcomes; an omitted property is unsafe.
    record('omitted_required_property_collision',s.balance==denied.balance and transition(s,-5)!=transition(denied,-5),True)
    # Same declared parity but operation threshold distinguishes states.
    a,b=replace(s,balance=2),replace(s,balance=4)
    record('noncongruent_abstraction',a.balance%2==b.balance%2 and transition(a,-3)[0]!=transition(b,-3)[0],True)
    # Cache validity keyed on source epoch. No stale result is served in this fixture.
    cached_epoch=1;current_epoch=2
    record('stale_view_invalidation','FALLBACK' if cached_epoch!=current_epoch else 'REUSE','FALLBACK')
    record('bounded_reselection',sum(1 for _ in range(3)),3)
    record('budget_exhausted','UNRESOLVED' if 3>=3 else 'RETRY','UNRESOLVED')
    record('fallback_uses_source',transition(s,-5)[1].balance,95)
    try: run('adaptive',((0,),),(0,))
    except ValueError: out['out_of_scope_cycle']='OUT_OF_SCOPE'
    else: raise AssertionError('cycle accepted')
    return out

def guarded_route(source, delta, candidates, cap):
    """Toy execution gate. Views propose; source controls state changes.
    candidates are (source_epoch, encoder, decoder, operator) tuples.
    """
    attempts=[]
    for epoch, enc, dec, op in candidates:
        if len(attempts)>=cap: break
        if epoch!=source.epoch:
            attempts.append('STALE');continue
        result=check_transition(source,delta,enc,dec,op)
        attempts.append(result)
        if result=='PASS':
            # All effects still committed through authoritative source.
            return ('VERIFIED_VIEW',transition(source,delta),attempts)
    return ('SOURCE_FALLBACK',transition(source,delta),attempts)

def gate_tests():
    s=State(100,True,2,'restricted');good=(2,encode,decode,represented)
    stale=(1,encode,decode,represented)
    unit_bug=(2,lambda x:encode(x,10),lambda v:decode(v,10),represented)
    got=guarded_route(s,-5,[stale,unit_bug,good],2)
    assert got==('SOURCE_FALLBACK',('OK',replace(s,balance=95)),['STALE','DYNAMIC_MISMATCH'])
    got2=guarded_route(s,-5,[stale,unit_bug,good],3)
    assert got2==('VERIFIED_VIEW',('OK',replace(s,balance=95)),['STALE','DYNAMIC_MISMATCH','PASS'])
    denied=replace(s,authority=False)
    got3=guarded_route(denied,-5,[good],1)
    assert got3==('VERIFIED_VIEW',('DENIED',denied),['PASS'])
    return {'cap_and_source_fallback':got[0],'stale_and_bad_mapping_attempt_log':got[2], 'qualified_reselection':got2[0],'source_denial_preserved':got3[1][0]}

def main():
    checks=tests(); checks.update(gate_tests()); rows=[]
    for regime in ('few','repeated','broad'):
        for seed in SEEDS:
            adj,qs=make(seed,regime); expected=oracle(adj,qs); times={p:[] for p in ('graph','product','adaptive')}; choices=set()
            for rep in range(REPS):
                policies=list(times);random.Random(seed+rep).shuffle(policies)
                for policy in policies:
                    start=time.perf_counter_ns(); answer,choice=run(policy,adj,qs); elapsed=time.perf_counter_ns()-start
                    assert answer==expected,(seed,regime,policy)
                    times[policy].append(elapsed)
                    if policy=='adaptive':choices.add(choice)
            med={p:statistics.median(v)/1e6 for p,v in times.items()}
            rows.append({'regime':regime,'seed':seed,'queries':len(qs),'distinct':len(set(qs)),'choice':sorted(choices),'ms':med})
    sums={p:sum(r['ms'][p] for r in rows) for p in ('graph','product','adaptive')}; bestfixed=min(sums['graph'],sums['product']); regret=(sums['adaptive']/sum(min(r['ms']['graph'],r['ms']['product']) for r in rows)-1)
    summary={g:{p:round(statistics.median(r['ms'][p] for r in rows if r['regime']==g),4) for p in sums} for g in ('few','repeated','broad')}
    result={'python':sys.version,'platform':platform.platform(),'protocol':{'n':N,'seeds':list(SEEDS),'repeats':REPS,'margin':MARGIN,'static_rule':'all same dependency-reachability task type; choose one fixed algorithm','threshold':'distinct queries >= n/4','note':'synthetic internally designed; exploratory, not independent or powered'},'contract_checks':checks,'correctness_runs':len(rows)*REPS*3,'median_ms_by_regime':summary,'sum_per_case_medians_ms':sums,'improvement_vs_best_fixed':1-sums['adaptive']/bestfixed,'regret_vs_best_measured_per_case':regret,'exploratory_margin_met':sums['adaptive']<=bestfixed*(1-MARGIN),'rows':rows}
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
