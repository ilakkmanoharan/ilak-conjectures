# 1. The animation and the arithmetic

The path to this book began with a Collatz animation shared by [@GuillaumeAIinSF](https://x.com/GuillaumeAIinSF). The repeated branches suggested fractals. They also prompted a question about three-dimensional space: could some constraint of a geometric representation explain why the arithmetic seems to return to the same small loop? Those questions led Ilakkuvaselvi Manoharan to study the classical map, test several routes to descent, and develop a catalogue of 59 fractal-inspired maps with cycles of their own. The [LemmaPilot Collatz project](https://ilakk-manoharan.vercel.app/projects/lemmapilot/collatz-conjecture) records the progression from the animation to the papers and proof files.

## One rule, two clocks

For a positive integer $n$, the standard map $T$ uses $T(n)=n/2$ when $n$ is even and $T(n)=3n+1$ when $n$ is odd. An orbit is the sequence $n,T(n),T^2(n),\ldots$. Starting at 6 gives

$$6\longrightarrow3\longrightarrow10\longrightarrow5\longrightarrow16\longrightarrow8\longrightarrow4\longrightarrow2\longrightarrow1.$$

From 1 the orbit follows $1\to4\to2\to1$. The **Collatz conjecture** says every positive integer reaches 1. A common shortcut map $S$ retains the even step and bundles every odd update with its forced halving. Its odd rule is $(3n+1)/2$. The shortcut orbit from 6 is $6\to3\to5\to8\to4\to2\to1$, and its designated loop is $1\to2\to1$. The two conventions ask the same question about hitting 1. In a shortcut prefix of length $k$ with $a$ odd inputs, the corresponding standard prefix has length $k+a$. Every count in this book that uses a specific clock identifies the convention.

## The event-horizon image

When a trajectory enters a loop, its next state lies in the same loop. Iterating that edge rule proves that the trajectory remains there. This forward invariance is the part of the arithmetic that recalls a black hole's event horizon. The analogy arises from the one-way implication of entry. Gravity, geometric curvature, and spacetime play no role in the proof of invariance.

Let $F$ be a positive-integer map and $C$ a designated cycle. Its **basin** is the set of starts for which $F^k(n)\in C$ for some $k\ge0$. A cycle can be certified by substituting a short list of values. Showing its basin is all positive integers requires a statement about every start. A different positive cycle would defeat universal entry as surely as an orbit that escapes every finite set. These exhaust the possibilities for a counterexample: if a state repeats, determinism gives a cycle, and if states are all distinct, a given finite set can contain only finitely many of them.

The difference between entry and retention is visible in the catalogue. The Koch rule has a cycle through 3, 7, and 12. Verifying its three arrows proves retention and provides three starts whose orbits never hit 1. Universal entry into that loop is a separate, open claim about the Koch rule. The definition of $T$ gives the classical cycle just as directly, while its global basin remains unknown.

## What was known before this project

Jeffrey C. Lagarias surveys the history, finite residue methods, and generalized $3x+1$ maps. Riho Terras's stopping-time theorem gives density one for the set of positive integers with finite first descent. Daniel J. Bernstein and Lagarias describe the exact conjugacy between the shortcut map on the 2-adic integers and binary shift. These are part of the mathematical setting of the project. [Lagarias's survey](https://doi.org/10.1080/00029890.1985.11971528) · [Terras's stopping-time paper](https://doi.org/10.4064/aa-30-3-241-252) · [Bernstein and Lagarias's conjugacy paper](https://doi.org/10.4153/CJM-1996-060-X)

Bařina's 2025 paper reports exhaustive convergence verification below $2^{71}$. Tao's 2022 theorem says that for any function $f(n)$ tending to infinity, the minimum of the orbit is below $f(n)$ for logarithmically almost all starts. Logarithmic density weights a start by roughly its reciprocal in a long interval. An exceptional set of logarithmic density zero is compatible with that theorem, and its bound concerns the minimum attained rather than a visit to 1. [Bařina's verification paper](https://link.springer.com/article/10.1007/s11227-025-07337-0) · [Tao's theorem](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/almost-all-orbits-of-the-collatz-map-attain-almost-bounded-values/1008CC2DF91AF87F66D190C5E01C907F)

The project's own finite experiments answer different questions. The classical frontier experiment checked a specified interval above $2^{73}$. The catalogue audits checked the first million positive starts for each of the 59 generalized maps. Later chapters identify the integer rules, the records for those checks, and the exact statements verified in Lean.
