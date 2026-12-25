"""Independent direct parity enumeration for small H and actual sparse-tail audits."""
from pathlib import Path
import json
from word_core import exact_word, failure, enumerate_levels
from rank_menu import winner,build

def direct_word(n,t):
    x=n;a=0
    for i in range(1,t+1):
        b=x&1;a+=b
        if 3**a<=2**i:return None
        x=(3*x+1)//2 if b else x//2
    return a,x

def small(H,K):
    levels,_,opts=build(H)
    brute=[]
    for t in range(H+1):
        for u in range(1,2**t+1):
            z=direct_word(u,t)
            if z is not None:
                a,x=z;brute.append((t,u,a,x))
    checked=0;good=0;bad=0
    for v in levels[H]:
        d=K-v.weight
        if d<=0:continue
        win=False
        for t in range(1,H+1):
            a,x=direct_word(v.r,t)
            for s,u,b,y in brute:
                if b>a or 3**b*2**t<3**a*2**s or (x-y)%3**b:continue
                c=3**(a-b);m0=u+2**s*((x-y)//3**b)
                assert m0>0
                E=2**(s+H-t)*c
                w=(m0-1).bit_count()+c.bit_count()*d
                if w<K or w==K and (E<2**H or E==2**H and m0<v.r):
                    win=True;break
            if win:break
        calc=winner(v,H,K,opts) is not None
        assert win==calc,(H,K,v,win,calc)
        checked+=1;good+=win;bad+=not win
    return dict(H=H,K=K,checked=checked,certified=good,obstructed=bad)

def sparse_examples(H,S,K,keys):
    data=json.load(open(f'h{H}/rank-menu-K{K}.json'))
    levels,powers=enumerate_levels(S)
    index={}
    for ws in levels:
        for w in ws:index.setdefault((w.a,w.x),[]).append(w)
    g=(K+1)*(3**S).bit_length()
    L=2*g+H+(3**S+2**H).bit_length()+5
    results=[]
    for key in keys:
        row=data['examples'][key];r=row['r'];d=row['d']
        Q=sum(1<<(L*i) for i in range(1,d+1));n=r+2**H*Q
        assert (n-1).bit_count()==K
        integer_candidates=division_candidates=0
        min_div=None;min_integer=None;ties=0
        for t in range(H+1):
            x,a,_=exact_word(n,t)
            for b in range(S+1):
                B=3**b;y=(x-1)%B+1
                for w in index.get((b,y),()):
                    if B*2**t < 3**a*2**w.t:continue
                    z=(x-y)//B
                    assert z>=0
                    m=w.r+2**w.t*z
                    assert exact_word(m,w.t)[0]==x
                    rank=((m-1).bit_count(),m)
                    assert rank>=(K,n), (n,t,w,m)
                    if rank==(K,n):ties+=1
                    if b>a:
                        division_candidates+=1
                        min_div=rank[0] if min_div is None else min(min_div,rank[0])
                        assert rank[0]>K
                    else:
                        integer_candidates+=1
                        min_integer=rank[0] if min_integer is None else min(min_integer,rank[0])
        h=failure(n)
        assert h==failure(r)<H+L
        results.append(dict(r=r,H=H,S=S,K=K,tail_weight=d,gap=L,seed_bits=n.bit_length(),actual_coeff_failure=h,integer_candidates=integer_candidates,division_candidates=division_candidates,minimum_division_weight=min_div,minimum_integer_weight=min_integer,identical_rank_candidates=ties))
    return results

if __name__=='__main__':
    data=dict(brute=[small(14,K) for K in (10,11,12)],sparse=sparse_examples(22,24,11,['obstructed:1','obstructed:2','obstructed:8']))
    for L in range(64):
        n=56731+2**(22+L);m=31911+9*2**(18+L)
        x,a,_=exact_word(n,9);y,b,_=exact_word(m,5)
        assert (x,a,b)==(y,6,4)
        assert 3**b*2**9>=3**a*2**5 and (n-1).bit_count()==(m-1).bit_count()==11 and m<n
    data['same_weight_family_checks']=64
    Path('rank-audit.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))
