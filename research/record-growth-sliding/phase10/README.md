# Phase X — Arithmetic lift propagation

- Paper: suffix synchronization criterion; strict contraction budget; exact residue cover and companion-family density-one theorem. Pointwise canonical endpoint exclusion remains open.
- Exact depth-nine result: all 235,435,908 depth-nine admissible nodes fail by 818; hence >=10 lifts by horizon 818 for every survivor. Endpoint and direct-seed block algorithms agree byte-for-byte.
- Edge audit: 587,340 actual edges through depth seven, testing every applied certificate.
- Residue-budget DP: exact counts with independent brute-force small checks.
- Lean: ten supporting declarations; see Atlas CI. Large computations and general analytic density proofs not formalized in Lean.

Replay from this directory:

```sh
c++ -O3 -std=c++17 -pthread lift_depth_parallel.cpp -lgmpxx -lgmp -o /tmp/fda-depth-parallel
/tmp/fda-depth-parallel 9 4096 8 > lift-depth-9.json
c++ -O3 -std=c++17 -pthread lift_depth_block_direct.cpp -lgmpxx -lgmp -o /tmp/fda-depth-block
/tmp/fda-depth-block 9 4096 8 > lift-depth-block-direct-9.json
cmp lift-depth-9.json lift-depth-block-direct-9.json
c++ -O3 -std=c++17 edge_audit.cpp -lgmpxx -lgmp -o /tmp/fda-edge-audit
/tmp/fda-edge-audit 7 > edge-audit-7.json
python3 residue_budget.py
python3 verify.py
```

Both searches partition at depth four; full coverage follows from disjoint finite lift histories and the Phase IX exhaustive recursion. Guard cap 4096 reports unresolved cases. All numerical checks use exact integers. AI-assisted research draft, no unrestricted theorem or upstream acceptance.
