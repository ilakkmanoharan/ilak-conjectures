# 3. The parity fractal and the first-descent barrier

## A tree in which each new branch is one bit

Record the parity of each input to the shortcut map $S$, writing 0 for even and 1 for odd. The empty word admits all starts. After a prefix of length $j$, all starts in its class satisfy

$$S^j(n)=\frac{A_jn+B_j}{2^j},\qquad A_j=3^{a_j},$$

where $a_j$ counts the odd inputs. Initially $(A_0,B_0)=(1,0)$. Appending an even input leaves the numerator unchanged and doubles the denominator. Appending an odd input changes the numerator coefficients to $3A_j$ and $3B_j+2^j$. All offsets are nonnegative. On the class, adding $2^j$ to the start adds the odd value $A_j$ to the current state. The two lifts modulo $2^{j+1}$ therefore make opposite next parity choices. Induction gives a bijection between length-$j$ words and classes modulo $2^j$.

```text
all starts (mod 1)
├─ 0 (mod 2)  word 0
│  ├─ 0 (mod 4)  word 00
│  └─ 2 (mod 4)  word 01
└─ 1 (mod 2)  word 1
   ├─ 1 (mod 4)  word 10
   └─ 3 (mod 4)  word 11
```

Over the 2-adic integers, distance is $2^{-v_2(x-y)}$ for distinct $x,y$. A residue ball modulo $2^j$ has diameter $2^{-j}$. Each refinement halves the diameter and applies the same two-way split at the next scale. This is the exact fractal structure. It describes arithmetic proximity in a metric where divisibility by a high power of two makes points close. An increase of ordinary size is compatible with becoming 2-adically closer. An infinite branch specifies one 2-adic integer, and the shortcut map moves that branch's word forward by deleting its first bit. This is the classical parity conjugacy. [Bernstein and Lagarias](https://doi.org/10.4153/CJM-1996-060-X) · [The Collatz Parity Fractal and the First-Descent Barrier](https://sci-layer.vercel.app/articles/collatz-fractal-energy-first-descent)

## Keeping the affine offset

Fix a prefix through step $k$. At its $j$th step, descent is the exact inequality $(2^j-A_j)n>B_j$. If $A_j\ge2^j$, that step supplies no descent for a positive start. Otherwise, the survivors through that step satisfy $n\le\lfloor B_j/(2^j-A_j)\rfloor$. To survive through $k$, a start must satisfy the smallest of these upper bounds and belong to the prefix's residue class. An empty list of bounds gives no upper restriction. This procedure uses integer comparisons, including cases where equality marks a return.

For example, the two-bit word `10` means $n\equiv1\pmod4$ and has $S^2(n)=(3n+1)/4$. Each eligible start greater than 1 descends at step two. The word `110` gives $S^3(n)=(9n+5)/8$ and each of its first three prefix slopes exceeds 1. Its entire class survives those prefixes. A certificate for a deeper class may use any earlier descending prefix. The least eligible start in that deeper class suffices for the check, because the descent inequality, once true, holds for every larger start in the class.

Along a nested surviving chain, the least eligible starts at or above 2 are nondecreasing. If bounded, they eventually stabilize at $n$. From arbitrarily deep survival it follows that no iterate of that **same** $n$ is smaller. Conversely, a positive start greater than 1 that never descends lies in a surviving class at every depth, bounding the least representatives from above. The unresolved pointwise statement is that **the least eligible representatives of every infinite survivor branch tend to infinity**. It is equivalent to classical Collatz by first descent and induction.

The all-odd branch survives at every depth. Its canonical representatives are $2^k-1$, which are also the least eligible starts at depths $k\ge2$. Their 2-adic limit is $-1$, a fixed point of the extended shortcut rule. This infinite branch cannot correspond to an ordinary positive start. A different family shows why a bounded waiting window for the next residue jump fails. For every $m\ge1$, the start $2^{2m}-1$ is the least representative of a surviving class at each depth from $2m$ through $3m$. At step $2m$ its state is $3^{2m}-1$. At most $m$ additional steps can each shrink it by at most a factor of two, and $(3^{2m}-1)/2^m\ge 2^{2m}-1$. Lean checks that bound and the representative identity. [Backward-tree paper, sections 6–9](https://sci-layer.vercel.app/articles/backward-collatz-fractal-descent)

## Odd inputs, energy, and density

Ilakkuvaselvi Manoharan asked whether a Collatz trajectory resembles a wave that tapers. The ordinary orbit from 27 shows both parts of the analogy. Its first two local peaks are 82 and 124, and the largest value, 9,232, occurs at step 77. It first drops below 27 at step 96 and reaches 1 at step 111. Alternating growth and contraction are visible in the orbit, even during long stretches when the peaks rise. [Visualizing Collatz Waves, shared research discussion](https://chatgpt.com/share/6b1de3ca-1754-83ea-9fb8-9722054e00f9)

| Ordinary step | 0 | 1 | 2 | 3 | 76 | 77 | 78 | 96 | 111 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| State | 27 | 82 | 41 | 124 | 3,077 | 9,232 | 4,616 | 23 | 1 |

In base-two logarithmic height an ordinary halving lowers the height by exactly 1. An odd update raises it by $\log_2(3+1/n)$. The total change over an ordinary prefix of length $k$ is $\log_2(T^k(n)/n)$. The first prefix with negative change is the first descent below the starting value. The shortcut clock folds one halving into each odd update and gives the following arithmetic decomposition.

Write $n_j=S^j(n)$. The coordinate $\log n_j$ is a dimensionless way to track size. Its exact change over $k$ steps is

$$\log(n_k/n)=a_k\log 3-k\log 2+\sum_{\substack{0\le j<k\\ n_j\text{ odd}}}\log\left(1+\frac{1}{3n_j}\right).$$

If all states through time $k$ stay at least $n$, the left side is nonnegative and each odd step multiplies the current state by at most $(3+1/n)/2$. Thus $(3n+1)^{a_k}<2^k n^{a_k}$ forces an exit by time $k$. Conversely, suppose $S^h(n)=1$ with $n\ge2$. The first $h$ inputs have at most $h$ odd values, and the next $10h$ inputs have exactly $5h$ odd values by the shortcut cycle. Then $a_{11h}\le6h$ and $(7/2)^6<2^{11}$ guarantee the exit inequality by $11h$. This gives an exact criterion whose universal success is equivalent to convergence. The argument supplies a bound in terms of an existing hitting time. Proving a suitable prefix from the start alone remains open. [Backward-tree paper, section 10](https://sci-layer.vercel.app/articles/backward-collatz-fractal-descent)

If a positive orbit never repeats, it eventually leaves every finite initial interval. The additive logarithmic correction is then $o(k)$ because its summands tend to zero along that orbit. A nonrepeating orbit that stays at least its seed must therefore have lower limiting odd fraction at least $\log 2/\log 3$, about 0.631. A positive periodic orbit with $a>0$ odd inputs among its $p$ steps satisfies $(2^p-3^a)n=B_p>0$, which forces $a/p<\log 2/\log 3$. For a random residue at fixed depth, the bijection gives fair bits and negative mean log slope, $\tfrac12\log 3-\log 2<0$. That model measures a collection of starts at a fixed depth. A conclusion about every positive seed would need control of its particular infinite itinerary. [First-descent preprint](https://sci-layer.vercel.app/articles/collatz-fractal-energy-first-descent) · [Lean-verified 15-block study](https://sci-layer.vercel.app/articles/collatz-parity-fractals-lean-15-block-minimum)

## What the experiments count

All 999,999 starts from 2 through 1,000,000 in the first-descent experiment descended. The latest first descent was 176 shortcut steps at 626,331. The exact depth-24 residue sieve retained 286,581 of its 16,777,216 classes. In a follow-up scan through 5,000,000 the smallest start still alive at depths 183 through 223 was 1,126,015. Every start in that scan range had descended by depth 224. For the frontier and plateau batches in Chapter 2 and above, the odd-count test eventually fired for each tested start. These are separate measurements: a class can survive at a given depth even when some members of that class descend by that depth, and the observed first-descent time is a property of an individual start. [First-descent evidence](https://sci-layer.vercel.app/articles/collatz-fractal-energy-first-descent) · [Follow-up and simulation links](https://ilakk-manoharan.vercel.app/projects/lemmapilot/collatz-conjecture)

## Fifteen blocks, verified end to end

The four-block experiment restricts attention to the aligned five-step words shown below, with 1 denoting an odd input. Each word sends $n$ to $(81n+B)/32$ on its initial class.

| Word | Initial residue modulo 32 | Offset $B$ | Terminal residue modulo 81 |
| --- | ---: | ---: | ---: |
| `11110` | 15 | 65 | 40 |
| `11101` | 7 | 73 | 20 |
| `11011` | 27 | 85 | 71 |
| `10111` | 9 | 103 | 26 |

The initial residues permit a forward lift by one base-32 digit. The terminal residues distinguish the last word and permit reversing it by $n=(32y-B)/81$. Let $r$ be the canonical starting representative for $m$ blocks, let $y$ be its endpoint, and set $u=32/81$. Iteration bounds $u^m y-r$ between $(65/49)(1-u^m)$ and $(103/49)(1-u^m)$. Their difference is below 1. Since $r\le32^m-5$, the upper bound also gives $y<81^m$, so $y$ is the canonical terminal representative. Distinct canonical starts are integers at least one apart. Ordering these starts therefore orders their terminal residues in the same way. During the search the initial representative can only increase, so a node at or above the proposed cutoff rules out every extension below it.

At depth $m$ there are $4^m$ classes modulo $32^m$. For $X>1$, choose $m=\lceil\log_{32}X\rceil$. Each class then contributes at most one start up to $X$, so the number of such starts that stay in the family forever is at most $4X^{2/5}$. This counting bound still permits individual positive survivors. In a related construction, one can schedule pairs of permitted words using the cube-free Thue–Morse sequence and select the larger base-32 lift digit each time. At least one of the two digits is positive, so the representatives grow unboundedly. The constructed itineraries can have odd density $4/5$ and bounded repetition exponent. The construction picks the infinite branch, whereas a fixed positive seed determines its own. [Four-block study and prior work](https://sci-layer.vercel.app/articles/collatz-parity-fractals-lean-15-block-minimum)

The exact minimum for **fifteen consecutive aligned blocks from this family** is **53,348,784,896,091**. The proof builds 1,024 certificates after the five-block split, checks them in 64 Lean modules, aggregates their bounds, and verifies the witness. The depth-15 theorem is `exactMinimum`; the generator proposes certificates whose validity is checked by Lean. Fifteen blocks here means 75 shortcut steps and the prescribed choices occur at aligned boundaries. The all-depth exit question for this particular four-word family remains open. [Paper and finite search](https://sci-layer.vercel.app/articles/collatz-parity-fractals-lean-15-block-minimum) · [Lean checker and generated certificates](https://github.com/ilakkmanoharan/LemmaPilot-evidence/tree/main/activity/collatz-four-blocks)
