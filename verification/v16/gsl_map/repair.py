"""Bounded illustrations for the Rev 4 correction. Not an authorization system."""
from fractions import Fraction as F
from scipy.optimize import linprog
from itertools import product

def grounded(graph,budget=128):
    """Finite truth layer. Flat keyed equations with K3 operations.
    Dispositions are read only from the returned sealed result in a later layer."""
    if not graph or len(graph)>budget:return 'INCOMPLETE'
    arity={'yes':0,'no':0,'ref':1,'neg':1,'or':2,'and':2}
    for op,*args in graph.values():
        if len(args)!=arity.get(op) or any(x not in graph for x in args):return 'INCOMPLETE'
    values=dict.fromkeys(graph,0)
    def step(op,*xs):
        v=[values[x] for x in xs]
        if op=='yes':return 1
        if op=='no':return -1
        if op=='ref':return v[0]
        if op=='neg':return -v[0]
        if op=='or':return max(v)
        if op=='and':return min(v)
    for _ in range(len(graph)+1):
        new={k:step(*v) for k,v in graph.items()}
        if values==new:return {k:{0:'UNGROUNDED',1:'TRUE',-1:'FALSE'}[v] for k,v in values.items()}
        values=new
    return 'INCOMPLETE'

def disposition(sealed,k,wanted):
    if not isinstance(sealed,dict) or k not in sealed:return 'INCOMPLETE'
    return sealed[k]==wanted

def tier(use,has_effect,current):
    if use not in ('archive','advisory','protected') or type(has_effect)!=bool:return 'HOLD'
    required=2 if has_effect or use=='protected' else int(use=='advisory')
    return 'ESCALATE' if current<required else 'CHECK_BINDINGS'

def branch_count(fanouts,cap,max_steps):
    """Complete regular tree, count every generated successor, not just leaves."""
    used=0; live=1
    for depth,fan in enumerate(fanouts,1):
        if type(fan)!=int or fan<1 or depth>max_steps or fan>(cap-used)//live:
            return 'INCOMPLETE',used
        live*=fan
        used+=live
    return 'COMPLETE',used

def solve(n,bands,query):
    """Small classical intersection LP. Bit masks describe joint presences.
    A floating solver proposes witnesses. Exact arithmetic checks both bounds
    or checks a positive lower bound on minimum violation. No tolerance pass."""
    if type(n)!=int or not 1<=n<=8 or len(bands)>256:return 'INCOMPLETE'
    if type(query)!=int or not 0<query<2**n:return 'INVALID'
    def row(mask):return [int((i & mask)==mask) for i in range(2**n)]
    A=[]; b=[]
    for mask,(lo,hi) in bands.items():
        if type(mask)!=int or not 0<mask<2**n or any(type(v) not in (int,F) for v in (lo,hi)) or not 0<=lo<=hi<=1:
            return 'INVALID'
        r=row(mask)
        A.extend([r,[-x for x in r]]);b.extend([hi,-lo])
    if not A:return (F(0),F(1))
    def optimum(c,slack=False):
        mat=[r+[-1] for r in A] if slack else A
        mass=[1]*(2**n)+([0] if slack else [])
        result=linprog(c,A_ub=mat,b_ub=list(map(float,b)),A_eq=[mass],b_eq=[1],
                       method='highs',options={'time_limit':2.0,'maxiter':5000})
        if not result.success:return None
        def exact(x):return F(float(x)).limit_denominator(10**6)
        x=list(map(exact,result.x))
        u=list(map(exact,result.ineqlin.marginals))
        v=exact(result.eqlin.marginals[0])
        dot=lambda a,y:sum(j*k for j,k in zip(a,y,strict=True))
        if min(x)<0 or dot(mass,x)!=1 or any(dot(r,x)>h for r,h in zip(mat,b)):return None
        if max(u)>0 or any(dot(col,u)+w*v>y for col,w,y in zip(zip(*mat),mass,c)):return None
        return dot(c,x) if dot(c,x)==dot(u,b)+v else None
    phase=optimum([0]*(2**n)+[1],True)
    if phase is None:return 'INCOMPLETE'
    if phase>0:return 'INCOHERENT'
    r=row(query)
    lo=optimum(r);hi=optimum([-x for x in r])
    return (lo,-hi) if lo!=None and hi!=None else 'INCOMPLETE'
