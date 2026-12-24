# Collatz and the Shape of a Loop

**Ilakkuvaselvi Manoharan**  
Independent Researcher, Naperville, Illinois, USA  
[ORCID 0009-0008-8073-5416](https://orcid.org/0009-0008-8073-5416)

Research book · Expanded edition with analytic reductions update · December 13, 2026

An animation of the Collatz conjecture suggested a question. Could a repeating geometric pattern explain why integer trajectories fall into a loop? This book follows that question through three-dimensional models, the binary parity tree, Lean-verified reductions, and an atlas of 59 fractal-inspired cycle conjectures. It gives the complete rules and designated cycles and records the finite audits and Lean dependencies. The evidence update covers the geometric rank proof, three new classical Collatz results, current Left to Solve records, and versioned links to the papers and formal evidence. Chapter 4 includes the finite odd-window deadline, harmonic descent certificates, and survivor exhaustion from the analytic reductions preprint.

The chapters on parity and descent also trace the wave-damping discussion from the orbit of 27 to the amplification bounds and the separate cycle-exclusion problem.

[Read the complete book online](https://ilakk-manoharan.vercel.app/books/collatz-and-the-shape-of-a-loop.html) · [LemmaPilot Collatz project](https://ilakk-manoharan.vercel.app/projects/lemmapilot/collatz-conjecture)

## Contents

### Part I · Classical Collatz

1. [The animation and the arithmetic](chapters/01-the-animation.md)
2. [The backward tree and the question of three dimensions](chapters/02-backward-tree-and-geometry.md)
3. [The parity fractal and the first-descent barrier](chapters/03-parity-fractal.md)
4. [Classical Collatz reductions and parity-count witnesses](chapters/classical-formal-reductions.md)

### Part II · Designing new dynamics

5. [From fractal construction to an integer map](chapters/05-designing-maps.md)
6. [Curvature, refinement, and the ternary seven-cycle](chapters/06-ternary-seven-cycle.md)
7. [An atlas of 59 fractal-inspired cycle conjectures](chapters/07-atlas-of-29-conjectures.md)

### Part III · Formal results and open problems

8. [Ternary seven-cycle obstructions](chapters/ternary-obstructions.md)
9. [The Hilbert map and its exceptional trajectories](chapters/hilbert-survivors.md)
10. [What remains to be proved](chapters/10-what-remains-open.md)

### Appendices

- [A. Lean declarations and axiom dependencies](chapters/lean-evidence.md)
- [B. Sources and submissions](chapters/appendix-sources.md)
- [C. Earlier experimental maps](chapters/appendix-experimental.md)
- [D. Collatz Conjecture Challenge and pinned Lean files](chapters/appendix-ccc-evidence.md)
- [E. Left to Solve evidence update](chapters/appendix-left-to-solve-update.md)
- [F. Paper versions and archive records](chapters/appendix-paper-versions.md)

## Credit and scope

The book brings together the author's Collatz research and credits earlier mathematics in the text and references. The evidence update reconciles Collatz-related LemmaPilot and Left to Solve records with the author's linked SciLayer preprints as observed on December 12, 2026. OpenAI Codex assisted in research synthesis, drafting, and preparation of this edition. Proof status in the book follows the cited Lean and computation records.

The standard map is denoted $T$ and the shortcut map $S$ in the opening chapters. Some later chapters use their source's notation and define it at the point of use. The number of steps in a claim refers to the map specified in that claim.

## Render the reading edition

From this directory in GitHub Codespaces, use the pinned Markdown and MathML renderer versions.

```sh
npm install --no-save --no-package-lock markdown-it@14.1.0 markdown-it-texmath@1.0.0 katex@0.16.22
node render.cjs /tmp/collatz-and-the-shape-of-a-loop.html
```
