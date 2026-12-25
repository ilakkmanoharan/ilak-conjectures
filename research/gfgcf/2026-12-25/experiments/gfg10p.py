#!/usr/bin/env python3
"""Pointwise survivor exclusions: sound cycle/mixing certificates, not global convergence."""
import argparse,json

from math import gcd,prod
from fractions import Fraction
from audit import CATALOGUE,materialize,step
from gfgcf import periodic_rigidity_certificate,deficit_certificate,valuation,sccs


def bounds(z,N):
    """Scaled lower/upper bounds for T(x)/x, x>=N, grouping by a."""
    m=z["m"]; D=m*N; groups={}
    lo=[];hi=[]
    for r,(a,b) in enumerate(zip(z["a"],z["b"])):
        c=m*b-a*r
        L=a*N+min(c,0); U=a*N+max(c,0)
        assert L>0
        lo.append(L);hi.append(U)
        if a in groups:
            g=groups[a];g[0]=min(g[0],L);g[1]=max(g[1],U)
        else:groups[a]=[L,U]
    return D,lo,hi,[(a,c[0],c[1]) for a,c in sorted(groups.items())]


def mix_certificate(z,N):
    m=z["m"];a=z["a"];d,lo,hi,groups=bounds(z,N)
    cert=deficit_certificate(z,periodic_rigidity_certificate(z))
    assert cert["method"]=="acyclic-equality-graph"
    L=cert["block_length"];p=cert["prime"];e=cert["valuation"]
    assert all(r in cert["equal_residues"] for r,aa in enumerate(a) if aa==m)
    cmax=max(hi[r] for r,aa in enumerate(a) if aa<m)
    emin=min(lo[r] for r,aa in enumerate(a) if aa>m)
    noexp=max([d]+[hi[r] for r,aa in enumerate(a) if aa<=m])
    nocon=min([d]+[lo[r] for r,aa in enumerate(a) if aa>=m])
    cprod=cmax*noexp**(L-1); eprod=emin*nocon**(L-1); denom=d**L
    assert cprod<denom<eprod
    # Exclude eventually purely noncontracting aperiodic paths where
    # every cyclic SCC of the noncontracting graph is a simple cycle.
    E=[r for r,aa in enumerate(a) if aa>=m]
    unit=[r for r in E if gcd(a[r],m)==1]
    # Two unit vertices have self and cross edges, so fail immediately.
    if len(unit)>=2:
        simple=False
    elif len(E)>1000:
        simple=None
    else:
        g=[]
        for r in E:
            g.append([j for j,t in enumerate(E) if (t-z["b"][r])%gcd(a[r],m)==0])
        simple=True
        for cc in sccs(g):
            ss=set(cc)
            cyclic=len(cc)>1 or cc[0] in g[cc[0]]
            if cyclic and any(sum(v in ss for v in g[u])!=1 for u in cc):
                simple=False;break
    return {"N":N,"block_length":L,"prime":p,"valuation":e,
            "scaled_denominator":d,"no_expansion_block_upper":str(cprod),
            "no_contraction_block_lower":str(eprod),"block_denominator":str(denom),
            "noncontracting_sccs_simple":simple},groups


def one_contraction_min_length(D,Uc,Umax,cap):
    """Every cycle must have a contraction; return first length not excluded."""
    def possible(k):
        return Uc*Umax**(k-1)>=D**k
    assert Uc<D<Umax
    if cap<2:return cap+1
    l,h=1,2
    while not possible(h):
        if h==cap:return cap+1
        l,h=h,min(h*2,cap)
    while l+1<h:
        mid=(l+h)//2
        if possible(mid):h=mid
        else:l=mid
    return h


def dyadic_blocks(count):
    """Consecutive rank bins, each with its own valid lower magnitude."""
    if count<=0:return
    start=0
    while start<count:
        size=min(max(start,1),count-start)
        yield start,size
        start+=size


def packed_one_contraction_bound(z,N,cap):
    """All other cycle vertices distinct: dyadically packed ratio bound.
    Each tested product comparison is exact, and the envelope grows with length.
    """
    m=z["m"];D,lo,hi,groups=bounds(z,N)
    Uc=max(u for a,l,u in groups if a<m)
    amax=max(z["a"])
    cmax=max([0]+[m*b-a*r for r,(a,b) in enumerate(zip(z["a"],z["b"])) if a>=m])
    assert Uc<D<amax*N
    def possible(k):
        num,den=Uc,D
        for j,size in dyadic_blocks(k-1):
            y=N+j
            num*=(amax*y+cmax)**size
            den*=(m*y)**size
        return num>=den
    if cap<2:return cap+1
    l,h=1,2
    while not possible(h):
        if h==cap:return cap+1
        l,h=h,min(h*2,cap)
    while l+1<h:
        mid=(l+h)//2
        if possible(mid):h=mid
        else:l=mid
    return h


def residue_packed_envelope(z,n,counts):
    """Exact necessary product interval for a distinct nondecreasing-from-seed prefix.
    Returns (lower numerator, upper numerator, common denominator).
    The lower envelope is meaningful whenever the scaled factors are nonnegative.
    """
    m=z["m"];lo=hi=den=1
    assert n>0
    for r,count in counts.items():
        a=z["a"][r];c=m*z["b"][r]-a*r
        least=n+(r-n)%m
        for j in range(count):
            y=least+m*j
            lo*=max(0,a*y+min(0,c))
            hi*=a*y+max(0,c)
            den*=m*y
    return lo,hi,den


def correction_eta(z):
    m=z["m"]
    return max(Fraction(max(0,m*b-a*r),a)
               for r,(a,b) in enumerate(zip(z["a"],z["b"])))


class Budget(Exception):pass


def histogram(z,N,groups,k,spent,cap,cert):
    """Return a necessary-compatible count vector or None; exact exhaustive pruning."""
    m=z["m"];D=m*N; target=D**k;p=cert["prime"];e=cert["valuation"];L=cert["block_length"]
    req=(k+L-1)//L
    for a,_,_ in groups: assert valuation(a,p)<=e
    ds=[e-valuation(a,p) for a,_,_ in groups]
    min_a,max_a=groups[0][0],groups[-1][0]
    assert min_a<m<max_a
    def check(cnt):
        return (any(c and a<m for c,(a,_,_) in zip(cnt,groups))
            and any(c and a>m for c,(a,_,_) in zip(cnt,groups))
            and sum(c*v for c,v in zip(cnt,ds))>=req
            and prod(a**c for (a,_,_),c in zip(groups,cnt))!=m**k)
    def use():
        spent[0]+=1
        if spent[0]>cap: raise Budget()
    if len(groups)==2:
        a,lc,uc=groups[0];b,le,ue=groups[1]
        assert lc<le and uc<ue
        # First expanding count for which upper product can reach 1.
        lo,hi=1,k-1
        if hi<lo:return None
        # Avoid repeated large pow when nearly all steps must expand.
        if uc*ue**(k-1)<target:return None
        while lo<hi:
            use();mid=(lo+hi)//2
            if uc**(k-mid)*ue**mid>=target:hi=mid
            else:lo=mid+1
        j=lo
        while j<k:
            use()
            if lc**(k-j)*le**j>target:return None
            if uc**(k-j)*ue**j>=target and check([k-j,j]):return [k-j,j]
            j+=1
        return None
    s=len(groups)
    # Exact integer powering cached only for small audited multi-group lengths.
    powers=[([l**j for j in range(k+1)],[u**j for j in range(k+1)]) for _,l,u in groups]
    mins=[min(l for _,l,_ in groups[i:]) for i in range(s)]
    maxs=[max(u for _,_,u in groups[i:]) for i in range(s)]
    minpowers=[[v**j for j in range(k+1)] for v in mins]
    maxpowers=[[v**j for j in range(k+1)] for v in maxs]
    stack=[(0,k,1,1,[])]
    while stack:
        use();i,rem,lower,upper,cnt=stack.pop()
        if lower*minpowers[i][rem]>target or upper*maxpowers[i][rem]<target:continue
        lp,up=powers[i]
        if i==s-1:
            counts=cnt+[rem]
            if lower*lp[rem]<=target<=upper*up[rem] and check(counts):return counts
        else:
            for c in range(rem+1):
                stack.append((i+1,rem-c,lower*lp[c],upper*up[c],cnt+[c]))
    return None


def scan_two_groups(z,N,groups,first,limit,cap,cert):
    """Exact incremental search. Each new k increases the minimum expanding
    count by at most one; products are updated by exact integer division."""
    m=z["m"];D=m*N
    (a,lc,uc),(b,le,ue)=groups
    p=cert["prime"];e=cert["valuation"];L=cert["block_length"]
    if first>limit:return first,None,"period-cap",0
    k=first;t=D**k;low,high=1,k
    while low<high:
        mid=(low+high)//2
        if uc**(k-mid)*ue**mid>=t:high=mid
        else:low=mid+1
    j=low;U=uc**(k-j)*ue**j;V=lc**(k-j)*le**j
    da=e-valuation(a,p);db=e-valuation(b,p)
    assert da>=0 and db>=0 and lc<le and uc<ue
    nodes=0
    while k<=limit:
        if U<t:
            assert j<k
            U=U//uc*ue;V=V//lc*le;j+=1
        assert U>=t
        jj=j;u=U;v=V
        while jj<k and v<=t:
            nodes+=1
            if nodes>cap:return k,None,"node-cap",nodes
            # The positive deficit makes A != m**k automatic.
            if ((k-jj)*da+jj*db)*L>=k:
                return k,[k-jj,jj],"necessary-histogram",nodes
            u=u//uc*ue;v=v//lc*le;jj+=1
        k+=1;t*=D;U*=uc;V*=lc
    return k,None,"period-cap",nodes


def cycle_report(z,N,period_cap=50000,node_cap=250000):
    cert,groups=mix_certificate(z,N);D=cert["scaled_denominator"];m=z["m"]
    Uc=max(u for a,l,u in groups if a<m);Umax=max(u for a,l,u in groups)
    # Binary search exact cutoff; no histogram evaluation below this cutoff.
    coarse=one_contraction_min_length(D,Uc,Umax,period_cap)
    packed=packed_one_contraction_bound(z,N,period_cap)
    first=max(coarse,packed)
    spent=[0];witness=None;reason="period-cap"
    # Many-group rules reach the cap early; limit lengths to a bounded
    # memory footprint independently of the one-contraction exclusion.
    limit=period_cap if len(groups)==2 else min(period_cap,max(128,first))
    if limit<period_cap:reason="multi-group-length-cap"
    k=first
    if len(groups)==2:
        k,w,reason,nodes=scan_two_groups(z,N,groups,first,limit,node_cap,cert)
        spent[0]=nodes
        if w is not None:
            witness=[{"a":g[0],"count":c} for g,c in zip(groups,w) if c]
    while len(groups)>2 and k<=limit:
        try:w=histogram(z,N,groups,k,spent,node_cap,cert)
        except Budget:
            reason="node-cap";break
        if w is not None:
            witness=[{"a":g[0],"count":c} for g,c in zip(groups,w) if c]
            reason="necessary-histogram";break
        k+=1
    return {"id":z["id"],"name":z["name"],"N":N,
            "mix":cert,"groups":groups,
            "one_contraction_period_lower_bound":coarse,
            "distinct_packed_period_lower_bound":packed,
            "positive_offset_eta":str(correction_eta(z)),
            "competing_period_lower_bound":k,"first_unexcluded_reason":reason,
            "histogram_period_cap":limit,"candidate_histogram_not_cycle":witness,"search_nodes":spent[0]}


def report(N=100001,period_cap=50000,node_cap=250000):
    rows=[cycle_report(materialize(raw),N,period_cap,node_cap) for raw in CATALOGUE]
    return {"systems":len(rows),"N":N,"period_cap":period_cap,"node_cap":node_cap,
            "mix_certificates":sum(r["mix"] is not None for r in rows),
            "simple_noncontracting_scc":sum(r["mix"]["noncontracting_sccs_simple"] is True for r in rows),
            "period_bounds":len(rows),"rows":rows}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--N",type=int,default=100001)
    p.add_argument("--period-cap",type=int,default=50000)
    p.add_argument("--node-cap",type=int,default=250000)
    a=p.parse_args()
    print(json.dumps(report(a.N,a.period_cap,a.node_cap),indent=2))
