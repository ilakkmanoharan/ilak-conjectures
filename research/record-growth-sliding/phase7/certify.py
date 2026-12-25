"""Phase VII: deterministic integer certificates. No full Collatz proof."""
import sys, json, hashlib, gzip, base64
from fractions import Fraction
from math import log, log2
from pathlib import Path
from collections import deque
# Standalone copy of graph construction, independent of Phase VI files.
def allowed(k,j,S):
    return 3**(j+S)>=2**k and (j<S or 3**(j-S)<=2**k)
def graph(S,R):
    ok=[{j for j in range(k+1) if allowed(k,j,S)} for k in range(R+1)]
    states=[0]
    for k in range(1,R):
        states=[(s<<1)|b for s in states for b in (0,1)
                if all((((s<<1)|b)&((1<<u)-1)).bit_count() in ok[u] for u in range(1,k+1))]
    loc={s:i for i,s in enumerate(states)}; mask=(1<<(R-1))-1
    rows=[]
    for s in states:
        v0=s<<1
        rows.append(tuple(loc[v&mask] if all((v&((1<<u)-1)).bit_count() in ok[u] for u in range(1,R+1)) else -1 for v in (v0,v0|1)))
    return states,rows
def operator(rows,v,P,Q):
    return [(Q-P)*(v[a] if a>=0 else 0)+P*(v[b] if b>=0 else 0) for a,b in rows]
def certificate(S,R,P,Q=1000000):
    states,rows=graph(S,R)
    # Exact integer shifted power iteration; shift by Q to damp periodicity.
    # Rounding is for vector search only, not for correctness.
    scale=10**12
    v=[scale]*len(rows)
    for _ in range(240):
        z=[a+Q*b for a,b in zip(operator(rows,v,P,Q),v)]
        top=max(z); v=[max(1,a*scale//top) for a in z]
    av=operator(rows,v,P,Q)
    # Lower spectral witness: zero coordinates are permitted. Discard tiny
    # coordinates, iteratively prune rows violating the trial lower bound.
    guess=max(Fraction(a,b) for a,b in zip(av,v) if b>=scale//1000)
    r0=int(guess)-2000
    w=[a if a>=scale//100000 else 0 for a in v]
    while True:
        aw=operator(rows,w,P,Q)
        bad=[i for i in range(len(w)) if w[i] and aw[i]<r0*w[i]]
        if not bad: break
        for i in bad:w[i]=0
    # A positive super-eigenvector by monotone integer iteration.
    # Search r above the estimate. The final check uses no approximation.
    for delta in [100,500,1000,2000,5000,10000,20000]:
        r=int(guess)+delta
        if r>=Q: continue
        u=[1]*len(rows)
        for it in range(1500):
            au=operator(rows,u,P,Q)
            if all(a<=r*b for a,b in zip(au,u)): break
            u=[max(b,1+(a+r-1)//r) for a,b in zip(au,u)]
        else:continue
        if all(a<=r*b for a,b in zip(operator(rows,u,P,Q),u)):break
    else: raise RuntimeError(('no upper certificate',S,R,P))
    au=operator(rows,u,P,Q);assert all(0<b and a<=r*b for a,b in zip(au,u))
    lower=None
    if any(w):
        aw=operator(rows,w,P,Q); lr=min(a//b for a,b in zip(aw,w) if b)
        assert all(a>=lr*b for a,b in zip(aw,w))
        lower=lr
    alpha=log(2)/log(3);p=P/Q
    h=-alpha*log2(p)-(1-alpha)*log2(1-p)+log2(r/Q)
    return dict(width=S,R=R,states=len(rows),P=P,Q=Q,upper_r=r,lower_r=lower,
        upper_vector=u,lower_vector=w if lower is not None else [],iterations=it+1,
        entropy_upper_illustrative=h,slope_lower_illustrative=(1/(h*log(3)) if h>0 else None))
def check_cert(d):
    _,rows=graph(d['width'],d['R']);P,Q=d['P'],d['Q']
    u=d['upper_vector']; assert len(u)==len(rows) and min(u)>0
    assert all(a<=d['upper_r']*b for a,b in zip(operator(rows,u,P,Q),u))
    w=d['lower_vector']; l=d['lower_r']
    if l is not None:
        assert len(w)==len(rows) and max(w)>0 and min(w)>=0
        assert all(a>=l*b for a,b in zip(operator(rows,w,P,Q),w))
    return len(rows)
def log_interval(n,K=64):
    t=Fraction(n-1,n+1)
    lower=2*sum((t**(2*j+1)/ (2*j+1) for j in range(K)),Fraction(0))
    upper=lower+2*t**(2*K+1)/((2*K+1)*(1-t*t))
    return lower,upper
def cycle_screen(cap=1000000,B=4000000):
    # Exact directed logarithm intervals, integer scaled outward.
    D=10**24
    def scaled(n):
        l,u=log_interval(n)
        return l.numerator*D//l.denominator, -(-u.numerator*D//u.denominator)
    l2,u2=scaled(2);l3,u3=scaled(3)
    assert l3>D and u2<l3
    caps=[1,10,100,1000]
    unresolved={str(c):0 for c in caps}; examples={str(c):[] for c in caps}
    general=0; first_general=None; single_run_exact=0; largest_single_run_candidate=0
    for k in range(1,cap+1):
        o=k*u2//l3
        if not o or o>=k:continue
        # All lower odd counts have delta >= log(3)-tiny error, so
        # required m > cap/2 (verify exact inequality before using).
        assert B*(k*l2-(o-1)*u3)>D*(cap//2)
        num=B*(k*l2-o*u3)
        req=max(1,num//D+1)
        if req<=min(o,k-o):
            general+=1
            if first_general is None:first_general=dict(period=k,odd_upper=o,min_odd_runs=req)
        for c in caps:
            if req<=min(c,o,k-o):
                if c==1:
                    largest_single_run_candidate=k
                    # For one odd run followed by one even run, existence
                    # requires (2^k-3^o) z = 2^(k-o)-1 with integer z>=1.
                    gap=(1<<k)-3**o
                    if gap<=0 or gap>(1<<(k-o))-1 or ((1<<(k-o))-1)%gap:
                        single_run_exact+=1
                        continue
                unresolved[str(c)]+=1
                if len(examples[str(c)])<12:examples[str(c)].append(dict(period=k,odd_upper=o,min_odd_runs=req))
    return dict(scope='necessary-condition screen for nontrivial cycles with minimum above verified seed prefix; unresolved periods are not cycles',
        period_cap=cap,verified_seed_prefix=B,log_scale=D,ln2_interval=[l2,u2],ln3_interval=[l3,u3],
        odd_run_caps=caps,unresolved_by_cap=unresolved,first_unresolved_by_cap=examples,
        unrestricted_run_count_unresolved=general,first_unrestricted_run_count=first_general,
        single_run_exact_additional_exclusions=single_run_exact,largest_single_run_candidate=largest_single_run_candidate)
def shortcut(x):return (3*x+1)//2 if x%2 else x//2
def orbit_check():
    run_checks=0; window_checks=0; product_checks=0
    for n in range(1,4097):
        xs=[n];w=[]
        for _ in range(96):w.append(xs[-1]%2);xs.append(shortcut(xs[-1]))
        for i in range(96):
            if not w[i]:continue
            j=i
            while j<96 and w[j]:j+=1
            r=j-i
            # 2^r*(x_r+1)=3^r*(x+1), run correction <=1+1/x
            assert 2**r*(xs[j]+1)==3**r*(xs[i]+1)
            assert 2**r*xs[j] <= 3**r*(xs[i]+1)
            run_checks+=1
        # signed excess counts and exact span-based residue injection
        for N in (16,32,64,96):
            if len(set(xs[:N+1]))!=N+1: continue
            span=max(xs[:N+1])-min(xs[:N+1]);L=span.bit_length()
            if not L or L>N:continue
            fs=[tuple(w[t:t+L]) for t in range(N-L+1)]
            assert len(fs)==len(set(fs));window_checks+=len(fs)
            # ref=floor(alpha*i), exact via powers
            o=[0]
            for i in range(1,N+1):o.append(o[-1]+(3**(o[-1]+1)<=2**i))
            ref=[o[i+1]-o[i] for i in range(N)]
            d=0;mx=0;m=0
            for a,b in zip(w[:N],ref):
                d+=a-b;mx=max(mx,d);m+=a!=b
            assert N<=(m+2)*L
            product_checks+=1
    return dict(seeds=4096,steps=96,odd_run_identities=run_checks,distinct_factors=window_checks,mismatch_product_checks=product_checks)
def main():
    if len(sys.argv)>1 and sys.argv[1]=='verify':
        raw=Path(sys.argv[2]).read_text()
        d=json.loads(gzip.decompress(base64.b64decode(raw)) if sys.argv[2].endswith('.b64') else raw)
        print('verified rows',sum(check_cert(x) for x in d['certificates']))
        assert d['cycle_screen']==cycle_screen()
        assert d['orbit_checks']==orbit_check()
        return
    cases=[(1,12,630929),(2,14,630929),(2,14,600000),(2,14,660000),(4,14,630929)]
    cs=[]
    for c in cases:
        d=certificate(*c);check_cert(d);cs.append(d)
        print(c,d['upper_r'],d['lower_r'],d['entropy_upper_illustrative'],file=sys.stderr,flush=True)
    print(json.dumps(dict(scope='exact finite vector inequality and arithmetic checks; entropy decimals illustrative',certificates=cs,cycle_screen=cycle_screen(),orbit_checks=orbit_check()),sort_keys=True,separators=(',',':')))
if __name__=='__main__':main()
