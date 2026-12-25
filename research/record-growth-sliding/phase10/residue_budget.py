"""Exact suffix-budget coverage. Counts words, hence residue classes, not actual parents."""
import json,math
from fractions import Fraction
from pathlib import Path
KS=(2,8,16,32,64,128,256,512)
DS=(1,2,4,8,16,32)
def counts(B,H):
    # A word remains uncertified iff B*3^odd > 2^k at every k (incl. k=0).
    p3=[3**j for j in range(H+1)]
    v=[int(B>1)]
    out={}
    for k in range(1,H+1):
        u=[0]*(k+1)
        for a in range(k+1):
            if B*p3[a]>1<<k:
                u[a]=(v[a] if a<k else 0)+(v[a-1] if a else 0)
        v=u
        if k in KS or k==H:
            exc=sum(v)
            tail=sum(math.comb(k,a) for a in range(k+1) if B*p3[a]>1<<k)
            assert 0<=exc<=tail<=1<<k
            out[k]={"horizon":k,"uncertified":str(exc),"total":str(1<<k),
                    "certified_fraction":float(Fraction((1<<k)-exc,1<<k)),
                    "final_tail_upper":str(tail)}
    return out
def brute(B,H):
    bad=0
    for r in range(1<<H):
        x=r;p=1
        if B<=1:continue
        for j in range(1,H+1):
            if x%2:p*=3;x=(3*x+1)//2
            else:x//=2
            if B*p<=1<<j:break
        else:bad+=1
    return bad
rows=[]
for d in DS:
    for w in (0,1):
        if d==1 and w==1:continue # final failure step cannot be odd
        B=3**(1-w)*2**(d-1)
        for k in (2,8,12):assert int(counts(B,k)[k]["uncertified"])==brute(B,k)
        rows.append({"distance":d,"parent_parity":w,"budget":B,"rows":list(counts(B,max(KS)).values())})
result={"definition":"Uncertified iff B*3^odd(k)>2^k for all prefix k=0..H; parity-vector bijection gives exactly this number of endpoint residue classes.",
        "brute_force_checks":len(rows)*3,"families":rows}
Path(__file__).with_name("residue-budget.json").write_text(json.dumps(result,indent=2)+"\n")
for row in rows:
    if row["parent_parity"]==0:
        print(row["distance"],row["budget"],[(r["horizon"],round(r["certified_fraction"]*100,6)) for r in row["rows"] if r["horizon"] in (32,64,128,256,512)])
