import torch, random, time, json
from torch import nn
import torch.nn.functional as F
from pathlib import Path
torch.set_num_threads(3)
# Tokens: 0..9 values, 10..15 input role labels, 16 BOS,17 GO,
# 18 ADD,19 SUB,20 DOUBLE,21 INC,22 EOS, 23..29 verbose syntax.
W=48; L=14; V=30; H=4; B=64; STEPS=180

def dataset(n,seed,test):
 r=random.Random(seed); rows=[]; seen=set()
 while len(rows)<n:
  v=tuple(r.randrange(10) for _ in range(4))+(r.randrange(2),r.randrange(2))
  if (sum((i+3)*k for i,k in enumerate(v))%5==0)!=test or v in seen:continue
  seen.add(v); order=list(range(6)); r.shuffle(order); x=[16]; t=[0]
  for i in order:x.extend([10+i,v[i]]); t.extend([0,i+1])
  x.append(17); t.append(0); a,b,c,d,e,m=v; op=18 if a>b and not e else 19; op2=20 if m else 21
  compact=[op,12,13,op2,22]; verbose=[23,24,op,25,12,26,13,27,op2,28,29,22]
  rows.append((x,t,compact,verbose,v))
 return rows
train=dataset(5000,71,False); test=dataset(1600,72,True)
class Net(nn.Module):
 def __init__(self):
  super().__init__(); self.emb=nn.Embedding(V,W); self.roles=nn.Embedding(7,W); self.pos=nn.Embedding(32,W); self.qkv=nn.Linear(W,3*W); self.o=nn.Linear(W,W); self.n1=nn.LayerNorm(W); self.n2=nn.LayerNorm(W); self.ff=nn.Sequential(nn.Linear(W,2*W),nn.GELU(),nn.Linear(2*W,W)); self.out=nn.Linear(W,V)
 def forward(self,x,t):
  b,n=x.shape; h=self.emb(x)+self.roles(t)+self.pos(torch.arange(n)); q,k,v=self.qkv(self.n1(h)).chunk(3,-1)
  def split(z):return z.view(b,n,H,W//H).transpose(1,2)
  a=F.scaled_dot_product_attention(split(q),split(k),split(v),is_causal=True).transpose(1,2).reshape(b,n,W); h=h+self.o(a); h=h+self.ff(self.n2(h)); return self.out(h)
def tensors(rows,typed,verbose,canonical=False):
 i=3 if verbose else 2
 if canonical==2:
  return torch.tensor([[16]+list(r[4])+[17]+r[i] for r in rows]),torch.tensor([[0]*(8+len(r[i])) for r in rows])
 if canonical:
  return torch.tensor([[16]+[k for j,v in enumerate(r[4]) for k in (10+j,v)]+[17]+r[i] for r in rows]),torch.tensor([[0]*(L+len(r[i])) for r in rows])
 return torch.tensor([r[0]+r[i] for r in rows]),torch.tensor([(r[1] if typed else [0]*L)+[0]*len(r[i]) for r in rows])
def mac(n):return n*(8*W*W+W*V)+2*n*n*W

def run(name,typed,verbose,seed,canonical=False):
 torch.manual_seed(seed); rng=random.Random(seed); model=Net(); opt=torch.optim.AdamW(model.parameters(),lr=.003); x,t=tensors(train,typed,verbose,canonical); length=8 if canonical==2 else L; steps=round(STEPS*mac(18)/mac(x.shape[1]-1)); start=time.perf_counter()
 for i in range(steps):
  idx=torch.tensor(rng.choices(range(len(train)),k=B)); xx=x[idx]; tt=t[idx]; p=model(xx[:,:-1],tt[:,:-1]); loss=F.cross_entropy(p[:,length-1:].reshape(-1,V),xx[:,length:].reshape(-1)); opt.zero_grad(); loss.backward(); opt.step()
 tr=time.perf_counter()-start; model.eval(); exact=valid=correct=cost=generated=0; start=time.perf_counter()
 with torch.no_grad():
  for i in range(0,len(test),128):
   rows=test[i:i+128]; xx,tt=tensors(rows,typed,verbose,canonical); target=xx[:,length:]; xx=xx[:,:length]; tt=tt[:,:length]; preds=[]
   for j in range(target.shape[1]):
    cost+=len(rows)*mac(xx.shape[1]); p=model(xx,tt)[:,-1].argmax(-1,keepdim=True); preds.append(p); xx=torch.cat([xx,p],1); tt=torch.cat([tt,torch.zeros_like(p)],1)
   pp=torch.cat(preds,1); exact+=int((pp==target).all(1).sum()); generated+=pp.numel()
   for row,p in zip(rows,pp.tolist()):
    if verbose:
     op,op2=p[2],p[8]; ok=p==[23,24,op,25,12,26,13,27,op2,28,29,22]
    else:op,op2=p[0],p[3]; ok=p==[op,12,13,op2,22]
    ok=ok and op in (18,19) and op2 in (20,21); valid+=ok
    a,b,c,d,e,m=row[4]; y=c+d if op==18 else c-d; y=y*2 if op2==20 else y+1; gold=c+d if a>b and not e else c-d; gold=gold*2 if m else gold+1; correct+=ok and y==gold
 return dict(arm=name,seed=seed,parameters=sum(p.numel() for p in model.parameters()),train_steps=steps,train_seconds=tr,train_forward_MAC_proxy=steps*B*mac(x.shape[1]-1),eval_seconds=time.perf_counter()-start,n=len(test),exact_trace=exact,valid_trace=valid,correct_answer=correct,generated_positions=generated,inference_MAC_proxy=cost)
if __name__=='__main__':
 results=[]
 for seed in [10,20]:
  for name,typed,verbose,canonical in [('D_generic',False,False,False),('F_oracle_roles',True,False,False),('V_verbose',False,True,False),('C_canonical_fields',False,False,True),('P_packed_fields',False,False,2)]:
   result=run(name,typed,verbose,seed,canonical); results.append(result); print(json.dumps(result),flush=True); Path('/mnt/data/ncl_v13_oracle_results.json').write_text(json.dumps({'results':results,'notes':'Synthetic one-layer Transformer; oracle role tags duplicate explicit labels; D/F identical output DSL, executor and architecture; V synthetic expanded word-like trace, not natural CoT or PAL. Fixed generation lengths, no KV cache. MAC proxy ignores embeddings, elementwise, backward, executor and causal triangle; wall time evaluation includes executor but not offline dataset creation. Held-out tuples disjoint, same test set across seeds. Not full GSL or adaptive-patch model.'},indent=2))
