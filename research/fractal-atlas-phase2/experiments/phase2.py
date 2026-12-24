#!/usr/bin/env python3
"""Exact finite-depth residue classes, rational entropy certificates and bounded coupling.
Run: python3 phase2.py > phase2-evidence.json
Requires audit.py (catalogue), Python 3.10+. No convergence conclusion.
"""
from audit import CATALOGUE, materialize, step, basin
from collections import Counter
from dataclasses import dataclass
from math import gcd, log
import json

MAX_LIFTS=120_000
MAX_DEPTH=12
BRUTE_BOUND=300

def ceildiv(a,b): return -((-a)//b)
def alive(z, n, k, cycle):
    if n in cycle: return False
    x=n
    for _ in range(k):
        x=step(z,x)
        if x<n or x in cycle: return False
    return True

@dataclass(frozen=True)
class Node:
    r:int; D:int; A:int; B:int; lo:int; hi:int|None

    def minimum(self,z,k,cycle):
        x=self.r+ceildiv(self.lo-self.r,self.D)*self.D
        while self.hi is None or x<=self.hi:
            if alive(z,x,k,cycle): return x
            # All constraints besides cycle exclusions hold on the entire interval.
            # The affine maps have positive slope, hence finitely many preimages.
            x+=self.D
        return None

def extend(node,z):
    m=z["m"]
    for j in range(m):
        r=node.r+j*node.D
        y,rem=divmod(node.A*r+node.B,node.D)
        assert rem==0
        s=y%m; a=z["a"][s]; c=m*z["b"][s]-a*s
        A=a*node.A; B=a*node.B+c*node.D; D=m*node.D
        d=A-D; lo=node.lo; hi=node.hi
        if d>0: lo=max(lo,ceildiv(-B,d))
        elif d<0:
            top=B//(-d); hi=top if hi is None else min(hi,top)
        elif B<0: continue
        if hi is None or hi>=lo: yield Node(r,D,A,B,lo,hi)

def enumerate_survivors(z):
    cycle=set(z["c"])
    nodes=[(Node(0,1,1,0,1,None), Node(0,1,1,0,1,None).minimum(z,0,cycle))]
    records=[]
    for k in range(MAX_DEPTH+1):
        D=z["m"]**k
        index={n.r:n for n,_ in nodes}
        for x in range(1,BRUTE_BOUND+1):
            n=index.get(x%D)
            # independent cycle filter along the *given* orbit; descent checked by interval.
            y=x; avoids=y not in cycle
            for _ in range(k):
                y=step(z,y); avoids &= y not in cycle
            predicted=n is not None and n.lo<=x and (n.hi is None or x<=n.hi) and avoids
            assert predicted==alive(z,x,k,cycle),(z["id"],k,x)
        assert all(alive(z,mn,k,cycle) for _,mn in nodes)
        records.append({"depth":k,"classes":len(nodes),"minimum":min((mn for _,mn in nodes),default=None)})
        if not nodes or k==MAX_DEPTH or len(nodes)*z["m"]>MAX_LIFTS: break
        next_nodes=[]
        for parent,_ in nodes:
            for child in extend(parent,z):
                mn=child.minimum(z,k+1,cycle)
                if mn is not None: next_nodes.append((child,mn))
        nodes=next_nodes
    return records

def root_upper(a,m,k,S=10**8):
    # u/S is a rigorous upper bound on (a/m)^(1/k)
    target=a*S**k
    low=0; high=S*max(1,ceildiv(a,m))
    while low<high:
        mid=(low+high)//2
        if mid**k*m>=target: high=mid
        else: low=mid+1
    assert low**k*m>=target and (low==0 or (low-1)**k*m<target)
    return low

def entropy(z):
    m=z["m"]; counts=Counter(z["a"])
    if any(gcd(a,m)!=1 for a in counts): return None
    S=10**8
    for k in (2,4,8,16,32,64,128,256,512):
        numerator=sum(count*root_upper(a,m,k,S) for a,count in counts.items())
        denominator=m*S
        if numerator<denominator:
            return {"exponent_denominator":k,"rho_upper_num":numerator,"rho_upper_den":denominator,
                    "dimension_upper_approx":1+log(numerator/denominator)/log(m)}
    return None

def contraction(z):
    m=z["m"]
    # T(n)=a*n/m+c/m. For all n >= N on a contracting branch, T(n)<n.
    thresholds=[]
    for r,a in enumerate(z["a"]):
        if a<m:
            c=m*z["b"][r]-a*r
            N=max(1,c//(m-a)+1)
            n=r+ceildiv(N-r,m)*m
            assert step(z,n)<n
            thresholds.append(N)
    return {"contracting_branches":len(thresholds),"expanding_branches":sum(a>m for a in z["a"]),
            "neutral_branches":sum(a==m for a in z["a"]),"max_strict_descent_threshold":max(thresholds,default=None)}

def coupling(z,w):
    # A block is ordered T_w(T_z(n)); detect a repeated state, not convergence to designated cycles.
    results=Counter(); cycles=set(); witnesses=[]
    for n in range(1,21):
        seen={}; history=[]; x=n
        for k in range(101):
            if x in seen:
                cyc=history[seen[x]:]; cyc=tuple(cyc[cyc.index(min(cyc)):]+cyc[:cyc.index(min(cyc))]);cycles.add(cyc)
                results["cycle"]+=1; break
            if x<=0 or x.bit_length()>4096:
                results["out_of_domain_or_size"]+=1; break
            if k==100:
                results["budget"]+=1; break
            seen[x]=k; history.append(x); x=step(w,step(z,x))
        if step(w,step(z,n))!=step(z,step(w,n)) and not witnesses:
            witnesses.append([n,step(w,step(z,n)),step(z,step(w,n))])
    return {"counts":dict(results),"cycle_lengths":sorted(set(map(len,cycles))),"cycles":[list(c) for c in sorted(cycles)],"order_witness":witnesses}

def direct_basin(z,bound,limit):
    count=0; longest=0; cycle=set(z["c"])
    for n in range(1,bound+1):
        x=n
        for k in range(limit+1):
            if x in cycle:
                count+=1;longest=max(longest,k);break
            if k<limit: x=step(z,x)
    return count,longest

def main():
    rules=list(map(materialize,CATALOGUE))
    shortcut={"id":"0-shortcut","name":"Classical Collatz (shortcut)","m":2,"a":[1,3],"b":[0,2],"c":[1,2]}
    rules.append(shortcut)
    rows=[]
    for z in rules:
        assert all(step(z,n)==z["c"][(i+1)%len(z["c"])] for i,n in enumerate(z["c"]))
        b=basin(z,100,10); direct=direct_basin(z,100,10)
        assert (b["successes"],b["max_entry_time"])==direct,(z["id"],b,direct)
        rows.append({"id":z["id"],"name":z["name"],"modulus":z["m"],"period":len(z["c"]),
                      "survivor":enumerate_survivors(z),"entropy":entropy(z),"contraction":contraction(z),
                      "bounded_entry_100_10":b["successes"]})
    assert rows[0]["bounded_entry_100_10"]==27
    pairs=[{"id":z["id"],"forward":coupling(shortcut,z),"reverse":coupling(z,shortcut)} for z in rules[:-1]]
    assert all(sum(p[d]["counts"].values())==20 for p in pairs for d in ("forward","reverse"))
    result={"method":"exact finite classes and integer certificates; no universal proof",
            "limits":{"candidate_lifts_per_level":MAX_LIFTS,"depth":MAX_DEPTH,"brute_seed_bound":BRUTE_BOUND,
                      "pair_seeds":20,"pair_blocks":100},"rows":rows,"couplings":pairs,
            "summary":{"maps":len(rows),"minimum_depth":min(r["survivor"][-1]["depth"] for r in rows),
                       "maximum_depth":max(r["survivor"][-1]["depth"] for r in rows),
                       "cross_checked_seed_depth_pairs":BRUTE_BOUND*sum(len(r["survivor"]) for r in rows),
                       "entropy_certificates":sum(r["entropy"] is not None for r in rows),
                       "maps_with_expanding_branches":sum(r["contraction"]["expanding_branches"]>0 for r in rows),
                       "coupling_trials":len(pairs)*40,
                       "coupling_cycles_detected":sum(p[d]["counts"].get("cycle",0) for p in pairs for d in ("forward","reverse")),
                       "noncommuting_pairs_witnessed":sum(bool(p["forward"]["order_witness"]) for p in pairs)}}
    print(json.dumps(result,indent=2))
if __name__=="__main__": main()
