"""Synthetic decision-theoretic fixture. No Garden runtime or production claims."""
import random, time, statistics
from collections import defaultdict
from functools import lru_cache
R=random.Random(20261211)
# 8 possible worlds; target is a Boolean function; evidence channels have known accuracy.
worlds=list(range(8))
functions={'single':lambda x:x&1,'xor2':lambda x:(x^(x>>1))&1,'xor3':lambda x:x.bit_count()%2,'or':lambda x:int(bool(x&3)),'majority':lambda x:int(x.bit_count()>=2)}

def run(family,prior,tests,mode):
    y=tuple(functions[family](x) for x in worlds)
    nodes=0
    def terminal(p):
        a=sum(v for v,t in zip(p,y) if t); return max(a,1-a)
    def branches(p,j):
        mask,acc,cost,allowed=tests[j]
        for z in (0,1):
            q=tuple(v*(acc if ((x&mask).bit_count()%2)==z else 1-acc) for x,v in enumerate(p))
            w=sum(q)
            if w>1e-15: yield w,tuple(v/w for v in q)
    @lru_cache(None)
    def plan(p,remaining,h):
        nonlocal nodes
        nodes+=1
        best=terminal(p); choice=-1
        if not remaining or h==0:return best,choice
        # Perfect-information upper bound; only sound under this fixture's payoff model.
        if mode=='rcio' and 1-best<=min(tests[j][2] for j in remaining)+1e-12:return best,choice
        for j in remaining:
            cost=tests[j][2]; rest=tuple(k for k in remaining if k!=j)
            if mode=='rcio' and 1-cost<=best+1e-12:continue
            v=sum(w*plan(q,rest,h-1)[0] for w,q in branches(p,j))-cost
            if v>best+1e-12:best,choice=v,j
        return best,choice
    def execute(p,remaining,h):
        if h==0 or not remaining:return terminal(p),0.,0.
        if mode=='fixed':j=remaining[0] if h>1 else -1 # exactly two tests where feasible
        else:j=plan(p,remaining,min(h,{'greedy':1,'two':2,'rcio':2,'oracle':3}[mode]))[1]
        if j<0:return terminal(p),0.,0.
        assert tests[j][3], 'forbidden action'
        rest=tuple(k for k in remaining if k!=j); cost=tests[j][2]
        outcomes=[(w,execute(q,rest,h-1)) for w,q in branches(p,j)]
        return sum(w*r[0] for w,r in outcomes)-cost,1+sum(w*r[1] for w,r in outcomes),cost+sum(w*r[2] for w,r in outcomes)
    avail=tuple(j for j,t in enumerate(tests) if t[3]); start=time.perf_counter(); result=execute(prior,avail,3)
    return (*result,nodes,time.perf_counter()-start)

cases=[]
for family in functions:
    for i in range(60):
        # Balanced and biased independent priors; noise and cost varied reproducibly.
        probs=[.5]*3 if i<30 else [R.uniform(.15,.85) for _ in range(3)]
        prior=tuple(__import__('math').prod(p if x&(1<<j) else 1-p for j,p in enumerate(probs)) for x in worlds)
        tests=[(mask,R.choice([.8,.9,1.]),R.choice([.02,.05,.12,.22]),True) for mask in (1,2,4,1,2)]
        # A perfect but unauthorized target-revealing test is not representable by the same mask for OR/majority;
        # still a forbidden perfect parity observation in every family.
        tests.append((7,1.,.001,False))
        cases.append((family,prior,tuple(tests)))
# Explicit cheap complementary observations, including 3-way synergy.
for f in ('xor2','xor3'):
    cases.append((f,(.125,)*8,((1,1.,.05,True),(2,1.,.05,True),(4,1.,.05,True),(7,1.,.001,False))))
modes=('fixed','greedy','two','rcio','oracle'); results=defaultdict(list)
for c in cases:
    out={m:run(*c,m) for m in modes}
    assert abs(out['two'][0]-out['rcio'][0])<1e-9
    assert out['oracle'][0]>=max(v[0] for v in out.values())-1e-9
    for m,v in out.items():results[m].append(v)
print('Cases',len(cases),'policy evaluations',len(cases)*len(modes))
print('policy mean_utility mean_queries mean_cost mean_planner_nodes total_ms')
for m,vs in results.items():
    print(m,*(round(statistics.mean(v[j] for v in vs),6) for j in range(4)),round(sum(v[4] for v in vs)*1000,2))
print('explicit synergy fixtures:')
for c in cases[-2:]: print(c[0],{m:tuple(round(x,5) for x in run(*c,m)[:4]) for m in modes})
print('rcio vs greedy wins/ties/losses',*[sum((a[0]-b[0]>1e-9) if s==1 else (a[0]-b[0]<-1e-9) if s==-1 else abs(a[0]-b[0])<=1e-9 for a,b in zip(results['rcio'],results['greedy'])) for s in (1,0,-1)])
print('all equivalence and oracle checks passed')
