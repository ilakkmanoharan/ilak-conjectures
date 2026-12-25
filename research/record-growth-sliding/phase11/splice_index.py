"""Indexed CRT sieve; independent residue-union construction for cross-checking
splice_sieve.py, and wider exact coverage calculations without giant files."""
import argparse,json,hashlib
from pathlib import Path
from collections import defaultdict
from splice_sieve import words,prefix,audit_certificate

def build_index(levels):
    exact=defaultdict(list)
    low=defaultdict(list)
    for ws in levels[1:]:
        for w in ws:
            e=(w.C*pow(w.D,-1,w.A))%w.A
            exact[w.a,e].append(w)
            # Include each low-3-adic prefix.
            m=1
            for k in range(w.a+1):
                low[k,e%m].append(w)
                m*=3
    return exact,low

def local_rules(v,exact,low):
    # For endpoint x=v.x+v.A*q, choose w with compatible endpoint 3-adic residue.
    x=v.x
    m=1; candidates=[]
    for a in range(v.a):
        if a: candidates.extend(exact.get((a,x%m),[]))
        m*=3
    candidates.extend(low.get((v.a,x%v.A),[]))
    rules={}
    for w in candidates:
        L=v.D*w.A-w.D*v.A
        R=w.D*v.C-v.D*w.C
        if L<0 or (L==0 and R>=0) or (L>0 and R>=L):continue
        # Direct endpoint residue e, instead of the original gcd calculation.
        e=(w.C*pow(w.D,-1,w.A))%w.A
        if w.A<=v.A:
            assert x%w.A==e
            mod,q=1,0
        else:
            assert (e-x)%v.A==0
            mod=w.A//v.A;q=((e-x)//v.A)%mod
        rules.setdefault((mod,q),w)
    return rules

def antichain(rules):
    # A 3-adic cylinder is identified by low base-3 digits.
    trie={}
    for (mod,q) in sorted(rules):
        m=mod;covered=False
        while m>1:
            m//=3
            if (m,q%m) in trie:covered=True;break
        if not covered:trie[mod,q]=rules[mod,q]
    return trie

def counts(cover,r,T,S):
    M=3**S
    c=[0,0,0]
    for mod,q in cover:
        num=M//mod
        if mod==1:
            for j in range(3):c[j]+=num//3
        else:c[(r+(1<<T)*q)%3]+=num
    assert all(0<=x<=M//3 for x in c)
    return c

def run(T,S,out):
    levels=words(S)
    exact,low=build_index(levels)
    cache={v.bits:antichain(local_rules(v,exact,low)) for ws in levels[:T+1] for v in ws}
    vmap={v.bits:v for ws in levels[:T+1] for v in ws}
    h=hashlib.sha256();rows=[];bc=[0]*3;fc=[0]*3;universal=[];num=0
    for v in levels[T]:
        rules={};base={}
        for t in range(T+1):
            pv=vmap[v.bits[:t]]
            off=(v.r-pv.r)//pv.D
            assert (v.r-pv.r)%pv.D==0
            scale=v.D//pv.D
            for (mod,q),w in cache[pv.bits].items():
                Q=((q-off)*pow(scale,-1,mod))%mod if mod>1 else 0
                rules.setdefault((mod,Q),(t,w))
                if t==0:base.setdefault((mod,Q),(t,w))
        f=antichain(rules);b=antichain(base)
        bcnt=counts(b,v.r,T,S);fcnt=counts(f,v.r,T,S)
        assert all(a<=b for a,b in zip(bcnt,fcnt))
        for i in range(3):bc[i]+=bcnt[i];fc[i]+=fcnt[i]
        row={"r":v.r,"bits":v.bits,"baseline_counts":[str(x) for x in bcnt],"splice_counts":[str(x) for x in fcnt],"antichain_size":len(f)}
        if (1,0) in f:
            t,w=f[1,0];n,m=audit_certificate(v.r,T,1,0,t,w,prefix(v,t))
            universal.append({"r":v.r,"bits":v.bits,"t":t,"w":w.bits,"n":str(n),"m":str(m)})
        # Independently spot-check each row's first and last nonempty certificates.
        for key in sorted(f)[:1]+sorted(f)[-1:]:
            t,w=f[key];audit_certificate(v.r,T,*key,t,w,prefix(v,t));num+=1
        for (mod,q),(t,w) in sorted(f.items()):
            h.update(f"{v.r},{mod},{q},{t},{w.bits}\n".encode())
        rows.append(row)
    result={"T":T,"S":S,"strict_forward_classes":len(levels[T]),
        "replacement_words":sum(map(len,levels[1:])),
        "common_modulus":str((1<<T)*3**S),"total_forward_surviving_residues":str(len(levels[T])*3**S),
        "baseline_total":str(sum(bc)),"splice_total":str(sum(fc)),
        "baseline_by_mod3":[str(x) for x in bc],"splice_by_mod3":[str(x) for x in fc],
        "row_samples":num,"universal_forward_classes":universal,
        "antichain_sha256":h.hexdigest(),"rows":rows}
    out.write_text(json.dumps(result,separators=(",",":"))+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ["rows","universal_forward_classes"]},indent=2))
    print("universal",len(universal))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--T",type=int,default=12);p.add_argument("--S",type=int,default=22)
    p.add_argument("--out",type=Path,default=Path(__file__).with_name("splice-index-12-22.json"))
    a=p.parse_args();assert 0<=a.T<=a.S<=24
    run(a.T,a.S,a.out)
