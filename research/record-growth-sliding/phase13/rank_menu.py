"""Exact cofinal classification of finite dominant splice menus.
For each H-cylinder and tail weight d>=1, non-division witnesses give sharp
worst-rank bounds; higher-odd count (division) witnesses cannot help sparse tails.
Only the arithmetic finite-horizon classification is asserted, not Collatz.
"""
import argparse,json,hashlib
from pathlib import Path
from word_core import enumerate_levels

def build(H):
    levels,powers=enumerate_levels(H)
    # At each length collect the best record of lower weight, shorter length,
    # smaller representative. Keep Pareto records in increasing length.
    records={}
    all_prefix={}
    for t in range(H+1):
        # A single length may have several words of same a,x. First minimize weight then rep.
        cur={}
        for w in levels[t]:
            key=(w.a,w.x)
            if key not in cur or (w.weight,w.r)<(cur[key].weight,cur[key].r):
                cur[key]=w
        for key,w in cur.items():
            hist=records.setdefault(key,[])
            if not hist or w.weight<hist[-1].weight:hist.append(w)
        for v in levels[t]:
            if t==0: all_prefix[(t,v.r)]=[];continue
            A=powers[v.a];opts=[]
            for b in range(1,v.a+1):
                B=powers[b];y=(v.x-1)%B+1
                for w in reversed(records.get((b,y),())):
                    if B*(1<<t)<A*(1<<w.t):continue
                    C=A//B;D=(v.x-y)//B
                    assert D>=0
                    opts.append((w,C,D))
                    break
            all_prefix[(t,v.r)]=opts
    return levels,powers,all_prefix

def options(v,H,opts):
    DH=1<<H
    for t in range(1,H+1):
        rt=((v.r-1)&((1<<t)-1))+1
        offset=(v.r-rt)>>t
        for w,c,d in opts[t,rt]:
            m0=w.r+(1<<w.t)*(d+c*offset)
            slope=(1<<(w.t+H-t))*c
            assert 1<=m0<=slope<=DH
            yield (t,w,m0,slope,c)

def winner(v,H,K,opts):
    p=v.weight;tail=K-p;N=1<<H
    best=None
    for t,w,m0,slope,c in options(v,H,opts):
        bound=(m0-1).bit_count()+c.bit_count()*tail
        if bound>K:continue
        if bound<K:cut=0;typ='weight'
        elif slope<N:
            cut=max(0,(m0-v.r)//(N-slope)+1);typ='lex'
        elif m0<v.r:
            cut=0;typ='lex'
        else:continue
        # Prefer strict weight drop, then uniformity, then small cutoff and seed.
        key=(bound>=K,cut,m0,slope,t,w.t)
        if best is None or key<best[0]:
            best=(key,dict(t=t,s=w.t,b=w.a,u=w.r,m0=m0,slope=slope,c=c,bound=bound,cutoff=cut,kind=typ,tail=tail))
    return None if best is None else best[1]

def run(H,ks,out):
    levels,powers,opts=build(H);lev=levels[H]
    out.mkdir(exist_ok=True,parents=True)
    tables={K:bytearray(1<<H) for K in ks}
    results={}
    for K in ks:
        counts=dict(H=H,K=K,strict_words=len(lev),too_heavy=0,zero_tail=0,sparse_tail=0,weight_drop=0,lex_tie=0,obstructed=0,uniform_all_tail=0,zero_tail_reducible=0,zero_tail_no_integer_witness=0)
        bytail={}
        examples={};table=tables[K];rows=[]
        # code: 0 nonstrict; 1 too heavy; 2 zero-tail no integer reduction;
        # 3 zero-tail integer reduction; 4 cofinal weight drop; 5 cofinal rank tie;
        # 6 finite-menu obstruction.
        for v in lev:
            p=v.weight;d=K-p
            if d<0:counts['too_heavy']+=1;table[v.r-1]=1;continue
            cert=winner(v,H,K,opts)
            if d==0:
                counts['zero_tail']+=1
                if cert and cert['cutoff']==0:
                    counts['zero_tail_reducible']+=1;table[v.r-1]=3
                else:counts['zero_tail_no_integer_witness']+=1;table[v.r-1]=2
                continue
            counts['sparse_tail']+=1
            cnt=bytail.setdefault(d,dict(total=0,weight_drop=0,lex_tie=0,obstructed=0))
            cnt['total']+=1
            if cert is None:
                typ='obstructed';table[v.r-1]=6
            else:
                typ='weight_drop' if cert['kind']=='weight' else 'lex_tie'
                table[v.r-1]=4 if typ=='weight_drop' else 5
                if cert['cutoff']<=2**d-1:counts['uniform_all_tail']+=1
                # Verify exact joins and rank at adversarial widely spaced sample q,
                # and at one more close-packed feasible q.
                from word_core import exact_word
                for Q in (sum(1<<(20+23*i) for i in range(d)),(2**d-1)<<20):
                    if Q<cert['cutoff']:continue
                    n=v.r+(1<<H)*Q;m=cert['m0']+cert['slope']*Q
                    x,a,_=exact_word(n,cert['t']);y,b,_=exact_word(m,cert['s'])
                    assert x==y and 3**b*2**cert['t']>=3**a*2**cert['s']
                    assert ((m-1).bit_count(),m)<((n-1).bit_count(),n)
            counts[typ]+=1;cnt[typ]+=1
            # Keep small representatives for explicit examples, including tail weight 1.
            key=typ+':'+str(d)
            row=dict(r=v.r,word=format(v.bits,f'0{H}b'),a=v.a,p=p,d=d,certificate=cert)
            if key not in examples or v.r<examples[key]['r']:examples[key]=row
        counts['by_tail_weight']={str(k):v for k,v in sorted(bytail.items())}
        counts['examples']=examples
        counts['sha256']=hashlib.sha256(table).hexdigest()
        (out/f'rank-table-K{K}.bin').write_bytes(table)
        (out/f'rank-menu-K{K}.json').write_text(json.dumps(counts,indent=2)+'\n')
        results[K]=counts
        print(json.dumps({k:v for k,v in counts.items() if k not in ('examples','by_tail_weight')},indent=2),flush=True)
    return results
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--H',type=int,default=22);p.add_argument('--K',type=int,nargs='+',default=[11,12])
    p.add_argument('--out',type=Path,default=Path('h22'))
    a=p.parse_args();run(a.H,a.K,a.out)
