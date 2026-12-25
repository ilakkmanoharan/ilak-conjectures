# S7-L: mixed-radix lifting and pointwise obstruction
AI-assisted working research by Ilakkuvaselvi Manoharan, 2026-12-25 CT. Not peer reviewed. No universal convergence or competing-cycle exclusion claim.

[Source PR #42](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/pull/42), code commit 20b664ce26c531748b4b18b4274ec9e9edb38cb7. [CI 51794339131](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51794339131) passed both jobs; 75 combined tests. [CI 51794738815](https://github.com/ilakkmanoharan/FractalDynamicsAtlas/actions/runs/51794738815) passed proof job 160124011385: 11 generic supporting declarations + 61 finite concrete catalogue premises.

Reproduce with Python standard library:

    python3 -m unittest -v test_gfg10pr7s7l.py
    python3 gfg10pr7s7l.py > /tmp/s7l.json
    cmp gfg10pr7s7l_evidence.json /tmp/s7l.json
    python3 generate_gfg10pr7s7l_lean.py > /tmp/GFG10PR7S7LCatalogue.lean
    cmp GFG10PR7S7LCatalogue.lean /tmp/GFG10PR7S7LCatalogue.lean

Using Lean 4.19.0:

    lean GFG10PR7S7L.lean
    lean GFG10PR7S7LCatalogue.lean

The concrete input reconstruction and infinite analytic/survivor arguments are not fully Lean verified. Review the manuscript and verification receipt. The 60 reconstructed maps plus the shortcut are the scope. All rights reserved in the manuscript; no license is newly granted by this archive.
