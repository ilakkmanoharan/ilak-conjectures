#!/usr/bin/env python3
"""Direct, seed-relative finite descent/entry audit and no-uniform-horizon witnesses."""
from math import gcd
from audit import CATALOGUE, materialize, step
from gfgcf import compose_affine, itinerary_class
import argparse,json


def discharge(z,n,limit):
    c=set(z["c"])
    if n in c: return 0
    x=n
    for k in range(1,limit+1):
        x=step(z,x)
        if x<n or x in c: return k
    return None


def row(z,bound,limit,depths):
    c=set(z["c"])
    m=z["m"]; a=z["a"]; b=z["b"]
    maxima=0; witness=None; unresolved=0
    minimums={i:None for i in depths}
    for n in range(1,bound+1):
        if n in c: continue
        x=n
        k=1
        while k<=limit:
            q,r=divmod(x,m)
            x=a[r]*q+b[r]
            if x<n or x in c:break
            k+=1
        if k>limit: unresolved+=1
        elif k>maxima: maxima=k;witness=n
        for d in depths:
            if d<k and minimums[d] is None:minimums[d]=n
    # One positive slope unit-residue self-loop gives arbitrarily long surviving cylinders.
    r=next((r for r,A in enumerate(a) if A>m and gcd(A,m)==1),None)
    if r is None:
        assert z["id"]==0
        block=[1,0] # ordinary Collatz odd-even block
    else:
        block=[r]
    word=block*6
    congr=itinerary_class(z,word)
    assert congr is not None
    r0,d=congr
    lower=max(c)+1
    for j in range(1,len(word)+1):
        A,B,D=compose_affine(z,word[:j])
        assert A>D
        lower=max(lower,(-B + A-D-1)//(A-D))
    seed=r0+max(0,(lower-r0+d-1)//d)*d
    assert seed>max(c)
    x=seed
    for _ in word:
        x=step(z,x)
        assert x>=seed and x not in c
    return {"id":z["id"],"name":z["name"],"bound":bound,"limit":limit,
            "max_observed_first_discharge":maxima,"witness":witness,
            "unresolved":unresolved,"minimum_survivors":minimums,
            "expanding_word_block":block,"six_repeat_example":{"seed":seed,"modulus":d,"steps":len(word)}}


def report(bound=100000,limit=20000,depths=(1,2,4,8,16,32,64,128,256,512,1024)):
    rows=[row(materialize(z),bound,limit,depths) for z in CATALOGUE]
    return {"systems":len(rows),"bound":bound,"limit":limit,
            "unresolved":sum(r["unresolved"] for r in rows),
            "global_max_first_discharge":max(r["max_observed_first_discharge"] for r in rows),
            "rows":rows}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--bound",type=int,default=100000)
    p.add_argument("--limit",type=int,default=20000)
    a=p.parse_args()
    print(json.dumps(report(a.bound,a.limit),indent=2))
