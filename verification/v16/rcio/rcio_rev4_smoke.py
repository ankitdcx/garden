"""Scoped RCIO Rev4 smoke test, not full GSL implementation. Python + NumPy.
Costs per charged operation are synthetic. Model tables are shared precomputed inputs.
"""
import itertools as it, random, statistics as st, json, pathlib
from functools import lru_cache
import numpy as np
# Read only definitions from previous fixture, without running its experiment.
# Standalone model below reproduces its finite binary observation convention.
N=5; H=4; X=np.arange(16); Z=np.arange(32)
truth=np.array([[(int(x)&m).bit_count()%2 for m in (1,2,4,8,1)] for x in X])
obs=np.array([[(int(z)>>j)&1 for j in range(N)] for z in Z])
patterns={(m,v):(Z&m)==v for m in range(32) for v in range(32) if v&m==v}
def table(probs,acc,common,y):
    p=np.prod(np.where(((X[:,None]>>np.arange(4))&1)==1,probs,1-np.array(probs)),axis=1)
    agree=truth[:,None,:]==obs[None,:,:]
    j=p[:,None]*((1-common)*np.prod(np.where(agree,acc,1-acc),axis=2)+common*np.prod(np.where(agree,1-acc,acc),axis=2))
    pos=j[y==1].sum(axis=0); neg=j[y==0].sum(axis=0)
    return {k:(float(neg[v].sum()),float(pos[v].sum())) for k,v in patterns.items()}
class Exhausted(Exception): pass
class Meter:
    def __init__(self,cap):self.cap=cap;self.n=0
    def charge(self,n=1):
        if self.n+n>self.cap:raise Exhausted
        self.n+=n
# type guard for pure-information bound; no side-effecting branch gets this bound.
def pi_bound(pure,stable,payoff_ceiling):
    return payoff_ceiling if pure and stable else None

def run(B,T,cost,hint,mode,cap=650,lam=.0001,allowed=31):
    meter=Meter(cap); cache={}; scans=0; attempted=[]; completed=[]; blocked=0
    def base(m,v):
        a,b=B[m,v];return max(a,b)/max(a+b,1e-100),int(b>a)
    # Policy tree is immutable: (sensor index, child0, child1) or (-1, decision).
    # Only publish complete candidate trees; no evaluation-time replanning.
    def plan(m,v,pool,h):
        meter.charge(); key=(m,v,pool,h)
        if key in cache:return cache[key]
        meter.charge();best,d=base(m,v);tree=(-1,d)
        if h and pool:
            for j in range(N):
                if not(pool>>j&1):continue
                meter.charge();g=1<<j
                if not(allowed&g):continue
                # all sensors are pure information, payoffs fixed. Charge bound check.
                meter.charge();upper=pi_bound(True,True,1.)
                if upper-cost[j]<=best:continue
                p=sum(B[m,v]); score=-cost[j]; children=[]
                for z in (0,g):
                    meter.charge();q=sum(B[m|g,v|z]);w=q/max(p,1e-100)
                    if w>1e-14: val,child=plan(m|g,v|z,pool^g,h-1)
                    else: val,child=base(m|g,v|z);child=(-1,child)
                    score+=w*val;children.append(child)
                if score>best+1e-12:best=score;tree=(j,*children)
        meter.charge();cache[key]=(best,tree);return best,tree
    best,d=base(0,0); tree=(-1,d); cap_hit=False
    # Common adaptive depth-2 incumbent. Candidate generation is lazy and charged.
    def candidates():
        if mode=='greedy':yield allowed,1;return
        yield allowed,2
        if mode=='depth2':return
        # Same qualified hint given to both; no assumption that it is informative.
        meter.charge()
        if hint and not(hint&~allowed) and 2<hint.bit_count()<=H:yield hint,hint.bit_count()
        if mode=='hint_only':return
        # Both use bounded blind enumeration of triples/quads. RCIO orders by cost;
        # conventional comparator uses lexicographic order. All generation charged.
        masks=[]
        for k in (3,4):
            for combo in it.combinations(range(N),k):
                meter.charge();g=sum(1<<j for j in combo)
                if g&~allowed or g==hint:continue
                meter.charge(k);masks.append((g,k,sum(cost[j] for j in combo)))
        if mode=='rcio':
            # charged deterministic insertion sort, so no hidden sorting work units
            ordered=[]
            for a in masks:
                idx=len(ordered)
                while idx:
                    meter.charge()
                    if ordered[idx-1][2]<=a[2]:break
                    idx-=1
                meter.charge();ordered.insert(idx,a)
            masks=ordered
        for g,k,_ in masks:yield g,k
    try:
        for pool,h in candidates():
            meter.charge();attempted.append((pool,h))
            # Cost-aware search continuation: a certified upper on improvement
            # vs at least one additional charged operation. Loose but safe for
            # an isolated pure-information candidate, not optimal metareasoning.
            meter.charge(); min_c=min(cost[j] for j in range(N) if pool>>j&1)
            if pi_bound(True,True,1.)-min_c-best<=lam:continue
            val,t=plan(0,0,pool,h);completed.append((pool,h))
            # Prior planning costs are sunk: do not double charge on policy choice.
            if val>best+1e-12:best,tree=val,t
    except Exhausted:cap_hit=True
    # Exact evaluation in true model; evaluation work NOT charged to planner.
    def actual(t,m,v):
        j=t[0]
        if j==-1:return T[m,v][t[1]]/max(sum(T[m,v]),1e-100)
        assert allowed>>j&1 and not(m>>j&1)
        g=1<<j;p=sum(T[m,v]);out=-cost[j]
        for z,child in zip((0,g),t[1:]):
            q=sum(T[m|g,v|z]);
            if q>1e-14:out+=q/max(p,1e-100)*actual(child,m|g,v|z)
        return out
    u=actual(tree,0,0);assert meter.n<=cap
    return dict(utility=u,work=meter.n,net=u-lam*meter.n,cap_hit=cap_hit,completed=len(completed),pred=best)

def smoke():
    assert pi_bound(False,True,1.) is None and pi_bound(True,False,1.) is None
    assert pi_bound(True,True,1.)==1.
    m=Meter(2);m.charge(2)
    try:m.charge();raise AssertionError('cap')
    except Exhausted:assert m.n==2
    # Runtime authorization stub; revocation is checked per substep, not just at plan start.
    permitted={0,1};effects=[];pending={0,1}
    for j in (0,1):
        if j==1:permitted.remove(1)
        if j not in permitted:break
        effects.append(j);pending.remove(j)
    assert effects==[0] and pending=={1}
    # Known parity complementarity, exact noiseless sensors.
    y=np.array([int(x).bit_count()%2 for x in X]);T=table(np.array([.5]*4),np.ones(N),0,y)
    c=[.02]*N
    assert abs(run(T,T,c,15,'depth2',20000)['utility']-.5)<1e-9
    assert abs(run(T,T,c,15,'hint_only',20000)['utility']-.92)<1e-9
    assert run(T,T,c,15,'rcio',1)['work']<=1
    # Deny a necessary sensor: even a high-value hint cannot bypass mask.
    assert abs(run(T,T,c,15,'hint_only',20000,allowed=23)['utility']-.5)<1e-9
    return '8 scoped assertions passed (type guard, counter, mock revocation, XOR4, cap and permission mask)'

def main():
    print(smoke());R=random.Random(519331);rows=[]
    modes=('greedy','depth2','hint_only','hybrid','rcio')
    for family in ('single','xor2','xor3','xor4','majority'):
      for i in range(20):
        k={'single':1,'xor2':2,'xor3':3,'xor4':4,'majority':4}[family]
        support=R.sample(range(4),k);hint=sum(1<<j for j in support)
        y=np.array([int(sum((int(x)>>j)&1 for j in support)>k//2) if family=='majority' else sum((int(x)>>j)&1 for j in support)%2 for x in X])
        probs=np.array([.5]*4 if i<10 else [R.uniform(.2,.8) for _ in range(4)])
        acc=np.array([R.choice([.8,.9,1.]) for _ in range(N)]);cost=[R.choice([.02,.04,.08]) for _ in range(N)]
        for cond in ('matched','hidden','wrong','misspecified','calibrated'):
          common=.18 if cond in ('misspecified','calibrated') else 0.
          T=table(probs,acc,common,y)
          if cond=='misspecified':B=table(np.array([.5]*4),np.array([.95]*N),0.,y)
          elif cond=='calibrated':
            hits=[0]*N
            for _ in range(200):
                flip=R.random()<common
                for j in range(N):hits[j]+=int((R.random()<acc[j])!=flip)
            B=table(np.array([.5]*4),np.array([(x+1)/202 for x in hits]),0.,y)
          else:B=T
          g=0 if cond=='hidden' else hint^15 if cond=='wrong' else hint
          vals={m:run(B,T,cost,g,m) for m in modes}
          rows.append(dict(family=family,i=i,condition=cond,results=vals))
    for cond in ('matched','hidden','wrong','misspecified','calibrated'):
        rr=[r for r in rows if r['condition']==cond];print(cond)
        for m in modes:print(m,*[round(st.mean(r['results'][m][q] for r in rr),5) for q in ('utility','work','net','cap_hit')])
    # Pair within base task, bootstrap base tasks stratified by family, aggregate conditions.
    deltas=[[st.mean(r['results']['rcio']['net']-r['results']['hybrid']['net'] for r in rows if r['family']==f and r['i']==i) for i in range(20)] for f in ('single','xor2','xor3','xor4','majority')]
    rng=np.random.default_rng(226);a=np.array(deltas);boot=np.array([np.mean([rng.choice(x,len(x),replace=True) for x in a]) for _ in range(5000)])
    print('paired net RCIO - hybrid',a.mean(),'95% stratified bootstrap',np.quantile(boot,[.025,.975]))
    print('rows',len(rows),'policy evaluations',len(rows)*len(modes))
    pathlib.Path(__file__).with_name('rcio_rev4_smoke_results.json').write_text(json.dumps(rows,indent=1))
if __name__=='__main__':main()
