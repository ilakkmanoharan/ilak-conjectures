#!/usr/bin/env python3
"""Independent direct finite seed-relative discharge sweep; no suffix cache."""
import argparse,json,multiprocessing as mp
from audit import CATALOGUE,materialize


def sweep(args):
    raw,bound,limit=args
    z=materialize(raw);m=z["m"];a=z["a"];b=z["b"];c=set(z["c"])
    unresolved=0; maximum=0; witness=None; sample=[]
    for n in range(1,bound+1):
        if n in c:continue
        x=n
        for k in range(1,limit+1):
            q,r=divmod(x,m); x=a[r]*q+b[r]
            if x<n or x in c:break
        else:
            unresolved+=1
            if len(sample)<10:sample.append(n)
            continue
        if k>maximum:maximum=k;witness=n
    return {"id":z["id"],"name":z["name"],"bound":bound,"limit":limit,
            "unresolved":unresolved,"unresolved_examples":sample,
            "max_first_discharge":maximum,"witness":witness}


def report(bound,limit,workers):
    jobs=[(r,bound,limit) for r in CATALOGUE]
    if workers==1:rows=list(map(sweep,jobs))
    else:
        with mp.Pool(workers) as pool:rows=pool.map(sweep,jobs)
    return {"systems":len(rows),"bound":bound,"limit":limit,
            "unresolved":sum(r["unresolved"] for r in rows),
            "max_first_discharge":max(r["max_first_discharge"] for r in rows),"rows":rows}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--bound",type=int,default=1000000)
    p.add_argument("--limit",type=int,default=100000)
    p.add_argument("--workers",type=int,default=6)
    a=p.parse_args()
    print(json.dumps(report(a.bound,a.limit,a.workers),indent=2))
