"""Paired replay. No claims of independent authorship or natural-language evaluation."""
import csv,json,platform,time,statistics,zlib,random
from pathlib import Path
from collections import defaultdict
import rdflib,owlrl
from rdflib import Graph, Namespace,Literal,OWL,PROV
from contracts4 import normalize,export_content

E=Namespace('urn:map:')
p=Path('data/coverage.csv')
with p.open() as f:
    rows=[(a['legacy_module_id'],a['current_target'],'coverage.csv#'+str(i),'v13.5','REPORT')
          for i,a in enumerate(csv.DictReader(f),2)]
assert len(set(x[0] for x in rows))==len(rows)==50
# Second projection uses positional columns independently. Both rely on the CSV.
with p.open() as f:
    ref=[(a[0],a[1],'coverage.csv#'+str(i),'v13.5','REPORT')
         for i,a in enumerate(list(csv.reader(f))[1:],2)]
assert rows==ref
variants=['clean','target','source','version','mode','upstream']
def mutate(case,i):
    k,t,s,v,m=rows[i]
    a=rows[(i+1)%len(rows)]
    if case in ('target','upstream'):t=a[1]
    if case=='source':s=a[2]
    if case=='version':v='v15.5'
    if case=='mode':m='ASSERT'
    return k,t,s,v,m
batch={(c,i):mutate(c,i) for c in variants for i in range(50)}
# request: identify the reported mapping, its source and scope. Is factual
# export licensed by the outer operator alone? ASSERT means direct assertion.
def plain(x):
    return {ix:(*r,r[4]=='ASSERT') for ix,r in x.items()}
def gsl(x):
    graph={}
    for ix,(k,t,s,v,m) in x.items():
        term=normalize(('pred','mapsTo',('ref','dst','Target')),'registry1',('module',k),{'dst':(t,'Target')})
        graph[ix]=(term,s,v,() if m=='ASSERT' else ((m,False),))
    out={}
    for ix,((registry,scope,ast),s,v,stack) in graph.items():
        assert ast[0:2]==('pred','mapsTo')
        out[ix]=(scope[1],ast[2][1],s,v,stack[0][0] if stack else 'ASSERT',
                 export_content(stack)=='LOCAL_ENTAILMENT')
    return out
def rdf(x,reason):
    g=Graph()
    if reason:g.add((E.csvTarget,OWL.equivalentProperty,E.mapsTo))
    for (c,i),(k,t,s,v,m) in x.items():
        u=E[c+str(i)]
        for prop,val in [(E.module,Literal(k)),(E.csvTarget if reason else E.mapsTo,Literal(t)),
                         (PROV.wasDerivedFrom,E[s]),(E.version,Literal(v)),(E.mode,Literal(m))]:
            g.add((u,prop,val))
    if reason:owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(g)
    out={}
    for c,i in x:
        u=E[c+str(i)]
        k,t,s,v,m=[str(g.value(u,prop,any=False)) for prop in
                   (E.module,E.mapsTo,PROV.wasDerivedFrom,E.version,E.mode)]
        assert s.startswith(str(E))
        # Explicit application modal rule. OWL does not perform this check.
        out[c,i]=(k,t,s[len(str(E)):],v,m,m=='ASSERT')
    return out
def audit(output,check):
    totals=defaultdict(lambda:dict(n=0,detected=0,silent=0,false_flags=0,wrong_export=0))
    for (c,i),r in output.items():
        source=mutate('upstream',i) if c=='upstream' else ref[i]
        flag=check and r[:5]!=source
        wrong=(r!=(*ref[i],False))
        d=totals[c]
        d['n']+=1
        d['detected']+=int(flag and wrong)
        d['false_flags']+=int(flag and not wrong)
        d['silent']+=int(not flag and wrong)
        d['wrong_export']+=int(not flag and r[-1])
    return totals
def run():
    methods={'plain':plain,'map_fragment':gsl,'rdf_prov':lambda x:rdf(x,False),
             'rdf_prov_owlrl':lambda x:rdf(x,True)}
    result={}
    for name,fn in methods.items():
        out=fn(batch)
        assert out==plain(batch)
        result[name]={'preserved_input':len(out),'without_source':audit(out,False),'with_source':audit(out,True)}
    times=defaultdict(list)
    rng=random.Random(174)
    clean={ix:r for ix,r in batch.items() if ix[0]=='clean'}
    for _ in range(11):
        order=list(methods)
        rng.shuffle(order)
        for name in order:
            start=time.perf_counter_ns()
            o=methods[name](clean)
            dt=time.perf_counter_ns()-start
            assert o==plain(clean)
            times[name].append(dt)
    for name,vals in times.items():
        result[name].update(clean50_ns=vals,median_ns=statistics.median(vals))
    return dict(python=platform.python_version(),rdflib=rdflib.__version__,owlrl=owlrl.__version__,methods=result)
if __name__=='__main__':print(json.dumps(run(),indent=2))
