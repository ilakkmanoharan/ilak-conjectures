#!/usr/bin/env python3
"""Independent affine-recurrence replay of maximum-time witnesses and a small prefix.
Does not independently rerun every one of the 10.9 million seeds.
"""
import json
from pathlib import Path
from audit import CATALOGUE, materialize
from exclusion import SHORTCUT, direct_exit
from cycle_bounds import cycle_bounds
here=Path(__file__).resolve().parent

def alternate_exit(z,n,cap):
    targets=set(z['c']); m=z['m']; x=n
    if x in targets:return 0,x
    for j in range(1,cap+1):
        r=x%m;a=z['a'][r];c=m*z['b'][r]-a*r
        x,rem=divmod(a*x+c,m)
        assert rem==0 and x>0
        if x<n or x in targets:return j,x
    return None,x

def main():
    rules={z['id']:z for z in [*map(materialize,CATALOGUE),SHORTCUT]}
    e=json.loads((here/'evidence.json').read_text()); ext=json.loads((here/'shortcut-4m.json').read_text())
    counts=witnesses=0
    for row in [*e['rank_scan'],ext]:
        z=rules[row['id']];z=dict(z,c=set(z['c']))
        assert all(alternate_exit(z,n,10000)==direct_exit(z,n,10000) for n in range(1,501));counts+=500
        for w in row['witnesses']:
            assert alternate_exit(z,w['seed'],row['cap'])==(row['max_rank_exit'],w['endpoint']);witnesses+=1
    for name,B in [('cycle-evidence.json',1000000),('cycle-4m-evidence.json',4000000)]:
        assert json.loads((here/name).read_text())==cycle_bounds(10000,B)
    print(json.dumps(dict(alternate_prefix_comparisons=counts,maximum_witness_replays=witnesses,cycle_bound_replays=2),indent=2))
if __name__=='__main__':main()
