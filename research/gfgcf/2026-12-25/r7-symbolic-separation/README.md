# GFG-10P-R7-S — symbolic separation supplement

Source revision: https://github.com/ilakkmanoharan/FractalDynamicsAtlas/commit/11276daae5f70f0fbf2f26079a78a94ee4e99123

Source draft PR: https://github.com/ilakkmanoharan/FractalDynamicsAtlas/pull/40

This supplements the independent R7 revision already archived in the parent snapshot. It does not replace the other R7 work. See GFG10PR7S.md for complete proofs and precise hypotheses.

Reproduce from the source commit: in experiments run python3 -m unittest -v test_gfg10pr7s.py; python3 gfg10pr7s.py and compare JSON; python3 generate_gfg10pr7s_lean.py and compare generated Lean source. In formal/gfgcf run lake build, then lake env lean GFG10PR7S.lean and lake env lean GFG10PR7SCatalogue.lean. Source commit CI run 51745567531 was queued at archival time; no Lean verification claim until independent observed success. Baseline test log pertains to earlier local snapshot, not concurrent R7 changes.

Unrestricted GFG-10P-R7 and competing cycles remain OPEN. All catalogue results concern reconstructed definitions. No universal proof or independent novelty claim.
