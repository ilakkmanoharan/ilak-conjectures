"""Independent consistency checks for stored exact evidence; no universal claim."""
import json
from pathlib import Path
P=Path(__file__).resolve().parent
def read(name):return json.loads((P/name).read_text())
a=read("lift-depth-9.json")
assert a==read("lift-depth-block-direct-9.json")
assert (P/"lift-depth-9.json").read_bytes()==(P/"lift-depth-block-direct-9.json").read_bytes()
old=json.loads((P.parent/"phase9/lift-depth-8.json").read_text())
for i,x in enumerate(old["levels"]):
    for key in ("lift_count","admissible_nodes","unresolved","max_last_lift_horizon","max_first_failure"):
        assert x[key]==a["levels"][i][key]
    if i<8:assert x["tested_next_lifts"]==a["levels"][i]["tested_next_lifts"]
assert a["all_lift_budgets_through"]==9 and a["minimum_lifts_on_infinite_ray"]==10
assert sum(x["admissible_nodes"] for x in a["levels"])==247178954
assert max(x["max_first_failure"] for x in a["levels"])==818
assert not any(x["unresolved"] for x in a["levels"])
ed=read("edge-audit-7.json")
assert ed["edges"]==sum(x["admissible_nodes"] for x in a["levels"][1:8])
assert ed["terminal"]==sum(x["admissible_nodes"] for x in a["levels"][:7])
assert ed["budget_rows"][-1]["terminal"]==31347
assert ed["budget_rows"][-1]["all_edges"]==418552
def fail(n,cap=4096):
    x=n;p=1
    for j in range(1,cap+1):
        if x%2:x=(3*x+1)//2;p*=3
        else:x//=2
        if p<1<<j:return j
    return None
w=ed["lag_witness"]
r,n=int(w["parent"]),int(w["child"])
assert n==r+(1<<w["lift_j"])
assert fail(r)==w["parent_h"] and fail(n)==w["child_h"]
assert fail(11)==5 and fail(27)==59 and fail(31)==56 and fail(95)==8
z=read("residue-budget.json")
assert z["brute_force_checks"]==33
assert z["families"][0]["budget"]==3
q=next(x for x in z["families"][0]["rows"] if x["horizon"]==8)
assert int(q["total"])-int(q["uncertified"])==177
for f in z["families"]:
    for row in f["rows"]:
        assert 0<=int(row["uncertified"])<=int(row["final_tail_upper"])<=1<<row["horizon"]
print("PASS: byte-identical independent depth-nine searches; depth-eight cross-check; edge counts and direct lag witnesses; exact residue count and bounds.")
