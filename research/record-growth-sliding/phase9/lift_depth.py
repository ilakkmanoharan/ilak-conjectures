"""Exhaust a finite binary-lift budget, not a bound on the size of seeds.

A node (r,L) represents the ray fixed through L bits, with last lift at L-1
(except root). If its current representative fails at horizon h, the next
lift must occur at a position j in [L,h-1]. Each candidate's prefix is
verified. Results are finite certificates, never an infinite-depth proof.
"""
import argparse
import json
import time

def thresholds(cap):
    a, o, out = 1, 0, [0]
    for j in range(1, cap+1):
        while a <= (1 << j):
            a *= 3
            o += 1
        out.append(o)
    return out

def stopping(n, th):
    x, odd = n, 0
    for j in range(1, len(th)):
        w=x&1
        odd+=w
        if odd < th[j]:
            return j
        x=(3*x+1)//2 if w else x//2
    return None

def audit(depth, cap):
    th=thresholds(cap)
    nodes=[(1,0,stopping(1,th))]
    levels=[]
    for d in range(depth+1):
        unresolved=sum(h is None for _,_,h in nodes)
        level=dict(lift_count=d,admissible_nodes=len(nodes),unresolved=unresolved,
                   max_representative_bits=max((r.bit_length() for r,_,_ in nodes),default=0),
                   max_last_lift_horizon=max((L for _,L,_ in nodes),default=0),
                   max_first_failure=max((h for _,_,h in nodes if h is not None),default=0))
        levels.append(level)
        print(json.dumps(level),flush=True)
        if unresolved or d==depth:break
        children=[]
        tried=0
        for r,L,h in nodes:
            assert h is not None and h>L
            for j in range(L,h):
                s=r+(1<<j)
                assert 1<=s<=1<<(j+1)
                hh=stopping(s,th)
                tried+=1
                if hh is None or hh>j+1:children.append((s,j+1,hh))
        level["tested_next_lifts"]=tried
        assert len({(s,L) for s,L,_ in children})==len(children)
        nodes=children
    verified=max((lev["lift_count"] for lev in levels if lev["unresolved"]==0),default=-1)
    return {"horizon_cap":cap,"requested_depth":depth,"levels":levels,
            "all_lift_budgets_through":verified,
            "minimum_lifts_on_infinite_ray":verified+1,
            "full_depth_completed":verified==depth}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--depth",type=int,default=6)
    p.add_argument("--cap",type=int,default=4096)
    p.add_argument("--out",default="lift-depth.json")
    a=p.parse_args()
    result=audit(a.depth,a.cap)
    with open(a.out,"w") as f:json.dump(result,f,indent=2);f.write("\n")
