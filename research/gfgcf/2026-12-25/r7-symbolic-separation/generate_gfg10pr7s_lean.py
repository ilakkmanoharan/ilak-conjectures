#!/usr/bin/env python3
"""Generate only exact integer rate comparisons, not analytic theorem proofs."""
from gfg10pr7s import report

def main():
    print("import Std\n\nnamespace GFGCF.SymbolicSeparation.Catalogue\n")
    print("set_option maxRecDepth 10000\nset_option maxHeartbeats 0\n")
    rows=report()["rows"]
    for i,r in enumerate(rows):
        c=r["rate_comparison"];G=c["separation"];U=c["growth_numerator"];D=c["growth_denominator"]
        print(f"-- {r['name']}: common length {c['common_length']}")
        print(f"theorem rate_{i} : ({U} : Nat)^6 < ({G} : Nat)^5 * ({D} : Nat)^6 := by decide\n")
    for i in range(len(rows)): print(f"#print axioms rate_{i}")
    print("\nend GFGCF.SymbolicSeparation.Catalogue")
if __name__=="__main__":main()
