#!/usr/bin/env python3
"""Finite exact rank-exit checks and coprime-six correction certificates.
Run with PYTHONPATH pointing to the directory containing the existing audit.py.
No floating point; no inference of unbounded cycle entry.
"""
import argparse, json, hashlib
from audit import CATALOGUE, materialize, step

SHORTCUT = dict(id=60, name='Classical Collatz (shortcut)', m=2, a=[1,3], b=[0,2], c=[1,2])

def direct_exit(rule,n,cap):
    target=set(rule['c']) if not isinstance(rule['c'],set) else rule['c']
    x=n
    if x in target: return 0,x
    for k in range(1,cap+1):
        x=step(rule,x)
        if x<n or x in target: return k,x
    return None,x

def rank_scan(rule,bound,cap):
    # Ascending induction: an exit below n enters the already-certified prefix,
    # or target. No cached path length or implicit step-credit is used.
    assert rule['m'] >= 2 and min(rule['a']) > 0 and rule['b'][0] >= 0 and min(rule['b'][1:]) > 0
    rule=dict(rule,c=set(rule['c']))
    assert rule['c'] and all(x>0 and step(rule,x) in rule['c'] for x in rule['c'])
    max_steps=-1; witnesses=[]; first_failure=None; digest=hashlib.sha256()
    for n in range(1,bound+1):
        k,x=direct_exit(rule,n,cap)
        if k is None or x<=0:
            first_failure=dict(seed=n,endpoint=x); break
        digest.update(f'{n},{k},{x}\n'.encode())
        if k>max_steps: max_steps=k; witnesses=[dict(seed=n,endpoint=x)]
        elif k==max_steps: witnesses.append(dict(seed=n,endpoint=x))
    verified=bound if first_failure is None else first_failure['seed']-1
    return dict(id=rule['id'],name=rule['name'],requested_bound=bound,verified_prefix=verified,
                cap=cap,max_rank_exit=max_steps,witnesses=witnesses,first_failure=first_failure,
                transcript_sha256=digest.hexdigest())

def shortcut(n): return n//2 if n%2==0 else (3*n+1)//2

def correction_check(n,cap):
    # Process inputs until the first strict descent/target, repeat, or cutoff.
    # Restrict to starts n>=5, coprime to 6. All subsequent inputs avoid 3.
    assert n>=5 and n%6 in (1,5)
    x=n; seen=set(); o=0; count=0; strongest=0
    for k in range(1,cap+1):
        if x in seen or x<n or x in (1,2): break
        assert x%3!=0
        seen.add(x); o+=x%2; x=shortcut(x)
        q=(o+1)//2
        # Exact bound with endpoint, not just the no-descent special case.
        assert (x*(2**k))**9*(n-3) <= (n*(3**o))**9*(n+6*q-3)
        # Necessary inequality for a prefix without descent.
        if x<n and (2**k)**9*(n-3) > (3**o)**9*(n+6*q-3): strongest+=1
        count+=1
    return count,strongest

def main():
    p=argparse.ArgumentParser();p.add_argument('--collatz-bound',type=int,default=1_000_000);p.add_argument('--catalogue-bound',type=int,default=100_000);p.add_argument('--cap',type=int,default=10000);p.add_argument('--correction-bound',type=int,default=10000);args=p.parse_args()
    rows=[]
    for rule in [*map(materialize,CATALOGUE),SHORTCUT]:
        bound=args.collatz_bound if rule['id'] in (0,60) else args.catalogue_bound
        rows.append(rank_scan(rule,bound,args.cap))
    checks=triggers=seeds=0
    for n in range(5,args.correction_bound+1):
        if n%6 not in (1,5): continue
        c,t=correction_check(n,args.cap); checks+=c;triggers+=t;seeds+=1
    result=dict(rank_scan=rows,total_verified_seeds=sum(r['verified_prefix'] for r in rows),correction_seed_count=seeds,exact_correction_checks=checks,certified_negative_budget_at_exit=triggers,scope='finite per-map prefixes; no universal convergence claim')
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__': main()
