# Appendix C. Earlier experimental maps

The LemmaPilot Collatz page records six earlier candidate rules. Each asks whether every positive integer eventually enters the cycle displayed for its map. The page reports exact-integer cycle entry for each start from 1 through 1,000,000 per rule. Universal entry and the originality of the exact coefficient sets remain open. The six share their own computational record, which this appendix preserves alongside the 59-rule atlas in Chapter 7. [LemmaPilot experimental record](https://ilakk-manoharan.vercel.app/projects/lemmapilot/collatz-conjecture#experimental-cycle-conjectures) · [Canonical 29-map source](https://github.com/ilakkmanoharan/SciLayer/blob/816e966da7b717c2c69f5c423a484e6ffef79aa1/content/articles/twenty-nine-fractal-cycle-conjectures/maps.json)

For each row, write the start as $n=mq+r$ with $0\le r<m$ and use $T(n)=a_rq+b_r$. The arrays start at residue 0. Each cycle shows the full orbit order through its closing arrow.

| Candidate | $m$ | $a$ | $b$ | Designated cycle |
| --- | ---: | --- | --- | --- |
| Sierpiński arrowhead curve | 3 | $(1,3,4)$ | $(0,6,4)$ | 1 → 6 → 2 → 4 → 9 → 3 → 1 |
| Sierpiński tetrahedron | 4 | $(1,1,5,6)$ | $(0,2,11,2)$ | 2 → 11 → 14 → 26 → 41 → 12 → 3 → 2 |
| Conway–Radin pinwheel substitution | 5 | $(1,2,5,9,1)$ | $(0,11,9,1,2)$ | 1 → 11 → 15 → 3 → 1 |
| Three-dimensional Vicsek fractal | 7 | $(1,13,4,3,5,3,10)$ | $(0,6,16,13,19,20,2)$ | 2 → 16 → 24 → 22 → 45 → 31 → 25 → 34 → 42 → 6 → 2 |
| Cantor cube | 8 | $(1,4,4,5,1,1,4,9)$ | $(0,20,11,17,22,22,16,10)$ | 3 → 17 → 28 → 25 → 32 → 4 → 22 → 24 → 3 |
| Peano curve | 9 | $(1,3,10,15,17,10,1,9,15)$ | $(0,22,23,11,9,7,2,24,19)$ | 8 → 19 → 28 → 31 → 60 → 8 |

Two names recur in the atlas. The revised Peano rule in Conjecture 25 uses a different modulus-9 coefficient set and has a seven-cycle through 2. The revised Sierpiński arrowhead rule in Conjecture 26 uses a different modulus-3 coefficient set and has the three-cycle $1\to9\to3\to1$. Use the exact coefficients when comparing evidence across versions. [Revised Peano proposal #248192](https://github.com/lefttosolve2/open-math-agents/pull/248192) · [Revised Sierpiński arrowhead proposal #248223](https://github.com/lefttosolve2/open-math-agents/pull/248223)
