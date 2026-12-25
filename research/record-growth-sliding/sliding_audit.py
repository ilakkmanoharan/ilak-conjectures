"""Exact sliding-window count certificates and arithmetic replay (not a Collatz proof)."""
from collections import Counter
from fractions import Fraction
from math import log, log2
import json

P, Q = 630929, 1000000

def allowed(length, count, width):
    # width = 2B, integral in the certified cases.
    # alpha*length-width <= count <= alpha*length+width.
    return 3**(count+width) >= 2**length and (count < width or 3**(count-width) <= 2**length)

def build_graph(width, W):
    ok = [{j for j in range(k+1) if allowed(k,j,width)} for k in range(W+1)]
    states=[0]
    for k in range(1,W):
        states=[(s<<1)|b for s in states for b in (0,1)
                if all((((s<<1)|b)&((1<<ell)-1)).bit_count() in ok[ell]
                       for ell in range(1,k+1))]
    loc={v:i for i,v in enumerate(states)}
    mask=(1<<(W-1))-1
    nexts=[]
    for s in states:
        row=[]
        for b in (0,1):
            v=(s<<1)|b
            row.append(loc[v&mask] if all((v&((1<<ell)-1)).bit_count() in ok[ell]
                        for ell in range(1,W+1)) else -1)
        nexts.append(tuple(row))
    return states,nexts,ok

def valid_brute(v,k,W,width):
    return all(allowed(ell,((v>>i)&((1<<ell)-1)).bit_count(),width)
               for ell in range(1,min(W,k)+1) for i in range(k-ell+1))

def small_check():
    cases=words=0
    for width in range(1,5):
        for W in range(2,8):
            states,nexts,ok=build_graph(width,W)
            for k in range(W-1, min(W+4,11)):
                direct=Counter(v.bit_count() for v in range(1<<k)
                               if valid_brute(v,k,W,width))
                words+=1<<k
                dp=Counter((i,s.bit_count()) for i,s in enumerate(states))
                for _ in range(k-W+1):
                    nd=Counter()
                    for (i,j),value in dp.items():
                        for bit,nxt in enumerate(nexts[i]):
                            if nxt>=0: nd[nxt,j+bit]+=value
                    dp=nd
                got=Counter()
                for (_,j),value in dp.items(): got[j]+=value
                assert got==direct
                cases+=1
    return dict(parameter_cases=cases,enumerated_words=words)

def max_weighted_certificate(width,W,m):
    states,nexts,_=build_graph(width,W)
    assert states
    score=[1]*len(states)
    # exact count of weighted m-step paths from each legal suffix
    for _ in range(m):
        score=[
            ((Q-P)*score[a] if a>=0 else 0) + (P*score[b] if b>=0 else 0)
            for a,b in nexts]
    maxscore=max(score)
    den=Q**m
    assert 0<maxscore<den
    alpha=log(2)/log(3)
    p=P/Q
    cross=-alpha*log2(p)-(1-alpha)*log2(1-p)
    h=cross+(log2(maxscore)-log2(den))/m
    return dict(B=width/2,width=width,W=W,m=m,state_count=len(states),
                transitions=sum(a>=0 for row in nexts for a in row),
                p_num=P,p_den=Q,max_weighted_path_numerator=str(maxscore),
                denominator=str(den),strict_contraction=True,
                entropy_upper_illustrative=h,
                odd_log_coefficient_lower_illustrative=1/(h*log(3)) if h>0 else None)

def shortcut(x): return x//2 if x%2==0 else (3*x+1)//2

def affine_word(bits):
    a,b,D=1,0,1
    for bit in bits:
        a,b,D=(3*a,3*b+D,2*D) if bit else (a,b,2*D)
    return a,b,D

def arithmetic_check():
    checked=0
    for n in range(1,2049):
        x=n
        bits=[]
        xs=[x]
        for _ in range(48):
            bits.append(x%2);x=shortcut(x);xs.append(x)
        for m in range(1,9):
            for t in range(0,24,m):
                w=bits[t:t+m]
                a,b,D=affine_word(w)
                z=(a-D)*xs[t]+b
                for k in range(1,1+(48-t)//m):
                    if bits[t+(k-1)*m:t+k*m]!=w: break
                    assert D**k*((a-D)*xs[t+k*m]+b)==a**k*z
                    assert z%(D**k)==0
                    if z==0: assert xs[t+m]==xs[t]
                    checked+=1
        # all initial odd runs, including prefix truncated at end
        for t in range(48):
            if bits[t]==0: continue
            r=0
            while t+r<48 and bits[t+r]:
                r+=1
                assert (xs[t]+1)%(2**r)==0
                assert 2**r*(xs[t+r]+1)==3**r*(xs[t]+1)
                checked+=1
    return dict(exact_affine_and_odd_step_checks=checked,seeds=2048,steps_per_seed=48)

def mismatch_check():
    # Mechanical word with intercept 0; exact critical slope floors via powers.
    counts=[0]
    for k in range(1,65):
        j=counts[-1]
        if 3**(j+1)<=2**k: j+=1
        assert 3**j<=2**k<3**(j+1)
        counts.append(j)
    ref=[counts[i+1]-counts[i] for i in range(64)]
    cases=windows=0
    for n in range(1,4097):
        xs=[n];bits=[]
        for _ in range(64):
            bits.append(xs[-1]%2);xs.append(shortcut(xs[-1]))
        for N in (8,16,32,64):
            if len(set(xs[:N+1]))<N+1: continue
            L=max(xs[:N+1]).bit_length()
            if L>N: continue
            err=sum(x!=y for x,y in zip(bits[:N],ref[:N]))
            actual=[tuple(bits[t:t+L]) for t in range(N-L+1)]
            clean=[tuple(bits[t:t+L]) for t in range(N-L+1)
                   if bits[t:t+L]==ref[t:t+L]]
            assert len(set(actual))==len(actual)
            assert len(clean)<=L+1
            assert len(actual)-len(clean)<=err*L
            assert N<=(err+2)*L
            cases+=1;windows+=len(actual)
    return dict(nonrepeating_prefix_cases=cases,distinct_window_checks=windows)


def strip_examples():
    import math
    out=[]
    for B in [0.5,0.51,0.55,0.6,0.625,0.75,0.9,0.95,1.,1.5]:
        width=2*B;m=int(width);r=width-m
        h=(1-r)*log2(m)+r*log2(m+1)
        out.append(dict(B=B,entropy_upper_illustrative=h,
                        odd_log_coefficient_lower_illustrative=(1/(h*log(3)) if h>0 else None),
                        all_finite_c_excluded=h==0))
    return out
if __name__=="__main__":
    cases=[(1,12,64),(2,14,64),(3,14,64),(4,16,64),(6,16,96),(8,16,96)]
    print(json.dumps(dict(scope="exact finite tests and certificates; numerical logarithms illustrative",
                          exact_sliding_check=small_check(),arithmetic_check=arithmetic_check(),
                          certificates=[max_weighted_certificate(*c) for c in cases],mismatch_check=mismatch_check(),
                          strip_examples=strip_examples()),indent=2,sort_keys=True))
