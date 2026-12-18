"""KV-cache rerun of v1.3; same synthetic task, no production model."""
import torch, random, time, json, statistics
from pathlib import Path
import torch.nn.functional as F
import ncl_v13_oracle as old
W,H,V=old.W,old.H,old.V
# Screening rule fixed before running: >=99% accuracy; >=10% MAC reduction
# against generic packed control, <=1pp loss; not sufficient for admission.
ARMS=[('expanded',False,True,False,False),('role_tagged',True,False,False,False),('packed',False,False,2,False),('decisions_only',False,False,2,True)]
def tensors(rows,a):
 x,t=old.tensors(rows,a[1],a[2],a[3]);
 if a[4]:x=torch.cat([x[:,:8],x[:,8:9],x[:,11:12]],1);t=t[:,:x.shape[1]]
 return x,t

def kvforward(m,x,t,cache=None):
 b,n=x.shape;past=0 if cache is None else cache[0].shape[2]
 h=m.emb(x)+m.roles(t)+m.pos(torch.arange(past,past+n))
 def split(z):return z.view(b,n,H,W//H).transpose(1,2)
 q,k,v=[split(z) for z in m.qkv(m.n1(h)).chunk(3,-1)]
 if cache is not None:k=torch.cat([cache[0],k],2);v=torch.cat([cache[1],v],2)
 z=F.scaled_dot_product_attention(q,k,v,is_causal=cache is None).transpose(1,2).reshape(b,n,W)
 h=h+m.o(z);h=h+m.ff(m.n2(h));return m.out(h),(k,v)

def mac(p,g,cache):
 def full(n):return n*(8*W*W+W*V)+W*n*(n+1)
 return full(p)+sum(8*W*W+W*V+2*W*(p+i) for i in range(1,g)) if cache else sum(full(p+i) for i in range(g))

@torch.no_grad()
def evaluate(m,a,cached):
 p=8 if a[3]==2 else old.L;out=[];start=time.perf_counter()
 for i in range(0,len(old.test),128):
  x,t=tensors(old.test[i:i+128],a);g=x.shape[1]-p;x,t=x[:,:p],t[:,:p];pred=[];cache=None
  for j in range(g):
   if cached:log,cache=kvforward(m,x if j==0 else x[:,-1:],t if j==0 else t[:,-1:],cache)
   else:log=m(x,t)
   y=log[:,-1].argmax(-1,keepdim=True);pred.append(y);x=torch.cat([x,y],1);t=torch.cat([t,torch.zeros_like(y)],1)
  out.append(torch.cat(pred,1))
 pp=torch.cat(out);correct=exact=0
 for row,z in zip(old.test,pp.tolist()):
  A,B,C,D,e,d=row[4];gold=row[2]
  if a[2]:op,op2=z[2],z[8];ok=z==[23,24,op,25,12,26,13,27,op2,28,29,22];target=row[3]
  elif a[4]:op,op2=z;ok=True;target=[gold[0],gold[3]]
  else:op,op2=z[0],z[3];ok=z==[op,12,13,op2,22];target=gold
  ok=ok and op in (18,19) and op2 in (20,21);exact+=z==target
  y=C+D if op==18 else C-D;y=y*2 if op2==20 else y+1
  ans=C+D if A>B and not e else C-D;ans=ans*2 if d else ans+1;correct+=ok and y==ans
 return pp,correct,exact,time.perf_counter()-start,p,g

def run(a,seed):
 torch.manual_seed(seed);rng=random.Random(seed);m=old.Net();opt=torch.optim.AdamW(m.parameters(),lr=.003);x,t=tensors(old.train,a);p=8 if a[3]==2 else old.L
 steps=round(old.STEPS*old.mac(18)/old.mac(x.shape[1]-1))
 for i in range(steps):
  idx=torch.tensor(rng.choices(range(len(old.train)),k=old.B));xx,tt=x[idx],t[idx];log=m(xx[:,:-1],tt[:,:-1]);loss=F.cross_entropy(log[:,p-1:].reshape(-1,V),xx[:,p:].reshape(-1));opt.zero_grad();loss.backward();opt.step()
 m.eval();u=evaluate(m,a,False);c=evaluate(m,a,True);assert torch.equal(u[0],c[0]);times=[[],[]]
 for i in range(3):
  for mode in ([0,1] if i%2==0 else [1,0]):
   q=evaluate(m,a,bool(mode));assert q[1:3]==c[1:3];times[mode].append(q[3])
 _,correct,exact,_,p,g=c
 return dict(arm=a[0],seed=seed,n=len(old.test),correct=correct,exact_trace=exact,p=p,g=g,params=sum(v.numel() for v in m.parameters()),train_forward_MAC_proxy=steps*old.B*old.mac(x.shape[1]-1),cached_MAC_per_item=mac(p,g,True),uncached_MAC_per_item=mac(p,g,False),cached_median_ms=1000*statistics.median(times[1]),uncached_median_ms=1000*statistics.median(times[0]),identical_cached_predictions=True,kv_payload_bytes_per_item=2*(p+g-1)*W*4)
if __name__=='__main__':
 res=[]
 for seed in (10,20):
  for a in ARMS:
   z=run(a,seed);res.append(z);print(json.dumps(z),flush=True)
   Path('/mnt/data/ncl_v21_cached_probe_results.json').write_text(json.dumps({'results':res,'limitations':'Same synthetic fixed task/splits as v1.3, 2 seeds, matched approximate training forward MACs, fixed output length, three alternating timing runs, no real language or full GSL/PAL/BLT. Logical MACs not hardware FLOPs, excludes elementwise operations, memory traffic, offline encoding and executor. CPU timing includes tensor construction, decoding and answer scoring. Decision-only omits predetermined operand identities and EOS; no extra task information.'},indent=2))
