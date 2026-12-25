"""Validate Phase XII receipts, cross-check adjacent phase, and sample the explicit family."""
import json,hashlib
from pathlib import Path
from lift_weight_sieve import exact_word
P=Path(__file__).resolve().parent
def read(name):return json.loads((P/name).read_text())
a=read('lowword-depth10.json');b=read('lowword-depth10-b10.json');c=read('depth10-frontier.json')
assert a==b
assert a['requested_depth']==10 and a['horizon_cap']==4096
assert a['all_lift_budgets_through']==10 and a['minimum_lifts_on_infinite_ray']==11
assert all(not v['unresolved'] for v in a['levels'])
assert sum(v['admissible_nodes'] for v in a['levels'])==5428307021
assert a['levels'][-1]['admissible_nodes']==5181128067
assert a['levels'][-1]['max_first_failure']==1010
assert a['low_word_leaf_failures']+a['full_gmp_leaf_fallbacks']==5181128067
assert a['levels'][:-1]==c['levels']
assert c['depth10_total']==5181128067
assert sum(c[k] for k in ('early_failure','same_odd_weight_drop','different_odd_weight_drop','uncovered','impossible'))==c['depth10_total']
assert c['max_split_j']+1==a['levels'][-1]['max_last_lift_horizon']
prev=P.parent/'phase10/lift-depth-9.json'
if prev.exists():
    d=json.loads(prev.read_text())
    for v,w in zip(a['levels'],d['levels']):
        for k in w:
            if k!='tested_next_lifts' or v['lift_count']<9:assert v[k]==w[k]
for K,path in ((10,'h22'),(11,'h22-k11')):
    z=read(path+'/weight-sieve.json')
    assert z['K']==K and z['H']==22
    assert z['surviving']==93222
    assert sum(z[k] for k in ('infeasible','uncovered','same_count','different_count'))==93222
    full=P/path/'weight-table.bin'
    if full.exists():assert hashlib.sha256(full.read_bytes()).hexdigest()==z['table_sha256']
for q in range(1000):
    n=3039+4096*q;m=2279+3072*q
    xn,a1,_=exact_word(n,12);xm,b1,_=exact_word(m,10)
    assert xn==xm==4870+6561*q and (a1,b1)==(8,7)
    assert (n-1).bit_count()==9+q.bit_count()
    assert (m-1).bit_count()<=6+2*q.bit_count()
    if q.bit_count()<=2:assert (m-1).bit_count()<(n-1).bit_count()
assert read('independent-audit.json')==dict(brute_horizon=14,K10_prefix_certificates=296,K11_prefix_certificates=310,direct_big_integer_block_checks=20480)
print('Phase XII receipt, full block-width replay, frontier count and 1,000 mixed-count examples PASS.')
