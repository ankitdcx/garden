"""Single resource, principal and authority. Logical time. SQLite insertion is the only effect."""
from effect_check import writer

def init(db):
    with writer(db) as c:
        c.execute('CREATE TABLE IF NOT EXISTS authority(slot INTEGER PRIMARY KEY, epoch INTEGER, serial INTEGER, high INTEGER, allowed INTEGER)')
        c.execute('INSERT OR IGNORE INTO authority VALUES(1,1,0,0,1)')
        c.execute('CREATE TABLE IF NOT EXISTS ticket(k TEXT, body TEXT, epoch INTEGER, serial INTEGER, expiry INTEGER, state TEXT, PRIMARY KEY(epoch,serial),UNIQUE(serial))')
        c.execute('CREATE TABLE IF NOT EXISTS effect(k TEXT PRIMARY KEY, body TEXT, epoch INTEGER, serial INTEGER UNIQUE)')

def epoch(db,allow):
    with writer(db) as c:
        c.execute('UPDATE authority SET epoch=epoch+1,allowed=?',(int(allow),))

def issue(db,k,body,now,ttl=4):
    if not 0<ttl<=4:return 'HOLD'
    with writer(db) as c:
        ep,num,high,ok=c.execute('SELECT epoch,serial,high,allowed FROM authority').fetchone()
        old=c.execute('SELECT body,state FROM ticket WHERE k=? ORDER BY serial DESC LIMIT 1',(k,)).fetchone()
        if old:
            if old[0]!=body:return 'REJECT'
            if old[1]!='CANCELLED':return 'RECONCILE'
        if not ok:return 'DENY'
        c.execute('UPDATE authority SET serial=serial+1')
        c.execute('INSERT INTO ticket VALUES(?,?,?,?,?,?)',(k,body,ep,num+1,now+ttl,'OPEN'))
        return ep,num+1

def apply(db,token,k,body,now,connected=True,skew=0,lost_ack=False):
    if not connected or skew is None or skew<0:return 'HOLD'
    with writer(db) as c:
        t=c.execute('SELECT k,body,expiry,state FROM ticket WHERE epoch=? AND serial=?',token).fetchone()
        if not t or t[:2]!=(k,body):return 'REJECT'
        if t[3]=='DONE':return 'ALREADY_RECORDED'
        ep,high,ok=c.execute('SELECT epoch,high,allowed FROM authority').fetchone()
        if not ok:return 'DENY'
        if t[3]!='OPEN' or ep!=token[0] or token[1]<=high or now+skew>=t[2]:return 'STALE'
        c.execute('INSERT INTO effect VALUES(?,?,?,?)',(k,body,*token))
        c.execute('UPDATE ticket SET state="DONE" WHERE serial=?',(token[1],))
        c.execute('UPDATE authority SET high=?',(token[1],))
    return 'DELIVERY_UNKNOWN' if lost_ack else 'RECORDED'

def reconcile(db,k,body,reachable=True,local_receipts=None):
    # Simulated trusted final receipts. Missing receipt never proves non-delivery.
    if local_receipts and k in local_receipts:
        return 'DONE' if local_receipts[k]==body else 'REJECT'
    if not reachable:return 'HOLD'
    with writer(db) as c:
        done=c.execute('SELECT body FROM effect WHERE k=?',(k,)).fetchone()
        if done:return 'DONE' if done[0]==body else 'REJECT'
        last=c.execute('SELECT body FROM ticket WHERE k=? ORDER BY serial DESC LIMIT 1',(k,)).fetchone()
        if not last:return 'HOLD'
        if last[0]!=body:return 'REJECT'
        # Sink cancels outstanding attempts atomically with checking absence.
        c.execute('UPDATE ticket SET state="CANCELLED" WHERE k=? AND state="OPEN"',(k,))
        return 'CANCELLED_NO_EFFECT'
