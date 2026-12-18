"""Synthetic pure-integer workload; not a GSL runtime or production database comparison."""
import random,time,statistics,sys
from collections import defaultdict
rng=random.Random(716)
N=64; Q=512; U=5000
initial=[rng.randrange(1,1000) for _ in range(N)]
# repeated subexpressions: weighted sum of two group range sums, fixed offsets
queries=[(rng.randrange(N),rng.randrange(N),rng.randrange(1,5),rng.randrange(1,5),rng.randrange(100)) for _ in range(Q)]
updates=[(rng.randrange(N),rng.randrange(1,1000)) for _ in range(U)]
def tri(n):return n*(n+1)//2
# Both use range closed form, cached group values, indexed invalidation and exact ints.
def baseline(check=False):
    s=[tri(n) for n in initial]; dep=[set() for _ in initial]; out=[0]*Q
    for i,(a,b,c,d,e) in enumerate(queries):
        dep[a].add(i);dep[b].add(i);out[i]=c*s[a]+d*s[b]+e
    init=out[:]; observed=[]
    for g,n in updates:
        s[g]=tri(n)
        for i in dep[g]:
            a,b,c,d,e=queries[i];out[i]=c*s[a]+d*s[b]+e
        if check:observed.append(tuple(out))
    return (init,observed) if check else out
# Candidate: intern typed pure expression DAG, constant fold, direct range sum,
# topological invalidation (fixed-depth DAG), no dynamic code, bounded input.
def candidate(check=False):
    values=[tri(n) for n in initial]; keys={}; nodes=[]; deps=[[] for _ in initial]; qdeps=defaultdict(set); out=[0]*Q
    def mul(g,k):
        if k==1:return g
        key=(g,k)
        if key not in keys:
            idx=len(values); keys[key]=idx; values.append(values[g]*k); nodes.append((g,k));deps[g].append((idx,k))
        return keys[key]
    plan=[]
    for i,(a,b,c,d,e) in enumerate(queries):
        x,y=mul(a,c),mul(b,d);plan.append((x,y,e));qdeps[a].add(i);qdeps[b].add(i);out[i]=values[x]+values[y]+e
    init=out[:]; observed=[]
    for g,n in updates:
        if not (0<=g<N and type(n) is int and 1<=n<=1000):raise ValueError('invalid')
        v=tri(n);values[g]=v
        for idx,k in deps[g]:values[idx]=v*k
        for i in qdeps[g]:
            x,y,e=plan[i];out[i]=values[x]+values[y]+e
        if check:observed.append(tuple(out))
    return (init,observed) if check else out
# same bounds checks in baseline timing via prevalidated stream: candidate checks again as overhead
# independent materialized-range oracle on initial and sampled update states
b=baseline(True);c=candidate(True);assert b==c
state=initial[:];samples=0
for j,(g,n) in enumerate(updates):
    state[g]=n
    if j%137==0:
        s=[sum(range(1,k+1)) for k in state]
        assert tuple(a1*s[a]+b1*s[b]+e for a,b,a1,b1,e in queries)==b[1][j];samples+=1
for fn in (baseline,candidate):fn()
times={'baseline':[],'candidate':[]}
for k in range(11):
    for fn in ((baseline,candidate) if k%2==0 else (candidate,baseline)):
        t=time.perf_counter();fn();times[fn.__name__].append((time.perf_counter()-t)*1000)
print('python',sys.version.split()[0], 'groups',N,'queries',Q,'updates',U,'output comparisons',Q*(U+1),'oracle samples',samples)
for k,v in times.items():print(k,'median_ms',round(statistics.median(v),3),'minmax',round(min(v),3),round(max(v),3))
a=statistics.median(times['baseline']);b=statistics.median(times['candidate']);print('candidate reduction percent',round(100*(a-b)/a,2))
