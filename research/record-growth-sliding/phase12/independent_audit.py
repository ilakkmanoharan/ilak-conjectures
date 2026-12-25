"""Independent small-horizon exhaustive check of the weight sieve and low-word block arithmetic."""
import json,random,tempfile
from pathlib import Path
from lift_weight_sieve import run

def direct(n,t,strict=True):
    x=n;a=0;code=0
    for j in range(1,t+1):
        b=x%2; a+=b;code|=b<<(j-1)
        if strict and 3**a<=2**j:return None
        x=(3*x+1)//2 if b else x//2
    return a,x,code

def brute(H,K):
    levels=[]
    for t in range(H+1):
        ws=[]
        for r in range(1,2**t+1):
            z=direct(r,t)
            if z is not None:
                a,x,_=z
                assert 1<=x<=3**a
                ws.append((t,r,a,x))
        levels.append(ws)
    for t in range(11):
        for r in range(1,2**t+1):
            a,x,_=direct(r,t,strict=False);assert 1<=x<=3**a
    all_w=[w for level in levels for w in level]
    can={}
    for t in range(1,H+1):
        for _,r,a,x in levels[t]:
            p=(r-1).bit_count()
            if p>K:continue
            av=3**a
            for s,u,b,y in all_w:
                if b>a:continue
                aw=3**b
                if aw*2**t<av*2**s or (x-y)%aw:continue
                d=(x-y)//aw
                assert d>=0
                bound=(u-1).bit_count()+d.bit_count()+(av//aw).bit_count()*(K-p)
                if bound<K:
                    can[t,r]=True;break
    with tempfile.TemporaryDirectory() as temp:
        p=Path(temp);run(H,K,p)
        tab=(p/'weight-table.bin').read_bytes()
        for n in range(1,2**H+1):
            z=direct(n,H)
            if z is None:assert tab[n-1]==1;continue
            if (n-1).bit_count()>K:assert tab[n-1]==4;continue
            yes=any(can.get((t,(n-1)%2**t+1),False) for t in range(1,H+1))
            assert (tab[n-1] in (2,3))==yes
    return len(can)

def blocks():
    rng=random.Random(12012);checks=0
    th=[0];a=0
    for j in range(1,920):
        while 3**a<=2**j:a+=1
        th.append(a)
    for B in (10,12):
        mask=(1<<B)-1
        for r in range(1<<B):
            # Direct iterate the low residue; independently calculate affine offset.
            a,x,bits=direct(r,B,strict=False)
            A=3**a;C=(x<<B)-A*r
            assert C>=0
            # Use a big integer plus a residue, with deterministic random high bits.
            n=(rng.getrandbits(800)<<B)+r
            b,y,code=direct(n,B,strict=False)
            assert (a,bits)==(b,code) and (A*n+C)>>B==y
            j=rng.randrange(1,900)
            o=th[j]
            for slack in (0,1,3,7):
                v=o+slack;oo=v;xx=n;got=0;expected=0
                for i in range(1,B+1):
                    odd=xx&1;oo+=odd
                    if not expected and 3**oo<2**(j+i):expected=i
                    xx=(3*xx+1)//2 if odd else xx//2
                    if not got and 3**(v+(bits&((1<<i)-1)).bit_count())<2**(j+i):got=i
                assert got==expected
                checks+=1
    return checks

if __name__=='__main__':
    data={'brute_horizon':14,'K10_prefix_certificates':brute(14,10),'K11_prefix_certificates':brute(14,11),'direct_big_integer_block_checks':blocks()}
    Path('independent-audit.json').write_text(json.dumps(data,indent=2)+'\n')
    print(data)
