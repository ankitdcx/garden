"""Local transaction example. Only effect is insertion into an isolated SQLite ledger.
A ticket is a simulated trusted record ID. No remote actions or outside services.
"""
from concurrent.futures import ThreadPoolExecutor
import sqlite3, tempfile, threading, json
from pathlib import Path
from contextlib import closing,contextmanager

@contextmanager
def writer(db):
    with closing(sqlite3.connect(db,timeout=3,isolation_level=None)) as c:
        c.execute('BEGIN IMMEDIATE')
        try:
            yield c
            c.execute('COMMIT')
        except BaseException:
            if c.in_transaction:c.execute('ROLLBACK')
            raise

def init(db):
    with writer(db) as c:
        c.execute('CREATE TABLE state(epoch INTEGER, allowed INTEGER, consent INTEGER, snapshot INTEGER)')
        c.execute('INSERT INTO state VALUES(1,1,1,1)')
        c.execute('CREATE TABLE ticket(id TEXT PRIMARY KEY, epoch INTEGER, snapshot INTEGER, expiry INTEGER, payload TEXT)')
        c.execute('CREATE TABLE effects(id TEXT PRIMARY KEY,payload TEXT)')
        c.execute('CREATE TABLE audit(id TEXT,decision TEXT,epoch INTEGER)')

def issue(db,k,payload,expiry):
    with writer(db) as c:
        epoch,ok,consent,snapshot=c.execute('SELECT * FROM state').fetchone()
        if not(ok and consent):return 'DENIED'
        c.execute('INSERT INTO ticket VALUES(?,?,?,?,?)',(k,epoch,snapshot,expiry,payload))
        return 'PREPARED'

def change(db,kind):
    sql={'revoke':'allowed=0','restore':'allowed=1','withdraw':'consent=0','correct':'snapshot=snapshot+1'}
    with writer(db) as c:c.execute('UPDATE state SET epoch=epoch+1,'+sql[kind])

def commit(db,k,payload,now,inject_failure=False):
    # now is an injected logical time at the decision step, not a production clock.
    with writer(db) as c:
        epoch,ok,consent,snapshot=c.execute('SELECT * FROM state').fetchone()
        t=c.execute('SELECT epoch,snapshot,expiry,payload FROM ticket WHERE id=?',(k,)).fetchone()
        if not t or t[3]!=payload:decision='REJECT'
        elif c.execute('SELECT 1 FROM effects WHERE id=?',(k,)).fetchone():decision='ALREADY_RECORDED'
        elif not ok or not consent:decision='DENY'
        elif t[:2]!=(epoch,snapshot) or type(now)!=int or now>=t[2]:decision='STALE'
        else:
            c.execute('INSERT INTO effects VALUES(?,?)',(k,payload))
            if inject_failure:raise RuntimeError('simulated interruption')
            decision='RECORDED'
        c.execute('INSERT INTO audit VALUES(?,?,?)',(k,decision,epoch))
        return decision

def probe():
    with tempfile.TemporaryDirectory() as folder:
        db=Path(folder)/'demo.db'
        init(db)
        ready,done=threading.Event(),threading.Event()
        def task():
            issue(db,'a','sample',10)
            ready.set()
            if not done.wait(5):raise TimeoutError
            return commit(db,'a','sample',5)
        with ThreadPoolExecutor(max_workers=2) as pool:
            job=pool.submit(task)
            if not ready.wait(5):raise TimeoutError
            change(db,'revoke')
            done.set()
            result={'revoked_between_prepare_and_use':job.result()}
            change(db,'restore')
            result['old_after_restore']=commit(db,'a','sample',6)
            issue(db,'b','sample',12)
            change(db,'correct')
            result['changed_source']=commit(db,'b','sample',8)
            issue(db,'c','sample',14)
            result['expired']=commit(db,'c','sample',14)
            issue(db,'d','sample',20)
            try:commit(db,'d','sample',15,True)
            except RuntimeError:pass
            with closing(sqlite3.connect(db)) as c:
                result['effects_before_retry']=c.execute('SELECT count(*) FROM effects').fetchone()[0]
            result['duplicate_race']=sorted(pool.map(lambda _:commit(db,'d','sample',16),range(2)))
            issue(db,'e','sample',24)
            change(db,'withdraw')
            result['withdrawn']=commit(db,'e','sample',17)
        with closing(sqlite3.connect(db)) as c:
            result['effect_ids']=[r[0] for r in c.execute('SELECT id FROM effects')]
            result['audit_count']=c.execute('SELECT count(*) FROM audit').fetchone()[0]
        return result
if __name__=='__main__':print(json.dumps(probe(),indent=2))
