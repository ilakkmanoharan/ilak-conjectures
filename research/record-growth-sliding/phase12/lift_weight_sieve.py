"""Exact canonical-endpoint lift-weight splice sieve.
For each surviving word at t, search strict replacement words with a_w<=a_v
and dominating gain. The endpoint of the least positive representative lies
in [1,3^a]; hence affine alignment uses only a nonnegative quotient.
Compute a sufficient weight-decrease certificate for all input weights <=K.
"""
from pathlib import Path
from dataclasses import dataclass
from collections import defaultdict
import argparse,json,hashlib,struct

@dataclass(frozen=True,slots=True)
class Word:
    t:int; a:int; r:int; x:int; bits:int
    @property
    def weight(self): return (self.r-1).bit_count()

def enumerate_levels(H):
    powers=[3**i for i in range(H+1)]
    levels=[[Word(0,0,1,1,0)]]
    for t in range(1,H+1):
        current=[]
        for v in levels[-1]:
            for b in (0,1):
                a=v.a+b
                if powers[a]<=1<<t: continue
                lifted=(v.x%2!=b)
                r=v.r+((1<<(t-1)) if lifted else 0)
                y=v.x+(powers[v.a] if lifted else 0)
                x=(3*y+1)//2 if b else y//2
                assert 1<=r<=1<<t and 1<=x<=powers[a]
                current.append(Word(t,a,r,x,(v.bits<<1)|b))
        levels.append(current)
    return levels,powers

def exact_word(n,t):
    x=n;o=0;bits=0
    for j in range(1,t+1):
        b=x&1;bits=(bits<<1)|b;o+=b
        x=(3*x+1)//2 if b else x//2
        assert 3**o>1<<j
    return x,o,bits

def failure(n,limit=4096):
    x=n;a=0
    for j in range(1,limit+1):
        b=x&1;a+=b
        if 3**a<1<<j:return j
        x=(3*x+1)//2 if b else x//2
    return None

def certinfo(v,w,powers,K):
    av,aw=powers[v.a],powers[w.a]
    assert av%aw==0 and (v.x-w.x)%aw==0
    c=av//aw;d=(v.x-1)//aw
    # m = w.r + 2^s (d+c*q); n=r+2^t q.
    assert v.x==w.x+aw*d
    nwt=v.weight; bound=w.weight+d.bit_count()+c.bit_count()*(K-nwt)
    if bound>=K:return None
    # t>=s follows from relative gains and a_w<=a_v.
    return bound,c,d

def run(H,K,out):
    levels,pow3=enumerate_levels(H)
    # Map (odd count, endpoint) -> Pareto records (length, representative weight).
    index={}
    # Each entry in the dyadic table: 0 = no certificate, 1 = direct failure,
    # 2 = same-odd budget decrease, 3 = different-odd budget decrease.
    table=bytearray(1<<H)
    # Populate failures: all residues failing by H.
    table[:]=bytes([1])*(1<<H)
    # Survivors only; their prefixes can certify arithmetic discharge using induction.
    for v in levels[H]:table[(v.r-1)]=0
    # Best witness per surviving prefix. Inherited certificates are encoded by
    # earliest prefix; use a table assignment by residue rather than quadratic lookup.
    cert_by_level=[]; summary=[]; examples=[]; checked=0
    for t in range(H+1):
        for w in levels[t]:
            key=(w.a,w.x)
            rec=index.setdefault(key,[])
            if not rec or w.weight<rec[-1].weight:
                rec.append(w)
        certs={}
        if not t:
            cert_by_level.append(certs);continue
        for v in levels[t]:
            if v.weight>K:continue
            best=None
            # a_w=0 would imply G_w<=1<G_v, so start at 1.
            for a in range(1,v.a+1):
                aw=pow3[a]
                # positive residue in [1,aw]
                x=(v.x-1)%aw+1
                rec=index.get((a,x),())
                # For fixed a maximum s is floor(log2(aw*2^t/av)).
                # Compare exact integers, scanning the Pareto front.
                for w in reversed(rec):
                    if aw*(1<<t)<pow3[v.a]*(1<<w.t):continue
                    info=certinfo(v,w,pow3,K)
                    if info is not None:
                        bound,c,d=info
                        key=(bound,t-w.t,w.weight,a!=v.a,w.r)
                        if best is None or key<best[0]:
                            best=(key,w,c,d)
                    break
            if best is None:continue
            key,w,c,d=best
            kind=2 if w.a==v.a else 3
            certs[v.r]=(kind,w,key[0],c,d)
            # Verify affine extension and weight transfer at feasible sample quotients.
            for q in (0,1,5,(1<<(K-v.weight))-1):
                if q.bit_count()>K-v.weight:continue
                n=v.r+(1<<t)*q;m=w.r+(1<<w.t)*(d+c*q)
                xn,an,bn=exact_word(n,t);xm,am,bm=exact_word(m,w.t)
                assert (xn,an,bn)==(xm,v.a,v.bits) and (am,bm)==(w.a,w.bits)
                assert (m-1).bit_count()<=key[0]<K
                hm=failure(m);hn=failure(n)
                if hm is not None:assert hm>w.t and hn is not None and hn<=t+hm-w.t
                checked+=1
            if len(examples)<24 or (kind==3 and not any(e["kind"]==3 for e in examples)):
                examples.append(dict(t=t,s=w.t,a=v.a,b=w.a,r=v.r,m0=w.r+(1<<w.t)*d,dyadic_weight=v.weight,bound=key[0],c=c,d=d,kind=kind,forward=format(v.bits,f'0{t}b'),replacement=format(w.bits,f'0{w.t}b')))
        cert_by_level.append(certs)
        summary.append(dict(t=t,surviving=len(levels[t]),direct_same=sum(z[0]==2 for z in certs.values()),direct_different=sum(z[0]==3 for z in certs.values())))
        if t%4==0:print('level',t,'surviving',len(levels[t]),'certs',len(certs),flush=True)
    inherited=[0,0,0,0];infeasible=0;first_horizon=[0]*(H+1)
    for v in levels[H]:
        if v.weight>K:
            # No input on this residue class can have <=K lifts.
            table[v.r-1]=4;infeasible+=1;continue
        for t in range(1,H+1):
            r=((v.r-1)&((1<<t)-1))+1
            c=cert_by_level[t].get(r)
            if c is not None:
                table[v.r-1]=c[0];inherited[c[0]]+=1;first_horizon[t]+=1;break
        else:inherited[0]+=1
    out.mkdir(parents=True,exist_ok=True)
    (out/'weight-table.bin').write_bytes(table)
    data=dict(H=H,K=K,table_sha256=hashlib.sha256(table).hexdigest(),table_bytes=len(table),surviving=len(levels[H]),infeasible=infeasible,uncovered=inherited[0],same_count=inherited[2],different_count=inherited[3],failed_by_H=table.count(1),verified_samples=checked,levels=summary,first_certificate_horizon=first_horizon,examples=examples)
    (out/'weight-sieve.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({k:v for k,v in data.items() if k not in ('examples','levels','first_certificate_horizon')},indent=2),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--H',type=int,default=20);p.add_argument('--K',type=int,default=10)
    p.add_argument('--out',type=Path,default=Path('.'))
    a=p.parse_args();assert 1<=a.H<=24 and a.K>=1;run(a.H,a.K,a.out)
