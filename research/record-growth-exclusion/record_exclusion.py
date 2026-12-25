#!/usr/bin/env python3
"""Exact finite checks for dyadic orbit compression, symbolic profile lifts,
and the 47 Phase II unit-map orbit-sparsity consequences. No universal claim."""
import argparse, json, math
from pathlib import Path
from fractions import Fraction
from collections import Counter
from audit import CATALOGUE, materialize, step
from phase2 import root_upper

SHORTCUT=dict(id='0-shortcut',name='Classical Collatz (shortcut)',m=2,a=[1,3],b=[0,2],c=[1,2])

def shortcut(n): return n//2 if n%2==0 else (3*n+1)//2

def parity_image(n,k):
    x=n; o=0; word=0
    for j in range(k):
        e=x&1; word|=e<<j; o+=e; x=shortcut(x)
    return word,o,x

def dyadic_checks(cap):
    rows=[]; prev=1
    for k in range(1,cap+1):
        D=1<<k; powers=[3**j for j in range(k+1)]
        H=sum(math.comb(k,j) for j in range(k+1) if 4*powers[j]>D)
        words=set(); imgs=set(); hiimgs=set(); high=0; q=0
        for n in range(1,D+1):
            w,o,x=parity_image(n,k)
            assert w not in words;words.add(w);imgs.add(x)
            A=powers[o]
            assert D*(x+1)<=A*(n+D)
            if 4*A<=D: assert 2*x<=D
            else: high+=1
            if 2*x>D: q+=1;hiimgs.add(x)
        assert high==H and len(words)==D and q<=H
        # All bounds are universal for one nonrepeating orbit, not union of orbits.
        U=min(D,len(imgs),prev+len(hiimgs),prev+H); prev=U
        rows.append(dict(k=k,seeds=D,entropy_tail_words=H,actual_high_sources=q,
                         distinct_high_images=len(hiimgs),distinct_images=len(imgs),
                         improved_finite_orbit_count_upper=U))
    return rows

def profile(p,depth,k0=32):
    # After k0 use exact floor log_3(2^k*(k+1)^p). No floating comparisons.
    def target(k):return (1<<k)*(k+1)**p
    o=0; A=1
    while A*3<=target(k0):A*=3;o+=1
    assert o<=k0
    w=[1]*o+[0]*(k0-o)
    for k in range(k0+1,depth+1):
        z=target(k); nxt=o
        while A*3<=z:A*=3;nxt+=1
        assert nxt-o in (0,1) and A<=z<3*A
        w.append(nxt-o);o=nxt
    return w

def symbolic_profile(p,depth):
    w=profile(p,depth); A=1; r=0; D=1; y=0; o=0; checkpoints=[]; bits=0
    for k,e in enumerate(w,1):
        lift=e^(y&1);r+=lift*D;y+=lift*A;bits+=lift
        assert y%2==e
        y=shortcut(y);o+=e;A*=3**e;D*=2
        assert 0<=r<D
        if k in {32,64,128,256,512,1024,2048,4096,depth}:
            # Independent direct trajectory of canonical seed (including 0 if ever needed).
            x=r
            for b in w[:k]:
                assert (x&1)==b;x=shortcut(x)
            assert x==y
            checkpoints.append(dict(depth=k,residue_bit_length=r.bit_length(),nonzero_lift_bits=bits,
                                    prefix_odd_count=o,residue_mod_1000000007=r%1000000007))
    counts={str(L):len({bytes(w[i:i+L]) for i in range(len(w)-L+1)}) for L in [4,8,16,32,64,128,256] if L<=depth}
    return dict(profile_power=p,depth=depth,checkpoints=checkpoints,finite_distinct_factor_counts=counts)

def catalogue_consequences(evidence_path):
    prior=json.loads(Path(evidence_path).read_text());rmap={z['id']:z for z in [*map(materialize,CATALOGUE),SHORTCUT]}
    rows=[]
    for priorrow in prior['rows']:
        e=priorrow['entropy'];m=priorrow['modulus']
        z=rmap[priorrow['id']]
        unit=all(math.gcd(a,m)==1 for a in z['a'])
        if e is None: assert not unit;continue
        assert unit
        K=e['exponent_denominator']; S=10**8
        num=sum(n*root_upper(a,m,K,S) for a,n in Counter(z['a']).items())
        assert num==e['rho_upper_num'] and m*S==e['rho_upper_den'] and num<m*S
        R=Fraction(num,m*S);r=m*R;assert 1<r<m
        cmax=max(0,max(m*b-a*j for j,(a,b) in enumerate(zip(z['a'],z['b']))))
        L=Fraction(m-1+cmax,m-1);B=math.ceil(m*L)
        D=1+B*r/(r-1);harmonic=D*r/(1-r/m)
        beta=math.log(float(r),m)
        rows.append(dict(id=z['id'],name=z['name'],modulus=m,unit=True,exponent_denominator=K,rho_upper=[R.numerator,R.denominator],count_base=[r.numerator,r.denominator],affine_offset_constant=[L.numerator,L.denominator],count_prefactor=[D.numerator,D.denominator],reciprocal_sum_upper=[harmonic.numerator,harmonic.denominator],beta_approx=beta,record_log_lower_coefficient_approx=1/beta))
    assert len(rows)==47
    return rows

def main():
    p=argparse.ArgumentParser();p.add_argument('--dyadic-cap',type=int,default=18);p.add_argument('--profile-depth',type=int,default=4096);p.add_argument('--phase2-evidence',required=True);args=p.parse_args()
    rows=dyadic_checks(args.dyadic_cap)
    print(json.dumps(dict(dyadic_rows=rows,finite_seed_length_checks=sum(r['seeds'] for r in rows),profiles=[symbolic_profile(p,args.profile_depth) for p in (2,3,4)],unit_catalogue_consequences=catalogue_consequences(args.phase2_evidence),scope='finite checks and exact rational transfer of prior moment certificates; no conjecture-completion claim'),indent=2,sort_keys=True))
if __name__=='__main__':main()
