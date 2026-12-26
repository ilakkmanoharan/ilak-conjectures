# Phase IX — Arithmetic lift exclusion

- **Finite arithmetic:** all strict surviving words through horizon 634 need at least nine lifts, by exact finite-budget enumeration through depth 8 with no size cutoff. This is not an unrestricted proof.
- **Exact finite frontier:** m_447 > 10 billion, obtained by residue sieve, not an asymptotic theorem.
- **Paper bounds:** gain occupation, density-zero low-growth visits, and summability provide conditional exclusions of fixed-integer realizations.
- **Lean:** standalone finite-window/count lemmas and small seven-bit certificate. See Atlas PR CI; large computation and analytic derivations are not Lean-verified.
- **Open:** arbitrary-depth arithmetic propagation and all nontrivial cycles.

Replay:
```sh
c++ -O3 -std=c++17 lift_sieve.cpp -o /tmp/lift-sieve
/tmp/lift-sieve 100000000
/tmp/lift-sieve 1000000000
/tmp/lift-sieve 10000000000
c++ -O3 -std=c++17 lift_depth.cpp -lgmpxx -lgmp -o /tmp/lift-depth
/tmp/lift-depth 8
python3 lift_depth.py --depth 7 --out lift-depth-7.json
c++ -O3 -std=c++17 lift_depth_direct.cpp -lgmpxx -lgmp -o /tmp/lift-direct
/tmp/lift-direct 8
python3 verify.py
```

Exact integer arithmetic throughout the enumeration. Python reference recomputes the actual seed parity for each candidate; the optimized GMP endpoint search skips the already-certified prefix; the direct GMP audit recomputes candidate trajectories. The JSON files distinguish the verified finite depth and the guard cap. All publication mirrors remain draft/review only.

AI assistance: ChatGPT GPT-6.2.
