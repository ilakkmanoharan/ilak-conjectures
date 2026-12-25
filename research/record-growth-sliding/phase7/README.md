# Phase VII review packet

- paper.md — signed mismatch theorem; finite spectral interval certificates; restricted smooth stretched-exponential exclusion; cycle screen.
- SpectralInterfaces.lean — seven supporting declarations, separate from the analytic paper.
- certify.py + evidence.json.gz.b64 + summary.json — exact integer verifier, compressed full witness data and readable summary.
- rank_prefix.cpp + rank-prefix.json — independent finite descent replay for cycle-screen premise.

`python3 certify.py verify evidence.json.gz.b64` and `c++ -std=c++17 -O2 rank_prefix.cpp -o /tmp/fda-rank && /tmp/fda-rank`.

No universal Collatz proof; no priority claim. Draft for independent review. AI assistance: ChatGPT GPT-6.2 for research derivations, code, Lean proof drafting and verification workflow.
