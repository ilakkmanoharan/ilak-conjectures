"""Replay independent finite claims and cross-check the two depth enumerators."""
import json
from pathlib import Path
from lift_depth import thresholds, stopping
P=Path(__file__).parent
def read(name):return json.loads((P/name).read_text())
th=thresholds(4096)
for j in range(1,len(th)):
    assert 3**(th[j]-1)<2**j<3**th[j]
header=(P/"thresholds.hpp").read_text()
header_numbers=list(map(int,header.split("{")[1].split("}")[0].split(",")))
assert header_numbers==th[:513]
prev=read("sieve-100m.json")
for fn in ["sieve-100m.json","sieve-1b.json","sieve-10b.json"]:
    d=read(fn)
    assert d["excluded_by_prefix"]+d["candidates_checked"]==d["seed_bound"]
    assert d["unresolved_at_cap"]==0 and not d["overflow"]
    last=0
    for row in d["survival_records"]:
        assert row["first_horizon"]==last+1
        assert stopping(row["least_seed"],th)==row["last_horizon"]+1
        last=row["last_horizon"]
    assert last==d["maximum_survival_horizon"]
    assert d["survival_records"][:len(prev["survival_records"])]==prev["survival_records"]
a,b=read("lift-depth-7.json"),read("lift-depth-8.json")
for d in range(8):
    for key in ["lift_count","admissible_nodes","unresolved","max_last_lift_horizon","max_first_failure"]:
        assert a["levels"][d][key]==b["levels"][d][key],(d,key)
    if d<7:assert a["levels"][d]["tested_next_lifts"]==b["levels"][d]["tested_next_lifts"]
assert read("lift-depth-direct-8.json")==b
assert b["all_lift_budgets_through"]==8 and b["minimum_lifts_on_infinite_ray"]==9
assert max(row["max_first_failure"] for row in b["levels"])==634
# Direct finite check for representative coding at horizon seven.
assert all((r-1).bit_count()>=3 for r in range(1,129) if stopping(r,th)>7)
print("Thresholds, all exact frontier witnesses, hierarchy nesting, 8 shared Python depth levels, independent full depth-eight GMP replay, seven-bit check: PASS")
