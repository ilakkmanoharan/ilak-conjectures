"""Exact finite tests and a constructive NON-integer coefficient-survivor family.
The infinite random-flag argument is in paper.md, not a simulation claim.
"""
import hashlib, json, re, sys
from pathlib import Path
B=16
INIT=64
HORIZON=16384

def alpha_floor(n):
    # No floating point: floor(n log_3 2)
    lo,hi=0,n+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if 3**mid<=2**n:lo=mid
        else:hi=mid
    assert 3**lo<=2**n<3**(lo+1)
    return lo

def icbrt(n):
    lo,hi=0,n+1
    while hi-lo>1:
        m=(lo+hi)//2
        if m**3<=n:lo=m
        else:hi=m
    return lo

def target(n):return INIT+alpha_floor(n)-alpha_floor(INIT)+icbrt(n)-icbrt(INIT)

def code(q,flag):
    assert 10<=q<=12 and flag in (0,1)
    w=[1]*B;w[0]=w[1]=0;w[3]=flag
    z=B-q-2-(1-flag)
    for k in [5,7,9,11,13][:z]:w[k]=0
    assert sum(w)==q and w[2]==w[-1]==1
    assert [j for j in range(B-1) if w[j:j+2]==[0,0]]==[0]
    return w

# state (length, positive representative, endpoint, 3^odd-count, affine numerator)
def append(s,w):
    L,r,y,A,C=s;D=1<<L
    lift=(y&1)!=w
    if lift:r+=D;y+=A
    assert y%2==w
    if w:y=(3*y+1)//2;A*=3;C=3*C+D
    else:y//=2
    return (L+1,r,y,A,C),int(lift)

def extend(s,word):
    states=[];lifts=[]
    for b in word:
        s,l=append(s,b);states.append(s);lifts.append(l)
    return s,states,lifts

def replay(r,N,bits):
    x=r
    for i in range(N):
        assert x%2==bits[i]
        x=(3*x+1)//2 if x&1 else x//2
    return x

def coeff_survival(n):
    p2=p3=1;j=0;x=n
    while j<512:
        if x&1:p3*=3;x=(3*x+1)//2
        else:x//=2
        p2*=2;j+=1
        if p3<p2:return j-1
    return 512

def verify_scan(path):
    d=json.loads(path.read_text())
    h=re.search(r'\{([\d,]+)\}',Path(__file__).with_name('thresholds.hpp').read_text())
    a=list(map(int,h.group(1).split(',')));assert len(a)==513 and a[0]==0
    for j,q in enumerate(a[1:],1):
        assert 3**(q-1)<2**j<3**q
    last=0;seed=0
    for rec in d['survival_records']:
        assert rec['first_horizon']==last+1
        assert rec['least_seed']>seed
        assert coeff_survival(rec['least_seed'])==rec['last_horizon']
        last=rec['last_horizon'];seed=rec['least_seed']
    assert last==d['maximum_survival_horizon'] and d['unresolved_at_cap']==0
    return dict(exact_thresholds_checked=512,record_witnesses_replayed=len(d['survival_records']))

def distinct(bits,N,L):
    # Exact packed integer factor values at starts 0..N; no hashing.
    if N+L>len(bits):return False
    mask=(1<<L)-1;v=0
    for b in bits[:L]:v=(v<<1)|b
    seen={v}
    for j in range(1,N+1):
        v=((v<<1)|bits[j+L-1])&mask
        if v in seen:return False
        seen.add(v)
    return True

def audit():
    s=(0,1,1,1,0);bits=[];jump_count=0;last_jump=-1;max_lift_gap=0
    checks=[];block_checks=0;forced_blocks=0;max_error=0;odd=0
    samples={64,128,256,512,1024,2048,4096,8192,16384}
    count_alpha=0;count3=1
    def inspect(word,states,lifts):
        nonlocal jump_count,last_jump,max_lift_gap,odd,max_error,count_alpha,count3
        for bit,state,l in zip(word,states,lifts):
            N,r,y,A,C=state;bits.append(bit);odd+=bit;D=1<<N
            assert 1<=r<=D and A>=D
            while count3*3<D:count3*=3;count_alpha+=1
            assert count3<D<count3*3
            if N>=INIT:max_error=max(max_error,abs(odd-(count_alpha+icbrt(N)+20)))
            if l:jump_count+=1;last_jump=N
            if N>=INIT:
                max_lift_gap=max(max_lift_gap,N-last_jump)
                if N>=80:assert r>=1<<(N-80)
            if N in samples:
                assert D*y==A*r+C
                assert (-C*pow(A,-1,D))%D==r%D
                assert replay(r,N,bits)==y
                checks.append(dict(horizon=N,odd_count=odd,representative_bit_length=r.bit_length(),
                  representative_digest=hashlib.sha256(r.to_bytes((r.bit_length()+7)//8,'big')).hexdigest(),
                  endpoint_bit_length=y.bit_length(),last_lift=last_jump))
    s,st,ls=extend(s,[1]*INIT);inspect([1]*INIT,st,ls)
    for k in range((HORIZON-INIT)//B):
        n=s[0];q=target(n+B)-target(n)
        if k%4==0:
            # At least one of two distinct legal parity extensions has a lift.
            z0=extend(s,code(q,0));z1=extend(s,code(q,1))
            assert z0[0][1]!=z1[0][1]
            flag=int(z0[0][1]==s[1]);chosen=(z0,z1)[flag]
            assert chosen[0][1]>s[1] and any(chosen[2]);forced_blocks+=1
        else:
            flag=hashlib.sha256(('FDA-P8-'+str(k)).encode()).digest()[0]&1
            chosen=extend(s,code(q,flag))
        w=code(q,flag);s,st,ls=chosen;inspect(w,st,ls)
        assert odd==target(n+B)
        block_checks+=1
    factor=[]
    for N in (128,256,512,1024,2048,4096,8192):
        lo,hi=0,min(len(bits)-N,512)
        assert distinct(bits,N,hi)
        while hi-lo>1:
            m=(lo+hi)//2
            if distinct(bits,N,m):hi=m
            else:lo=m
        assert distinct(bits,N,hi)
        assert not distinct(bits,N,hi-1)
        factor.append(dict(starts=N+1,minimum_unique_factor_length=hi))
    return dict(horizon=HORIZON,initial_ones=INIT,blocks_checked=block_checks,
      forced_lift_blocks=forced_blocks,lift_jumps=jump_count,max_gap_since_lift=max_lift_gap,
      max_integer_profile_error=max_error,prefix_residue_replays=checks,exact_factor_distinctness=factor,
      parity_word_sha256=hashlib.sha256(bytes(bits)).hexdigest(),
      note='Constructed symbolic ray, not an orbit of any fixed positive integer.')

if __name__=='__main__':
    p=Path(__file__).parent
    out=audit()
    out['coefficient_scan_checks']={x.name:verify_scan(x) for x in sorted(p.glob('coefficient-evidence*.json'))}
    print(json.dumps(out,sort_keys=True,indent=2))
