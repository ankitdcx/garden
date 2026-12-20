import tempfile,unittest,sqlite3
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import random
import repair as r, fence as f
from contracts4 import triple
class Semantics(unittest.TestCase):
    def test_disposition(self):
        d=r.grounded({'q':('neg','q'),'p':('ref','q'),'t':('ref','t'),'u':('neg','t')})
        self.assertEqual(set(d.values()),{'UNGROUNDED'})
        self.assertTrue(r.disposition(d,'q','UNGROUNDED'))
    def test_partial(self):
        self.assertEqual(r.grounded({'t':('yes',),'a':('or','b','t'),'b':('ref','a')})['b'],'TRUE')
    def test_dynamic(self):
        self.assertEqual(r.grounded({'x':('ref','?')}),'INCOMPLETE')
    def test_tier(self):
        self.assertEqual(r.tier('advisory',False,1),'CHECK_BINDINGS')
        self.assertEqual(r.tier('advisory',True,1),'ESCALATE')
        self.assertEqual(r.tier('protected',False,1),'ESCALATE')
        self.assertEqual(r.tier('?',False,1),'HOLD')
    def test_cap(self):
        for d in [1,2,10,30]:
            status,n=r.branch_count([2]*d,100,30)
            self.assertLessEqual(n,100)
            self.assertEqual(status,'COMPLETE' if d<10 else 'INCOMPLETE')
    def test_bands(self):
        bands=dict.fromkeys([1,2,4],(F(4,10),F(5,10)))
        bands.update(dict.fromkeys([3,5,6],(F(1,10),F(2,10))))
        self.assertEqual(r.solve(3,bands,7),(0,F(1,5)))
    def test_four(self):
        s=F(1,3)
        self.assertEqual(triple(s,s,s,0,0,0),(0,0))
        d={i:(s,s) if i.bit_count()==1 else (0,0) for i in range(1,16) if i.bit_count()<=2}
        self.assertEqual(r.solve(4,d,15),'INCOHERENT')
        self.assertEqual(r.solve(9,{},1),'INCOMPLETE')
    def test_model(self):
        rng=random.Random(40)
        for _ in range(40):
            counts=[rng.randrange(1,50) for j in range(8)]
            bands={m:(F(sum(w for i,w in enumerate(counts) if i&m==m),sum(counts)),)*2 for m in [1,2,4,3,5,6]}
            self.assertEqual(r.solve(3,bands,7),triple(*(x[0] for x in bands.values())))
class Sink(unittest.TestCase):
    def setUp(self):
        folder=tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.db=Path(folder.name)/'sink'
        f.init(self.db)
        self.t=f.issue(self.db,'a','p',0)
    def test_replay(self):
        db=self.db
        self.assertEqual(f.apply(db,self.t,'a','p',1,lost_ack=True),'DELIVERY_UNKNOWN')
        f.epoch(db,False); f.epoch(db,True)
        self.assertEqual(f.issue(db,'a','p',2),'RECONCILE')
        self.assertEqual(f.reconcile(db,'a','p',False),'HOLD')
        self.assertEqual(f.reconcile(db,'a','p'),'DONE')
        self.assertEqual(f.apply(db,self.t,'a','p',2),'ALREADY_RECORDED')
        self.assertEqual(f.apply(db,self.t,'a','q',2),'REJECT')
        self.assertEqual(f.apply(db,self.t,'b','p',2),'REJECT')
    def test_late(self):
        db=self.db
        self.assertEqual(f.apply(db,self.t,'a','p',1,False),'HOLD')
        f.epoch(db,False)
        self.assertEqual(f.apply(db,self.t,'a','p',1),'DENY')
        f.epoch(db,True)
        self.assertEqual(f.reconcile(db,'a','p'),'CANCELLED_NO_EFFECT')
        t=f.issue(db,'a','p',2)
        self.assertGreater(t,self.t)
        self.assertEqual(f.apply(db,self.t,'a','p',2),'STALE')
        self.assertEqual(f.apply(db,t,'a','p',2),'RECORDED')
    def test_restart(self):
        f.init(self.db)
        with ThreadPoolExecutor(4) as pool:
            tokens=list(pool.map(lambda i:f.issue(self.db,str(i),'payload',1),range(16)))
        self.assertEqual(sorted(t[1] for t in tokens),list(range(2,18)))
        winner=tokens.index(max(tokens))
        self.assertEqual(f.apply(self.db,max(tokens),str(winner),'payload',2),'RECORDED')
        self.assertEqual(f.apply(self.db,self.t,'a','p',2),'STALE')
    def test_lease(self):
        self.assertEqual(f.apply(self.db,self.t,'a','p',3,skew=1),'STALE')
        self.assertEqual(f.apply(self.db,self.t,'a','p',1,skew=None),'HOLD')
    def test_simultaneous(self):
        with ThreadPoolExecutor(4) as pool:
            outcomes=list(pool.map(lambda i:f.apply(self.db,self.t,'a','p',2),range(16)))
        self.assertEqual(outcomes.count('RECORDED'),1)
        self.assertEqual(outcomes.count('ALREADY_RECORDED'),15)
    def test_batch(self):
        for i in range(12):
            if i==5:f.epoch(self.db,False)
            t=f.issue(self.db,str(i),'p',i)
            if i<5:self.assertEqual(f.apply(self.db,t,str(i),'p',i),'RECORDED')
            else:self.assertEqual(t,'DENY')
