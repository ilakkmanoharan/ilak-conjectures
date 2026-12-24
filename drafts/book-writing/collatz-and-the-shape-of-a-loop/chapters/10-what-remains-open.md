# 10. What remains to be proved

The trajectory loop that started this investigation can be drawn with a handful of arrows. The difficult part is the set of arrows that lead into it. For the classical map, that distinction is the gap between the backward tree's exact rules and its unknown coverage. For each fractal-inspired map, it is the gap between a verified loop and an unproved statement about its basin.

## Hypotheses and conjectures in the proof record

The word *axiom* has two relevant meanings in conversations about this project. A mathematical axiom would be an assumption adopted without proof for subsequent deductions. Lean's `#print axioms` reports the transitive axioms of a particular proof term, including `propext` for propositional extensionality, `Classical.choice` for choice, and `Quot.sound` for equality in quotient types where applicable. Some closed finite checks print an empty list. Several finite 59-map certificates report compiler-generated `native_decide` dependencies. Appendix A records those dependencies, and Chapter 2 gives the formal geometric rank theorem with its descent premise as an explicit argument. Appendix D traces the precise source versions for the Collatz Conjecture Challenge listings.

| Open premise | Deduction or research obligation |
| --- | --- |
| Every orbit above 1 eventually decreases an independently specified nonnegative integer rank in a faithful geometric model | Classical convergence by least rank among orbits avoiding 1. A geometric construction must establish the decrease. |
| Every infinite branch of the classical first-descent sieve has unbounded least eligible representatives | Equivalent to classical first descent for every start above 1, hence to Collatz. |
| No non-eventually-periodic itinerary has a fixed positive seed that survives the exact prefix-residue, gap, and no-descent conditions | Equivalent to excluding divergent positive orbits. Competing positive cycles still require a proof. |
| Every seed on the remaining orbit-intersection classes has an intersection with a smaller positive 3-coprime start | Classical convergence via the verified conditional reduction. |
| Every remaining eligible input supplies the registered parity-count witness | The pertinent Left to Solve tail hypothesis closes. Finite windows, shared prefixes, and successful lifts concern the corresponding starts alone. |
| Every eligible residual tail satisfies the exact fixed-slack odd-density condition infinitely often | Equivalent to convergence on those tails. The Lean equivalence and finite cutoff table give a route from that condition to hitting 1. |
| The restricted ternary ceiling iteration terminates for each permissible fixed seed, with sufficient control of contraction gaps in mixed runs | Addresses the all-expanding obstruction and the mixed-run descent problem. The least-period-seven result concerns the designated loop. |
| No positive Hilbert fixed-seven itinerary survives indefinitely, and varying growth-run lengths also force descent or entry | Closes the outstanding pointwise branches of the Hilbert program. Akiyama's rational-base conjecture is cited prior work used as a conditional route for fixed-seven survivors. |
| For each of the 59 catalogue maps, every positive start enters its designated cycle | The individual conjectures remain open. A cycle containing 1 makes entry equivalent to eventually hitting 1. The 30 cycles omitting 1 give positive starts that never hit 1 under their own rules. |

## Can one seed realize every amplification record?

The wave discussion proposes inspecting a parity branch only at successive records of its cumulative slope. For a prefix $w$ of length $k$, write its shortcut update as $(3^{o(w)}n+B(w))/2^k$. The data at a record are the slope $G(w)=3^{o(w)}/2^k$, the rescaled offset $B(w)/3^{o(w)}$, and the least integer greater than 1 realizing $w$. The proposed representative-growth statement says that on every noneventually periodic word with unbounded $G(w)$, the least representatives at record depths tend to infinity. [Visualizing Collatz Waves](https://chatgpt.com/share/6b1de3ca-1754-83ea-9fb8-9722054e00f9)

Chapter 4's finite estimate implies that a divergent orbit generates unbounded slope records. Its own seed realizes every prefix, so its least representatives stay bounded. Conversely, a bounded subsequence of least representatives along arbitrarily deep records forces stabilization by the nested residue classes. The stabilized integer realizes the entire word. A repeated state would make the word eventually periodic, so this integer would have a divergent orbit. The representative-growth statement is therefore an equivalent way to ask for exclusion of divergence. A separate cycle argument is still needed for classical convergence.

## What an audit permits readers to claim

The 567-step classical endpoint says what happens to the named frontier start. The 15-block theorem certifies a minimum across one family of aligned prefixes. The ternary theorem certifies a least period. The four-seed Hilbert theorem constrains a common gap under a specified block assumption. Each result progresses the research by exposing a precise boundary. A proof term can establish a finite assertion, an implication, or an equivalence. Its provenance and dependencies attach to that assertion as declared, even when an unresolved assumption is particularly close to the original conjecture.

LemmaPilot's credit proposal applies that same precision to attribution. It asks that an intermediate result carry the author, the exact statement, a pinned source, the verification environment, and the checker record. A linked Left to Solve proposal records a question. A supporting PR records progress on that question. The merged finite H1 proof and its signed certificate apply to the exact target given in Appendix E. [LemmaPilot signed-credit proposal](https://ilakk-manoharan.vercel.app/projects/lemmapilot/lean-building-block-credit)

The open problems return to a question about one seed at a time. A loop answers where the orbit goes after its first visit. A descent certificate accounts for the steps of a start, or a class of starts, that eventually move toward the loop. A universal proof would account for the remaining seeds even when a finite prefix looks like a trajectory that could grow forever.
