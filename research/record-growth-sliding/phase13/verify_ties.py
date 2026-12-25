"""Join every directly extracted rank-tie child to its smaller replacement."""
from pathlib import Path
import hashlib,json
from rank_menu import build,winner
from word_core import exact_word,failure,enumerate_levels
H=22;D=1<<H;K=11
table=Path('h22/rank-table-K11.bin').read_bytes()
levels,_,opts=build(H)
witness={}
for v in levels[H]:
    if table[v.r-1]==5:
        w=winner(v,H,K,opts)
        assert w['kind']=='lex' and w['cutoff']<=2**(K-v.weight)-1
        witness[v.r]=w
assert len(witness)==125
maxn=maxm=exacttie=ltwt=0;seen=set();maxseed=None
raw=Path('tie-frontier.txt').read_bytes()
for line in raw.splitlines():
    n,h,r0,L=map(int,line.split());r=r0+1
    assert (n-1).bit_count()==11 and (n-1)%D==r0 and n not in seen and table[r0]==5
    seen.add(n);q=(n-r)//D
    w=witness[r];m=w['m0']+w['slope']*q
    assert ((m-1).bit_count(),m)<(11,n)
    if (m-1).bit_count()==11:exacttie+=1
    else:ltwt+=1
    x,a,_=exact_word(n,w['t']);y,b,_=exact_word(m,w['s'])
    assert x==y and 3**b*2**w['t']>=3**a*2**w['s']
    hm=failure(m);hn=failure(n)
    assert hm and hn==h and hn<=w['t']+hm-w['s']
    if hn>maxn:maxn=hn;maxseed=str(n)
    maxm=max(maxm,hm)
assert len(seen)==5249
data=dict(actual_children=len(seen),registered_tie_classes=len(witness),actual_equal_weight=exacttie,actual_lower_weight=ltwt,max_child_first_failure=maxn,max_replacement_first_failure=maxm,max_child_seed=maxseed,unresolved=0,extraction_sha256=hashlib.sha256(raw).hexdigest())
Path('tie-frontier-audit.json').write_text(json.dumps(data,indent=2)+'\n')
print(data)
