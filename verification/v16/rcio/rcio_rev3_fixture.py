"""RCIO rev3 synthetic test. Exact expectation, not real-world validation.
Five available binary sensors, 4 latent bits, one prohibited sensor excluded.
Structural hints are supplied by synthetic formula support, not discovered by GSL.
"""
import itertools as it, math, random, statistics as st, json, time
from functools import lru_cache
import numpy as np
R=random.Random(20261212)
X=np.arange(16); Z=np.arange(32); N=5; H=4
masks=(1,2,4,8,1)
truth=np.array([[(int(x)&m).bit_count()%2 for m in masks] for x in X])
obs=np.array([[(int(z)>>j)&1 for j in range(N)] for z in Z])
patterns={ (m,v): (Z&m)==v for m in range(32) for v in range(32) if v&m==v}
subs=[m for m in range(1,32) if m.bit_count()<=H]

def joint(probs, acc, common):
    p=np.prod(np.where(((X[:,None]>>np.arange(4))&1)==1,probs,1-np.array(probs)),axis=1)
    agree=truth[:,None,:]==obs[None,:,:]
    lik=(1-common)*np.prod(np.where(agree,acc,1-acc),axis=2)+common*np.prod(np.where(agree,1-acc,acc),axis=2)
    return p[:,None]*lik

def table(j,y):
    pos=j[y==1].sum(axis=0); neg=j[y==0].sum(axis=0)
    return {k:(float(neg[v].sum()),float(pos[v].sum())) for k,v in patterns.items()}

def run(B,T,cost,hint,mode,lam=0):
    # All policies use the same admissible perfect-information pruning where indicated.
    nodes=0; evaluations=0; scans=0; max_work=20000
    def base(m,v):
        a,b=B[m,v]; return max(a,b)/max(a+b,1e-100)
    def choices(m,group=False):
        nonlocal scans
        singles=[1<<i for i in range(N) if not m&(1<<i)]
        if mode in ('bundle','same_hint') and group:
            # One structural support macro. A hint is NOT evidence or permission.
            g=hint&~m; scans+=1
            if g and g.bit_count()<=H-m.bit_count() and g not in singles: singles.append(g)
        if mode=='scan' and group:
            scans+=len(subs)
            return [g for g in subs if not g&m and g.bit_count()<=H-m.bit_count()]
        return singles
    def c(g):return sum(cost[i] for i in range(N) if g&(1<<i))
    def outcomes(m,v,g,tab):
        p=sum(tab[m,v]); z=g
        while True:
            k=(m|g,v|z); q=sum(tab[k]);
            if q>1e-14 and p>1e-14:yield k,q/p
            if z==0:break
            z=(z-1)&g
    @lru_cache(None)
    def plan(m,v,h):
        nonlocal nodes,evaluations
        nodes+=1; best=base(m,v); action=0
        if h==0 or m.bit_count()==H:return best,action
        options=choices(m,True)
        if not options:return best,action
        prune=mode!='plain2'
        if prune and 1-best<=min(c(g) for g in options)+1e-12:return best,action
        for g in options:
            if evaluations>=max_work:break
            assert g&~31==0 and not g&m and (m|g).bit_count()<=H
            cg=c(g)
            if prune and 1-cg<=best+1e-12:continue
            val=-cg
            for (mm,vv),w in outcomes(m,v,g,B):
                evaluations+=1
                val+=w*plan(mm,vv,h-1)[0]
            if val>best+1e-12:best,action=val,g
        return best,action
    h={'greedy':1,'plain2':2,'prune2':2,'bundle':1,'same_hint':1,'scan':1,'oracle':H}[mode]
    expected,_=plan(0,0,h)
    def evaluate(m,v,h):
        # Evaluate the selected belief-model policy under true observation distribution.
        # Fixed-horizon commitment, not receding horizon as in rev2.
        _,g=plan(m,v,h)
        if not g:
            a,b=B[m,v]; t=T[m,v]; return t[int(b>a)]/max(sum(t),1e-100)
        return sum(w*evaluate(mm,vv,h-1) for (mm,vv),w in outcomes(m,v,g,T))-c(g)
    actual=evaluate(0,0,h)
    work=nodes+evaluations+scans
    return dict(pred=expected,utility=actual,nodes=nodes,evals=evaluations,scans=scans,work=work,net=actual-lam*work)

rows=[]; modes=('greedy','plain2','prune2','bundle','same_hint','scan','oracle')
for family in ('single','xor2','xor3','xor4','majority'):
  for i in range(20):
    k={'single':1,'xor2':2,'xor3':3,'xor4':4,'majority':4}[family]
    support=R.sample(range(4),k); hint=sum(1<<j for j in support)
    y=np.array([int(sum((int(x)>>j)&1 for j in support)>k//2) if family=='majority' else sum((int(x)>>j)&1 for j in support)%2 for x in X])
    probs=np.array([.5]*4 if i<10 else [R.uniform(.2,.8) for _ in range(4)])
    acc=np.array([R.choice([.8,.9,1.]) for _ in range(N)])
    costs=[R.choice([.02,.04,.08]) for _ in range(N)]
    for condition in ('matched','hidden_hint','wrong_hint','misspecified','calibrated'):
      common=.18 if condition in ('misspecified','calibrated') else 0.
      T=table(joint(probs,acc,common),y)
      if condition=='misspecified': B=table(joint(np.array([.5]*4),np.array([.95]*N),0.),y)
      elif condition=='calibrated':
        # Independent labelled calibration sample from the known sensor model.
        # Estimates per-sensor marginal accuracy, still ignores correlation and wrong prior.
        rr=random.Random(10000+i+100*k)
        hits=[0]*N
        for _ in range(200):
          flip=rr.random()<common
          for j in range(N):hits[j]+=int((rr.random()<acc[j])!=flip)
        est=np.array([(x+1)/202 for x in hits]); B=table(joint(np.array([.5]*4),est,0.),y)
      else:B=T
      g=0 if condition=='hidden_hint' else (hint^15 if condition=='wrong_hint' else hint)
      out={m:run(T if m=='oracle' else B,T,costs,g,m) for m in modes}
      assert abs(out['plain2']['utility']-out['prune2']['utility'])<1e-8
      assert out['bundle']==out['same_hint']
      assert out['oracle']['utility']>=max(v['utility'] for v in out.values())-1e-8
      rows.append(dict(family=family,condition=condition,i=i,results=out))

for cond in ('matched','hidden_hint','wrong_hint','misspecified','calibrated'):
    rr=[r for r in rows if r['condition']==cond];print('\n',cond,len(rr))
    for m in modes:
        print(m, 'utility',round(st.mean(r['results'][m]['utility'] for r in rr),5),'work',round(st.mean(r['results'][m]['work'] for r in rr),2),'net@.0001',round(st.mean(r['results'][m]['utility']-.0001*r['results'][m]['work'] for r in rr),5),'regret',round(st.mean(r['results']['oracle']['utility']-r['results'][m]['utility'] for r in rr),5))
print('\nmatched per family: utility greedy/prune2/bundle/scan/oracle')
for f in ('single','xor2','xor3','xor4','majority'):
 rr=[r for r in rows if r['family']==f and r['condition']=='matched'];print(f,*[round(st.mean(r['results'][m]['utility'] for r in rr),5) for m in ('greedy','prune2','bundle','scan','oracle')])
print('Cases',len(rows),'policies',len(rows)*len(modes),'all assertions passed')
with open('/mnt/data/rcio_rev3_results.json','w') as f:json.dump(rows,f,indent=1)
