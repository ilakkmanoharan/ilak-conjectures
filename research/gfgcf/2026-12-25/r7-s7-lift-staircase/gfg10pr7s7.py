#!/usr/bin/env python3
"""Exact CRT lift staircase and finite certificates for GFG-10P-R7-S7.
No stochastic sampling is presented as a proof of an integer orbit.
"""
from fractions import Fraction
from itertools import product
from math import gcd, prod
from audit import CATALOGUE, materialize, step
from gfgcf import itinerary_class
from gfg10pr7s import SHORTCUT

def unit_map(z):
    return all(gcd(a,z['m'])==1 for a in z['a'])

def lift_staircase(z, word):
    """Canonical least nonnegative representatives, incl. empty word.
    r_{j+1}=r_j+d_j*m**j, with d_j in [0,m). Track exact endpoint.
    """
    if not unit_map(z): raise ValueError("requires all branch numerators units modulo m")
    m=z['m'];r=0;M=1;y=0;A=1
    yield r,M
    for s in word:
        if not 0<=s<m: raise ValueError("bad symbol")
        d=(s-y)*pow(A,-1,m)%m
        r+=d*M; M*=m; y+=A*d
        assert y%m==s
        y=z['a'][s]*(y//m)+z['b'][s]
        A*=z['a'][s]
        assert 0<=r<M
        yield r,M

def least_positive(r,M):
    return r if r else M

def drift_floor(m):
    eps=Fraction(1,2*m*m)
    return (1-eps)/ (m+1)-eps*(m-1)

def row(z):
    m=z['m'];u=unit_map(z);a=max(z['a'])
    result={"id":z['id'],"name":z['name'],"modulus":m,"all_unit":u,"max_numerator":a}
    if u:
        assert a>=m+1
        eps=Fraction(1,2*m*m);lo=drift_floor(m)
        assert lo==Fraction(1,2*(m+1))>0
        result.update({"expanding_symbol":z['a'].index(a),"eps":str(eps),"certified_drift_lower":str(lo)})
        checks=0
        for n in (1,2,7,27,97,1000001):
            x=n;w=[]
            for _ in range(12):
                w.append(x%m);x=step(z,x)
            for k,(r,M) in enumerate(lift_staircase(z,w)):
                assert M==m**k and r==n%M
                assert itinerary_class(z,w[:k])==(r,M)
                checks+=1
        result["lift_checks"]=checks
    return result

def explicit_rich_prefix(stages):
    """A computable shortcut itinerary: append every binary k-word,
    each preceded by enough odd steps to buffer its worst possible loss.
    A dominating odd run at each stage forces the seed lower bound to diverge.
    """
    w=[]
    for k in range(1,stages+1):
        # 2**ell*(2/3)**s increases without bound when ell >= 2*s+k.
        w.extend([1]*(2*len(w)+k+3))
        for block in product((0,1), repeat=k):
            # (3/2)**(3*k) >= 2**k: buffer even all-zero block.
            w.extend([1]*(3*k))
            w.extend(block)
    return w

def rich_prefix_certificate(stages):
    w=explicit_rich_prefix(stages);r,M=list(lift_staircase(SHORTCUT,w))[-1]
    n=least_positive(r,M)
    if n<=2:n+=M
    A=D=1;x=n
    for s in w:
        assert x%2==s
        A*=SHORTCUT['a'][s];D*=2
        x=step(SHORTCUT,x)
        assert A>=D and x>=n
    # The global odd fraction is at least 3/4: blocks of 3k ones then k arbitrary.
    assert 4*sum(w)>=3*len(w)
    words={tuple(w[i:i+stages]) for i in range(len(w)-stages+1)}
    assert len(words)==2**stages
    return {"stages":stages,"length":len(w),"factors_of_stage_length":len(words),
            "odd_count":sum(w),"canonical_bit_length":r.bit_length(),
            "positive_witness_bit_length":n.bit_length()}

def report():
    rows=[row(materialize(z)) for z in [*CATALOGUE,SHORTCUT]]
    return {"scope":"60 reconstructed catalogue maps plus classical shortcut",
            "unit_catalogue_count":sum(z['all_unit'] for z in rows[:-1]),
            "unit_shortcut":rows[-1]['all_unit'],
            "checks":sum(z.get('lift_checks',0) for z in rows),
            "rows":rows,"rich_prefixes":[rich_prefix_certificate(k) for k in range(1,5)]}
if __name__=='__main__':
    import json
    print(json.dumps(report(),indent=2))
