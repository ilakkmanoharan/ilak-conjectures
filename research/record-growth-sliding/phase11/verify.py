"""Check retained summaries and regenerated evidence where available."""
import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parent
def read(p): return json.loads(p.read_text())
n=read(P/'splice-naive-summary-8-20.json')
a=read(P/'splice-index-8-20.json')
b=read(P/'splice-index-12-22-fast.json')
for k in ('total_forward_surviving_residues','baseline_total','splice_total','baseline_by_mod3','splice_by_mod3'):
    assert n[k]==a[k]
for x in n['rows']:
    y=next(y for y in a['rows'] if x['r']==y['r'])
    for k in ('baseline_counts','splice_counts'):
        assert list(map(int,x[k]))==list(map(int,y[k]))
assert n['audited_positive_samples']==57890
for d,H,S,count in ((a,8,20,38286538353),(b,12,22,4596510103920)):
    assert (d['T'],d['S'])==(H,S)
    assert int(d['common_modulus'])==2**H*3**S
    assert int(d['total_forward_surviving_residues'])==d['strict_forward_classes']*3**S
    assert sum(map(int,d['splice_by_mod3']))==int(d['splice_total'])==count
    for k in ('baseline','splice'):
        for i in range(3):
            assert sum(int(x[k+'_counts'][i]) for x in d['rows'])==int(d[k+'_by_mod3'][i])
assert len(b['universal_forward_classes'])==66
e=read(P/'splice-edge-audit-7.json')['levels']
for k,v in {'edges':587340,'early':9,'eligible':587331,'covered':287384,'lower_lift_budget':698,'within_known_depth9':6037,'div3':209578,'div3covered':19115,'transfer_unresolved':0}.items():
    assert sum(x[k] for x in e)==v
full=P/'splice-sieve-8-20.json'
if full.exists(): assert hashlib.sha256(full.read_bytes()).hexdigest()==n['full_json_sha256']
for q in range(1000):
    n0,m=273+1458*q,191+1024*q
    assert (3*n0+1)//2==410+2187*q
    x=m
    for bit in '1111110100':
        assert x%2==int(bit)
        x=(3*x+1)//2 if x%2 else x//2
    assert x==410+2187*q and m<n0
from splice_sieve import exact_failure
assert [exact_failure(x) for x in (2287,10479,7359)]==[50,32,43]
print("Phase XI receipt arithmetic and 1,000 divisible-three examples: PASS")
