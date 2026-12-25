"""Exact CRT sieve for minimal strict coefficient survivors.
Every certificate replaces a prefix by a strictly surviving word of
at least equal gain, with a strictly smaller positive integer seed.
"""
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
import json,argparse
from math import gcd
@dataclass(frozen=True)
class W:
    bits:str
    A:int
    C:int
    D:int
    r:int # least positive representative
    x:int # endpoint on r
    a:int

def words(maxlen):
    levels=[[W("",1,0,1,1,1,0)]]
    for j in range(maxlen):
        out=[]
        for v in levels[-1]:
            for b in (0,1):
                A=v.A*(3 if b else 1); D=v.D*2
                if A<=D:continue
                C=v.C*(3 if b else 1)+v.D*b
                r=v.r+(v.D if v.x%2!=b else 0)
                x=(A*r+C)//D
                assert (A*r+C)%D==0 and 1<=r<=D
                out.append(W(v.bits+str(b),A,C,D,r,x,v.a+b))
        levels.append(out)
    return levels

def prefix(w,t):
    A,C,D=1,0,1
    for b in w.bits[:t]:
        if b=="1":A,C=3*A,3*C+D
        D*=2
    return A,C,D

def class_cert(r,T,v,w):
    # v given by parity prefix of length t; r is representative at T>=t.
    av,cv,dv=v
    # strict smaller seed for n>=1: L*n>R. Limit to cutoff<=1.
    L=dv*w.A-w.D*av
    R=w.D*cv-dv*w.C
    if L<0 or (L==0 and R>=0) or (L>0 and R>=L):return None
    x=(av*r+cv)//dv
    step=av*((1<<T)//dv)
    # w.D*(x+step*q) = w.C mod w.A
    c=w.D*step; b=w.C-w.D*x; g=gcd(c,w.A)
    if b%g:return None
    mod=w.A//g
    q=0 if mod==1 else (b//g*pow(c//g,-1,mod))%mod
    # All q cuts are exact powers of three.
    return (mod,q)

def reduced(classes):
    kept={}
    for (mod,q),w in sorted(classes.items()):
        m=mod
        contained=False
        while m>1:
            m//=3
            if (m,q%m) in kept:contained=True;break
        if not contained:kept[mod,q]=w
    return kept

def count(classes,r,T,D):
    total=3**D
    groups=[0,0,0]
    for mod,q in classes:
        assert total%mod==0
        k=total//mod
        if mod==1:
            assert k%3==0
            for c in range(3):groups[c]+=k//3
        else:groups[(r+(1<<T)*q)%3]+=k
    assert all(c<=total//3 for c in groups)
    return groups

def exact_failure(x,cap=4096):
    A,D=1,1
    for k in range(1,cap+1):
        if x&1:A*=3;x=(3*x+1)//2
        else:x//=2
        D*=2
        if A<D:return k
    return None

def audit_certificate(r,T,mod,q,t,w,v):
    n=r+(1<<T)*q
    a,c,d=v
    x=(a*n+c)//d
    assert (w.D*x-w.C)%w.A==0
    m=(w.D*x-w.C)//w.A
    assert 0<m<n
    y=m;A,C,D=1,0,1
    for b in w.bits:
        assert (y&1)==int(b)
        y=(3*y+1)//2 if y&1 else y//2
        A*=3 if b=="1" else 1;D*=2
        assert A>D
    assert y==x and w.A*d>=a*w.D
    hm=exact_failure(m);hn=exact_failure(n)
    if hm is not None:
        assert hm>len(w.bits)
        assert hn is not None and hn<=t+hm-len(w.bits)
    return n,m

def compute(T,S,out):
    levels=words(S); W_all=[w for lvl in levels[1:] for w in lvl]
    rows=[]; samples=0; universal=[]; baseline_total=all_total=0
    baseline_by_mod3=[0]*3;all_by_mod3=[0]*3
    for vT in levels[T]:
        classes={};base={}
        for t in range(T+1):
            v=prefix(vT,t)
            for w in W_all:
                key=class_cert(vT.r,T,v,w)
                if key is None:continue
                if key not in classes:
                    classes[key]=(t,w,v)
                if t==0 and key not in base:base[key]=(t,w,v)
        full=reduced(classes);base=reduced(base)
        bcnt=count(base,vT.r,T,S);fcnt=count(full,vT.r,T,S)
        assert all(a<=b for a,b in zip(bcnt,fcnt))
        baseline_total+=sum(bcnt);all_total+=sum(fcnt)
        for i in range(3):baseline_by_mod3[i]+=bcnt[i];all_by_mod3[i]+=fcnt[i]
        # Validate both the least nonnegative quotient and its successor for every antichain certificate.
        serialized=[]
        for (mod,q),(t,w,v) in full.items():
            n,m=audit_certificate(vT.r,T,mod,q,t,w,v)
            audit_certificate(vT.r,T,mod,q+mod,t,w,v)
            samples+=2
            if mod==1:universal.append({"r":vT.r,"bits":vT.bits,"t":t,"w":w.bits,"n":str(n),"m":str(m)})
            serialized.append({"mod":mod,"q":q,"t":t,"w":w.bits})
        rows.append({"r":vT.r,"bits":vT.bits,"baseline_counts":bcnt,"splice_counts":fcnt,"certificates":serialized})
    total=len(levels[T])*3**S
    result={"T":T,"S":S,"strict_forward_classes":len(levels[T]),"replacement_words":len(W_all),
       "common_modulus":str((1<<T)*3**S),"total_forward_surviving_residues":str(total),
       "baseline_total":str(baseline_total),"splice_total":str(all_total),
       "baseline_by_mod3":[str(x) for x in baseline_by_mod3],"splice_by_mod3":[str(x) for x in all_by_mod3],
       "audited_positive_samples":samples,"universal_forward_classes":universal,
       "rows":rows}
    out.write_text(json.dumps(result,separators=(",",":"))+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="rows"},indent=2))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--T",type=int,default=6);p.add_argument("--S",type=int,default=18)
    p.add_argument("--out",type=Path,default=Path(__file__).with_name("splice-sieve.json"))
    a=p.parse_args();assert 0<=a.T<=a.S<=24
    compute(a.T,a.S,a.out)
