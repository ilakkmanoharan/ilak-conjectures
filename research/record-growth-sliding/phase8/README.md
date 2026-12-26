# Phase VIII — arithmetic regularity gap

- paper.md: coefficient survivor equivalence, residue lift dichotomy, a near-neutral repetition bound, constructive non-integer fractal ray family, and exact frontier.
- RegularityInterfaces.lean: ten supporting declarations; see Atlas CI for verified status. Analytic and probabilistic arguments remain paper proofs.
- coefficient_scan.cpp, thresholds.hpp, coefficient-evidence*.json: exact two seed-range scans; thresholds independently verified.
- ray_audit.py and ray-evidence.json: deterministic symbolic ray certificate and independent verification of saved threshold/record witnesses.

Build and replay:
```sh
c++ -O3 -std=c++17 coefficient_scan.cpp -o /tmp/fda-coeff
/tmp/fda-coeff 20000000
/tmp/fda-coeff 100000000
python3 ray_audit.py
```

The symbolic specimens are deliberately rays with no fixed positive-integer realization, not divergent Collatz orbits. Research review only. AI assistance: ChatGPT GPT-6.2 for derivation, proof/code drafting, tests, and verification workflow.
