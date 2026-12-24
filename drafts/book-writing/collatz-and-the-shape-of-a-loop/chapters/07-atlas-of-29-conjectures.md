# 7. An atlas of 59 fractal-inspired cycle conjectures

The classical Collatz map suggests asking about a family of integer rules. Start with a fractal that repeats in a specified number of pieces, use that count to choose a modulus, and assign an integer-affine update to each residue. The assignment creates a new dynamical system with its own cycle and basin question. This expanded atlas keeps the numbering of the original 29 rules and adds 30 follow-up rules. The follow-ups use cell addresses, substitutions, geometric turns, or adjacency to determine the coefficients. All 59 universal cycle-entry claims are open. [Expanded preprint](https://sci-layer.vercel.app/articles/fifty-nine-fractal-cycle-entry-conjectures) · [All 59 exact rules as JSON](https://sci-layer.vercel.app/papers/fifty-nine-fractal-cycle-entry-conjectures/maps.json) · [Original catalogue](https://sci-layer.vercel.app/articles/twenty-nine-fractal-cycle-conjectures)

## Three questions about each loop

Let $C$ be the finite set of values in a designated cycle for a positive-integer map $T$. The order shown for $C$ certifies that each value maps to the next. If a trajectory hits $C$, every future iterate stays in $C$ and every member is visited repeatedly. This is the mathematical part of the event-horizon analogy that motivated the research. The basin consists of the positive integers that ever enter $C$. Whether that basin is the full domain is a separate question from closure of the loop.

The catalogue records three kinds of evidence.

- **Cycle identity.** Substitution checks every edge and the closing edge. As the listed values are distinct, the number displayed before closure is the least period.
- **Bounded-start entry.** The exact-integer Codespaces audits recorded first entry for each start from 1 through 1,000,000 under each rule, for a total of 59,000,000 map–start pairs. The first-entry time of a start is the number of transitions before it first reaches the cycle, with time zero allowed. The latest entry is the maximum first-entry time over the tested starts. The smallest start attaining that time is the witness.
- **Bounded-period exclusion.** Each underlying audit specifies its own period cutoff. It excludes competing positive cycles of least period at most that cutoff, including cycles whose values exceed the tested starting interval. When a designated cycle itself exceeds the cutoff, its existence still follows from direct substitution.

Twenty-nine designated cycles contain 1 and thirty omit it. For a cycle containing 1, eventual cycle entry is equivalent to eventually hitting 1. Every member of a cycle omitting 1 gives a counterexample to universal hitting of 1 for its own rule. A positive orbit avoiding the designated cycle either repeats and enters a competing cycle or has distinct iterates and eventually leaves every finite set. These are the two possibilities that universal entry must rule out. [Original 29 rules](https://github.com/ilakkmanoharan/SciLayer/blob/816e966da7b717c2c69f5c423a484e6ffef79aa1/content/articles/twenty-nine-fractal-cycle-conjectures/maps.json) · [Original orbit audit](https://github.com/ilakkmanoharan/SciLayer/blob/816e966da7b717c2c69f5c423a484e6ffef79aa1/content/articles/twenty-nine-fractal-cycle-conjectures/orbit-audit.json)

## Arithmetic shared by the maps

Write $n=mq+r$ with $0\le r<m$. Each rule uses arrays indexed from zero and computes

$$T(n)=a_r q+b_r=\frac{a_r n+c_r}{m},\qquad c_r=mb_r-ra_r.$$

Each row in this atlas has $a_r>0$, $b_0=0$, and $b_r>0$ for $r>0$. If $r=0$ and $n>0$, then $q\ge1$. Hence every update is a positive integer. This formula sits in the established theory of generalized Collatz maps. The new conjectures concern the particular coefficients and target cycles. [Matthews and Watts (1984)](https://doi.org/10.4064/aa-43-2-167-175) · [Lagarias, The 3x+1 Problem: An Overview](https://arxiv.org/abs/2111.02635)

**Affine return.** For a proposed length-$k$ word of residues, write the composed affine expression as $(An+B)/D$ with $D=m^k$. Starting with $(A,B,D)=(1,0,1)$, appending residue $r$ changes the triple to

$$(a_r A,\ a_r B+c_rD,\ mD).$$

A periodic point that follows the word solves $(D-A)n=B$. If $D\ne A$, the candidate is unique. Check that it is an integer greater than zero and that its orbit follows the word and returns to the start. If $D=A$ and $B\ne0$, the word has no fixed point. If $D=A$ and $B=0$, every input to the affine expression is fixed and the itinerary constraints determine which inputs actually realize it. Some catalogue maps have multipliers that share factors with the modulus, so a general period algorithm must handle the identity case.

**Itinerary constraints.** Let $(A_j,B_j,D_j)$ describe the first $j$ branches of a proposed word $(r_0,\ldots,r_{k-1})$. The $j$-th state is integral with residue $r_j$ exactly when

$$A_j n+B_j\equiv D_j r_j\pmod{mD_j}.$$

Taking all these congruences together characterizes the starting values realizing the word. Each congruence gives either an empty solution set or one class modulo a divisor of $mD_j$. The generalized Chinese remainder theorem gives their intersection. If every $a_r$ is a unit modulo $m$, each class at depth $k$ has $m$ lifts at depth $k+1$ with distinct next residues. The reason is that adding $m^k$ to the start changes the time-$k$ value by $A_k$, a unit modulo $m$. For nonunit multipliers some next residues can repeat or fail to occur, and the congruence test still applies.

**First descent.** Universal entry into $C$ is equivalent to the requirement that every $n\notin C$ has an iterate in $C$ or an iterate strictly below $n$. If all starts enter the cycle, the requirement holds by entry. Conversely, suppose that some orbit avoids $C$ and choose the least starting value with that property. Its later orbit still avoids $C$, so by the requirement it has a smaller iterate that also avoids $C$. This contradicts minimality. Along a word, the exact numerical descent test is $(A-D)n+B<0$. The affine data needed for the cycle equation also govern descent. [Consolidated preprint, Sections 2–3](https://sci-layer.vercel.app/articles/twenty-nine-fractal-cycle-conjectures)

### Worked example with the Hilbert-curve rule

For map No. 13, the residue-1 branch is $T(n)=5(n-1)/4+3$. In the coordinate $x=n+7$, the same branch gives $x'=5x/4$ whenever $4$ divides $x$. Write $x=4^ku$ with $4\nmid u$. After its first $k$ expanding updates, the shifted value is $y=5^ku$. Let $s=u\bmod4$, so $y\equiv s\pmod4$. If $s=3$, then $n=y-7$ is divisible by 4 and the next step divides it by 4. If $s=1$ or $2$, the next ordinary value is $y-4-s$, which is divisible by 4, and the following step divides it by 4. In both cases the shifted value at the end of this block is

$$x'=\frac{5^ku+24-s}{4}.$$

This reduces the length of an initial expanding segment and the next division to one exact block calculation. Starts $n=4^k-7$ with $k\ge2$ give exactly $k$ expanding updates before that branch changes. The universal problem asks for a descent or entry argument across such blocks. [Hilbert-curve proposal #242558](https://github.com/lefttosolve2/open-math-agents/pull/242558)

## Finite results for the original 29 rules

The period cutoff reports the original short-cycle audit. The last two columns come from the consolidated bounded-start audit. The exact branch coefficients and full ordered cycles follow the table. [Published audit JSON](https://github.com/ilakkmanoharan/SciLayer/blob/816e966da7b717c2c69f5c423a484e6ffef79aa1/content/articles/twenty-nine-fractal-cycle-conjectures/orbit-audit.json)

| No. | Map | Modulus | Least period | Contains 1 | Period cutoff | Latest entry (steps) | Smallest witness |
| ---: | --- | ---: | ---: | :---: | ---: | ---: | ---: |
| 1 | Ternary seven-cycle | 3 | 7 | No | 12 | 278 | 919,758 |
| 2 | Sierpiński triangle | 3 | 3 | No | 6 | 47 | 610,165 |
| 3 | Koch curve | 4 | 3 | No | 6 | 120 | 912,634 |
| 4 | Cantor dust | 4 | 9 | Yes | 6 | 66 | 633,755 |
| 5 | Vicsek fractal | 5 | 13 | Yes | 6 | 159 | 982,716 |
| 6 | Hexaflake | 7 | 5 | Yes | 6 | 64 | 960,453 |
| 7 | Sierpiński carpet | 8 | 5 | Yes | 6 | 39 | 698,204 |
| 8 | Three-of-four Cantor product | 9 | 10 | No | 6 | 75 | 956,383 |
| 9 | Pentaflake | 6 | 5 | Yes | 4 | 48 | 632,822 |
| 10 | Gosper curve | 7 | 7 | No | 4 | 50 | 381,128 |
| 11 | Menger sponge | 20 | 6 | No | 4 | 60 | 829,163 |
| 12 | Terdragon | 3 | 4 | Yes | 6 | 58 | 949,669 |
| 13 | Hilbert curve | 4 | 3 | Yes | 6 | 40 | 397,305 |
| 14 | Sierpiński pentagon | 5 | 3 | No | 6 | 52 | 706,836 |
| 15 | Sierpiński hexagon | 6 | 11 | No | 6 | 38 | 667,701 |
| 16 | Minkowski sausage | 8 | 8 | Yes | 6 | 29 | 433,703 |
| 17 | Two-by-five Cantor product | 10 | 3 | No | 6 | 38 | 865,378 |
| 18 | Three-by-four Cantor product | 12 | 8 | Yes | 6 | 25 | 860,116 |
| 19 | Four-by-five Cantor product | 20 | 5 | No | 6 | 44 | 756,435 |
| 20 | Eleven-of-thirteen Cantor set | 11 | 5 | No | 6 | 46 | 952,412 |
| 21 | Thirteen-of-fifteen Cantor set | 13 | 10 | Yes | 6 | 26 | 909,603 |
| 22 | Three-by-five Cantor product | 15 | 5 | Yes | 6 | 42 | 582,879 |
| 23 | Four-by-four Cantor product | 16 | 3 | No | 6 | 36 | 887,006 |
| 24 | Quadratic Koch | 5 | 6 | Yes | 10 | 50 | 715,111 |
| 25 | Revised Peano | 9 | 7 | No | 8 | 45 | 713,463 |
| 26 | Revised Sierpiński arrowhead | 3 | 3 | Yes | 16 | 57 | 933,178 |
| 27 | 17-of-35 Cantor | 17 | 9 | No | 6 | 35 | 985,695 |
| 28 | 19-of-39 Cantor | 19 | 12 | Yes | 6 | 28 | 655,083 |
| 29 | 23-of-47 Cantor | 23 | 9 | Yes | 5 | 38 | 813,975 |

## Early ternary, curve, and product maps

The ternary example in Chapter 6 was followed by seven maps motivated by different ways of subdividing self-similar sets. The two modulus-4 maps illustrate how a shared refinement can produce different periods. [Seven Fractal-Inspired Collatz Maps](https://sci-layer.vercel.app/articles/seven-fractal-inspired-collatz-maps) · [Eight-map survey](https://sci-layer.vercel.app/articles/collatz-research-survey-and-eight-cycle-conjectures) · [Seven-map Zenodo record](https://doi.org/10.5281/zenodo.25025064)

### 1. Ternary seven-cycle

For $n=3q+r$, the rule is $T_{1}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 4, 4)
b = (0, 4, 3)
```

**Designated cycle (least period 7)**

4 → 8 → 11 → 15 → 5 → 7 → 12 → 4

**Conjecture 1.** Every positive start eventually enters this cycle. [Left to Solve proposal #241198](https://github.com/lefttosolve2/open-math-agents/pull/241198)

### 2. Sierpiński triangle

For $n=3q+r$, the rule is $T_{2}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 4, 1)
b = (0, 4, 3)
```

**Designated cycle (least period 3)**

4 → 8 → 5 → 4

**Conjecture 2.** Every positive start eventually enters this cycle. [Left to Solve proposal #241598](https://github.com/lefttosolve2/open-math-agents/pull/241598)

### 3. Koch curve

For $n=4q+r$, the rule is $T_{3}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 1, 7, 5)
b = (0, 3, 4, 7)
```

**Designated cycle (least period 3)**

3 → 7 → 12 → 3

**Conjecture 3.** Every positive start eventually enters this cycle. [Left to Solve proposal #241599](https://github.com/lefttosolve2/open-math-agents/pull/241599)

### 4. Cantor dust

For $n=4q+r$, the rule is $T_{4}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 1, 5, 5)
b = (0, 2, 6, 8)
```

**Designated cycle (least period 9)**

1 → 2 → 6 → 11 → 18 → 26 → 36 → 9 → 4 → 1

**Conjecture 4.** Every positive start eventually enters this cycle. [Left to Solve proposal #241600](https://github.com/lefttosolve2/open-math-agents/pull/241600)

### 5. Vicsek fractal

For $n=5q+r$, the rule is $T_{5}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 7, 8, 9, 1)
b = (0, 6, 9, 8, 5)
```

**Designated cycle (least period 13)**

1 → 6 → 13 → 26 → 41 → 62 → 105 → 21 → 34 → 11 → 20 → 4 → 5 → 1

**Conjecture 5.** Every positive start eventually enters this cycle. [Left to Solve proposal #241601](https://github.com/lefttosolve2/open-math-agents/pull/241601)

### 6. Hexaflake

For $n=7q+r$, the rule is $T_{6}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 11, 1, 2, 8, 8, 5)
b = (0, 2, 6, 5, 12, 6, 9)
```

**Designated cycle (least period 5)**

1 → 2 → 6 → 9 → 7 → 1

**Conjecture 6.** Every positive start eventually enters this cycle. [Left to Solve proposal #241603](https://github.com/lefttosolve2/open-math-agents/pull/241603)

### 7. Sierpiński carpet

For $n=8q+r$, the rule is $T_{7}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 3, 1, 1, 11, 9, 5, 5)
b = (0, 7, 5, 7, 6, 6, 8, 5)
```

**Designated cycle (least period 5)**

1 → 7 → 5 → 6 → 8 → 1

**Conjecture 7.** Every positive start eventually enters this cycle. [Left to Solve proposal #241604](https://github.com/lefttosolve2/open-math-agents/pull/241604)

### 8. Three-of-four Cantor product

For $n=9q+r$, the rule is $T_{8}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 2, 17, 2, 7, 10, 11, 16, 1)
b = (0, 3, 5, 6, 9, 7, 13, 14, 5)
```

**Designated cycle (least period 10)**

5 → 7 → 14 → 17 → 6 → 13 → 16 → 30 → 12 → 8 → 5

**Conjecture 8.** Every positive start eventually enters this cycle. [Left to Solve proposal #241606](https://github.com/lefttosolve2/open-math-agents/pull/241606)

## Pentaflake, Gosper curve, and Menger sponge

These three constructions suggest six, seven, and twenty branches. They have cycle lengths five, seven, and six. The original period audit went through length four for each rule. [Three Fractal-Inspired Collatz Maps](https://sci-layer.vercel.app/articles/three-fractal-inspired-collatz-maps) · [Zenodo record](https://doi.org/10.5281/zenodo.25027285)

### 9. Pentaflake

For $n=6q+r$, the rule is $T_{9}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 4, 7, 2, 3, 7)
b = (0, 16, 5, 8, 3, 10)
```

**Designated cycle (least period 5)**

1 → 16 → 9 → 10 → 6 → 1

**Conjecture 9.** Every positive start eventually enters this cycle. [Left to Solve proposal #241983](https://github.com/lefttosolve2/open-math-agents/pull/241983)

### 10. Gosper curve

For $n=7q+r$, the rule is $T_{10}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 2, 2, 1, 10, 5, 13)
b = (0, 15, 15, 14, 19, 12, 1)
```

**Designated cycle (least period 7)**

2 → 15 → 19 → 22 → 21 → 3 → 14 → 2

**Conjecture 10.** Every positive start eventually enters this cycle. [Left to Solve proposal #241984](https://github.com/lefttosolve2/open-math-agents/pull/241984)

### 11. Menger sponge

For $n=20q+r$, the rule is $T_{11}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 9, 31, 13, 32, 39, 6, 13, 7, 23, 1, 6, 16, 7, 39, 15, 3, 8, 7, 15)
b = (0, 18, 14, 8, 26, 33, 54, 53, 43, 10, 52, 13, 6, 58, 8, 46, 48, 37, 25, 21)
```

**Designated cycle (least period 6)**

46 → 66 → 72 → 54 → 86 → 78 → 46

**Conjecture 11.** Every positive start eventually enters this cycle. [Left to Solve proposal #241985](https://github.com/lefttosolve2/open-math-agents/pull/241985)

## Twelve further maps

Six of the twelve cycles include 1. For the other six, each displayed cycle supplies a positive start that never hits 1. This group contains examples with nonunit multipliers, including the Hilbert map used in the worked example above. [Twelve Fractal-Inspired Collatz-Type Maps](https://doi.org/10.5281/zenodo.25028717)

### 12. Terdragon

For $n=3q+r$, the rule is $T_{12}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 4, 3)
b = (0, 6, 3)
```

**Designated cycle (least period 4)**

1 → 6 → 2 → 3 → 1

**Conjecture 12.** Every positive start eventually enters this cycle. [Left to Solve proposal #242554](https://github.com/lefttosolve2/open-math-agents/pull/242554)

### 13. Hilbert curve

For $n=4q+r$, the rule is $T_{13}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 5, 4, 4)
b = (0, 3, 4, 4)
```

**Designated cycle (least period 3)**

1 → 3 → 4 → 1

**Conjecture 13.** Every positive start eventually enters this cycle. [Left to Solve proposal #242558](https://github.com/lefttosolve2/open-math-agents/pull/242558)

### 14. Sierpiński pentagon

For $n=5q+r$, the rule is $T_{14}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 9, 3, 3, 1)
b = (0, 8, 7, 4, 9)
```

**Designated cycle (least period 3)**

2 → 7 → 10 → 2

**Conjecture 14.** Every positive start eventually enters this cycle. [Left to Solve proposal #242559](https://github.com/lefttosolve2/open-math-agents/pull/242559)

### 15. Sierpiński hexagon

For $n=6q+r$, the rule is $T_{15}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 4, 2, 11, 1, 6)
b = (0, 8, 9, 4, 6, 1)
```

**Designated cycle (least period 11)**

2 → 9 → 15 → 26 → 17 → 13 → 16 → 8 → 11 → 7 → 12 → 2

**Conjecture 15.** Every positive start eventually enters this cycle. [Left to Solve proposal #242562](https://github.com/lefttosolve2/open-math-agents/pull/242562)

### 16. Minkowski sausage

For $n=8q+r$, the rule is $T_{16}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 2, 1, 8, 1, 4, 3, 15)
b = (0, 4, 15, 2, 3, 10, 2, 3)
```

**Designated cycle (least period 8)**

1 → 4 → 3 → 2 → 15 → 18 → 17 → 8 → 1

**Conjecture 16.** Every positive start eventually enters this cycle. [Left to Solve proposal #242564](https://github.com/lefttosolve2/open-math-agents/pull/242564)

### 17. Two-by-five Cantor product

For $n=10q+r$, the rule is $T_{17}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 13, 10, 8, 4, 1, 6, 4, 8, 1)
b = (0, 17, 16, 1, 20, 9, 17, 12, 11, 14)
```

**Designated cycle (least period 3)**

16 → 23 → 17 → 16

**Conjecture 17.** Every positive start eventually enters this cycle. [Left to Solve proposal #242568](https://github.com/lefttosolve2/open-math-agents/pull/242568)

### 18. Three-by-four Cantor product

For $n=12q+r$, the rule is $T_{18}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 1, 8, 12, 17, 5, 4, 3, 10, 5, 1, 5)
b = (0, 9, 1, 1, 8, 16, 3, 5, 17, 8, 3, 1)
```

**Designated cycle (least period 8)**

1 → 9 → 8 → 17 → 21 → 13 → 10 → 3 → 1

**Conjecture 18.** Every positive start eventually enters this cycle. [Left to Solve proposal #242570](https://github.com/lefttosolve2/open-math-agents/pull/242570)

### 19. Four-by-five Cantor product

For $n=20q+r$, the rule is $T_{19}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 8, 14, 10, 23, 1, 9, 3, 13, 6, 1, 12, 20, 15, 9, 13, 5, 5, 6, 17)
b = (0, 16, 33, 11, 36, 14, 7, 39, 26, 14, 17, 32, 4, 9, 31, 38, 35, 14, 23, 15)
```

**Designated cycle (least period 5)**

16 → 35 → 51 → 56 → 45 → 16

**Conjecture 19.** Every positive start eventually enters this cycle. [Left to Solve proposal #242571](https://github.com/lefttosolve2/open-math-agents/pull/242571)

### 20. Eleven-of-thirteen Cantor set

For $n=11q+r$, the rule is $T_{20}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 11, 5, 12, 7, 1, 2, 3, 9, 4, 11)
b = (0, 22, 17, 15, 17, 3, 7, 20, 1, 14, 8)
```

**Designated cycle (least period 5)**

3 → 15 → 24 → 27 → 5 → 3

**Conjecture 20.** Every positive start eventually enters this cycle. [Left to Solve proposal #242572](https://github.com/lefttosolve2/open-math-agents/pull/242572)

### 21. Thirteen-of-fifteen Cantor set

For $n=13q+r$, the rule is $T_{21}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 8, 2, 6, 2, 8, 16, 5, 1, 6, 1, 7, 6)
b = (0, 15, 19, 6, 17, 1, 23, 13, 1, 13, 4, 18, 6)
```

**Designated cycle (least period 10)**

1 → 15 → 21 → 2 → 19 → 39 → 3 → 6 → 23 → 5 → 1

**Conjecture 21.** Every positive start eventually enters this cycle. [Left to Solve proposal #242573](https://github.com/lefttosolve2/open-math-agents/pull/242573)

### 22. Three-by-five Cantor product

For $n=15q+r$, the rule is $T_{22}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 4, 5, 5, 14, 3, 11, 29, 5, 12, 3, 3, 11, 6, 7)
b = (0, 11, 11, 25, 2, 19, 12, 19, 9, 1, 12, 17, 13, 7, 26)
```

**Designated cycle (least period 5)**

1 → 11 → 17 → 16 → 15 → 1

**Conjecture 22.** Every positive start eventually enters this cycle. [Left to Solve proposal #242578](https://github.com/lefttosolve2/open-math-agents/pull/242578)

### 23. Four-by-four Cantor product

For $n=16q+r$, the rule is $T_{23}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 5, 6, 2, 10, 5, 3, 23, 3, 7, 3, 16, 1, 2, 13, 10)
b = (0, 19, 10, 18, 21, 3, 21, 6, 4, 29, 16, 1, 28, 1, 5, 7)
```

**Designated cycle (least period 3)**

4 → 21 → 8 → 4

**Conjecture 23.** Every positive start eventually enters this cycle. [Left to Solve proposal #242580](https://github.com/lefttosolve2/open-math-agents/pull/242580)

## Quadratic Koch and two revised rules

The word *revised* identifies the exact version used in the revised Peano and revised Sierpiński arrowhead proposals. The coefficients and proposal URLs specify the three rules. [Quadratic Koch](https://sci-layer.vercel.app/articles/quadratic-koch-cycle-entry) · [Revised Peano](https://sci-layer.vercel.app/articles/revised-peano-cycle-entry) · [Revised Sierpiński arrowhead proposal](https://github.com/lefttosolve2/open-math-agents/pull/248223)

### 24. Quadratic Koch

For $n=5q+r$, the rule is $T_{24}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 7, 3, 2, 4)
b = (0, 7, 9, 5, 1)
```

**Designated cycle (least period 6)**

1 → 7 → 12 → 15 → 3 → 5 → 1

**Conjecture 24.** Every positive start eventually enters this cycle. [Left to Solve proposal #248191](https://github.com/lefttosolve2/open-math-agents/pull/248191)

### 25. Revised Peano

For $n=9q+r$, the rule is $T_{25}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 11, 5, 4, 7, 2, 8, 5, 4)
b = (0, 11, 13, 9, 3, 3, 2, 6, 7)
```

**Designated cycle (least period 7)**

2 → 13 → 10 → 22 → 17 → 11 → 18 → 2

**Conjecture 25.** Every positive start eventually enters this cycle. [Left to Solve proposal #248192](https://github.com/lefttosolve2/open-math-agents/pull/248192)

### 26. Revised Sierpiński arrowhead

For $n=3q+r$, the rule is $T_{26}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 4, 1)
b = (0, 9, 1)
```

**Designated cycle (least period 3)**

1 → 9 → 3 → 1

**Conjecture 26.** Every positive start eventually enters this cycle. [Left to Solve proposal #248223](https://github.com/lefttosolve2/open-math-agents/pull/248223)

## Three higher-modulus Cantor rules

The three names count the retained pieces in their respective Cantor constructions. The maps use moduli 17, 19, and 23. [17-of-35 Cantor](https://sci-layer.vercel.app/articles/17-of-35-cantor-cycle-entry) · [19-of-39 Cantor](https://sci-layer.vercel.app/articles/19-of-39-cantor-cycle-entry) · [23-of-47 Cantor](https://sci-layer.vercel.app/articles/23-of-47-cantor-cycle-entry)

### 27. 17-of-35 Cantor

For $n=17q+r$, the rule is $T_{27}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 21, 4, 15, 12, 7, 8, 8, 2, 4, 4, 7, 3, 15, 7, 14, 5)
b = (0, 16, 14, 34, 28, 2, 19, 6, 5, 33, 28, 14, 7, 4, 28, 3, 11)
```

**Designated cycle (least period 9)**

18 → 37 → 64 → 49 → 31 → 35 → 58 → 30 → 19 → 18

**Conjecture 27.** Every positive start eventually enters this cycle. [Left to Solve proposal #248273](https://github.com/lefttosolve2/open-math-agents/pull/248273)

### 28. 19-of-39 Cantor

For $n=19q+r$, the rule is $T_{28}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 22, 3, 3, 5, 9, 2, 16, 13, 4, 13, 2, 2, 4, 16, 5, 2, 8, 5)
b = (0, 12, 7, 37, 6, 30, 13, 18, 5, 27, 23, 19, 20, 21, 13, 17, 2, 26, 3)
```

**Designated cycle (least period 12)**

1 → 12 → 20 → 34 → 22 → 40 → 13 → 21 → 10 → 23 → 11 → 19 → 1

**Conjecture 28.** Every positive start eventually enters this cycle. [Left to Solve proposal #248275](https://github.com/lefttosolve2/open-math-agents/pull/248275)

### 29. 23-of-47 Cantor

For $n=23q+r$, the rule is $T_{29}(n)=a_rq+b_r$. The arrays start at residue 0.

```text
a = (1, 26, 18, 14, 15, 21, 15, 2, 14, 4, 12, 18, 12, 18, 7, 10, 10, 4, 18, 14, 8, 2, 2)
b = (0, 24, 16, 14, 39, 10, 10, 17, 25, 17, 24, 24, 42, 37, 17, 8, 3, 19, 26, 23, 9, 8, 12)
```

**Designated cycle (least period 9)**

1 → 24 → 50 → 69 → 3 → 14 → 17 → 19 → 23 → 1

**Conjecture 29.** Every positive start eventually enters this cycle. [Left to Solve proposal #248283](https://github.com/lefttosolve2/open-math-agents/pull/248283)

## Thirty follow-up rules

For each of entries 30 through 59, the conjecture is that every positive start eventually reaches the named cycle. Two families contribute nine individually specified rules apiece, one for each integer parameter $d$ from 2 through 10. Twelve rules use explicit coefficient arrays. The formulas for the families determine every coefficient and cycle state, including the cases where the arrays are too long to print conveniently. Appendix C preserves the six earlier experimental rules separately.

### Twelve rules with explicit arrays

In each row use $T(mq+r)=a_rq+b_r$ with zero-based array indices. Each arrow list includes the closing state.

| No. | Rule | $m$ | $a$ | $b$ | Designated cycle |
| ---: | --- | ---: | --- | --- | --- |
| 30 | Hilbert octant | 8 | (1, 9, 8, 8, 8, 8, 8, 8) | (0, 3, 8, 8, 8, 8, 8, 8) | 1 → 3 → 8 → 1 |
| 31 | Vicsek corners and center | 9 | (10, 1, 10, 1, 10, 1, 10, 1, 10) | (0, 2, 4, 2, 6, 4, 8, 4, 10) | 2 → 4 → 6 → 8 → 10 → 3 → 2 |
| 32 | Ternary Cantor endpoints | 3 | (4, 1, 4) | (0, 2, 3) | 3 → 4 → 3 |
| 33 | Binary Sierpiński triangle | 4 | (1, 1, 1, 5) | (0, 2, 3, 4) | 1 → 2 → 3 → 4 → 1 |
| 52 | Bedford–McMullen carpet | 6 | (7, 7, 7, 1, 7, 1) | (0, 2, 3, 1, 5, 1) | 1 → 2 → 3 → 1 |
| 53 | Pascal cells modulo 3 | 9 | (10, 1, 1, 10, 10, 1, 10, 19, 10) | (0, 3, 3, 4, 5, 3, 7, 15, 9) | 3 → 4 → 5 → 3 |
| 54 | Fibonacci-word curve | 13 | (1, 14, 1, 1, 14, 1, 14, 1, 1, 14, 1, 1, 14) | (0, 2, 1, 1, 5, 1, 7, 1, 1, 10, 1, 1, 13) | 1 → 2 → 1 |
| 55 | Paperfolding dragon | 16 | (1, 17, 17, 1, 17, 17, 1, 1, 17, 17, 17, 1, 1, 17, 1, 1) | (0, 2, 3, 8, 5, 6, 8, 8, 9, 10, 11, 8, 8, 14, 8, 8) | 8 → 9 → 10 → 11 → 8 |
| 56 | Vicsek cross adjacency | 5 | (3, 3, 9, 3, 3) | (0, 2, 4, 2, 3) | 2 → 4 → 3 → 2 |
| 57 | Tribonacci–Rauzy substitution | 7 | (1, 8, 1, 15, 1, 8, 1) | (0, 2, 3, 7, 3, 6, 3) | 1 → 2 → 3 → 7 → 1 |
| 58 | Sierpiński tetrahedron omitted corners | 8 | (1, 1, 1, 9, 1, 9, 9, 17) | (0, 3, 3, 4, 3, 6, 7, 15) | 3 → 4 → 3 |
| 59 | Koch turns at two scales | 16 | (1, 1, 17, 1, 1, 1, 17, 1, 33, 1, 17, 1, 1, 1, 17, 1) | (0, 8, 3, 8, 8, 8, 7, 8, 17, 8, 11, 8, 8, 8, 15, 8) | 8 → 17 → 9 → 8 |

### Deleted-cell family, entries 34–42

For $d=2,\ldots,10$, set $m=3^d$, $h=(m-1)/2$, and let $H_d$ contain the residues whose padded $d$-digit ternary address has at least two digits equal to 1. Use $T(mq)=q$, $T(mq+r)=(m+1)q+r+1$ when $r\in H_d$, and $T(mq+r)=q+h$ otherwise for $r>0$. Entry number $d+32$ has the ordered cycle consisting of every integer from $h$ through $5\cdot3^{d-2}$, followed by the closing edge to $h$. The period is $(3^{d-2}+3)/2$. The $d=2$ and $d=3$ address masks correspond to deleted cells of the Sierpiński carpet and Menger sponge constructions. In the arithmetic rule, those deleted addresses are precisely the expanding branches.

The center $h$ is written as $11\ldots1$ in ternary. Starting there, the rule adds 1 at every cycle state before the first address with fewer than two middle digits. That address is the ternary number $12\,00\ldots0$. It triggers a return to $h$. At depth $k$, exactly $(3^d-2^d-d2^{d-1})^k$ residue classes modulo $m^k$ have an all-expanding prefix of length $k$. The expression counts the expanding residue choices for each step, using the unique refinement of a residue word when the multipliers are units.

### Thue–Morse family, entries 43–51

For $d=2,\ldots,10$, set $m=2^d$ and let $t(r)$ be the parity of the binary digit sum of $r$. Use $T(mq)=q$, $T(mq+r)=(m+1)q+r+1$ when $t(r)=1$, and $T(mq+r)=q+1$ otherwise for $r>0$. Entry number $d+41$ always has cycle $1\to2\to3\to1$. Doubling the modulus appends a copy of the expansion mask with every bit reversed. The map $T(n)+m-1=(m+1)(n+m-1)/m$ on residue 1 gives a seed $m^k-(m-1)$ with at least $k$ consecutive growing steps there. [Allouche and Shallit on Thue–Morse](https://cs.uwaterloo.ca/~shallit/Papers/ubiq15.pdf)

### What the new rules expose

**Hilbert octants.** In entry 30, write $n+15=8^ku$ with $8\nmid u$ and put $s=u\bmod8$. The first $k$ growth steps multiply the shifted value by $(9/8)^k$. The following division, preceded by rounding up to a multiple of 8 when $s<7$, returns the shifted value $(9^ku+112-s)/8$. For a start outside the designated cycle, this is strictly below $n+15$ whenever $k\le17$. Strong induction gives cycle entry for every positive $n<8^{18}-15$. At the first omitted seed $8^{18}-15$, the block is expanding, although exact computation records entry after 55 steps. The cutoff describes the reach of the single-block argument. [Haverkort on Hilbert curves](https://arxiv.org/abs/1610.00155)

**Ternary Cantor endpoints.** The branches on residues 0 and 2 in entry 32 are both $n\mapsto\lceil4n/3\rceil$. The question of whether a positive orbit can remain indefinitely on these two residues is the restricted $4/3$ problem of Dubickas and Mossinghoff. Entry 32 adds the contracting branch $T(3q+1)=q+2$ and asks that every positive start reach $3\to4\to3$. Universal cycle entry would imply termination of every restricted growing run because the designated cycle includes a contracting step. [Dubickas and Mossinghoff](https://doi.org/10.1090/S0025-5718-09-02211-X)

**Cells, words, and turns.** Entry 52 applies the larger slope on four retained addresses of a $2\times3$ carpet. Entry 53 uses $a_r=1+9p_r$ where $p_r$ is the residue modulo 3 of the Pascal entry at the address $r=3i+j$. Entries 54 and 55 take expansion masks from a Fibonacci word and paperfolding turns. Entry 56 weights a cell by the number of its neighbors in a Vicsek cross. Entry 57 gives the two nonzero letters of the Tribonacci word $0102010$ different expanding multipliers. Entry 58 gives weight to omitted binary corners of a tetrahedron. Entry 59 distinguishes the original sharp turn at junction 8 from newer sharp turns at junctions 2, 6, 10, and 14. [Bedford–McMullen carpets](https://arxiv.org/abs/2008.10555) · [Fibonacci word fractal](https://arxiv.org/abs/1212.1368) · [Paperfolding sequence](https://oeis.org/A014577) · [Rauzy substitution](https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.223/) · [Koch construction](https://mathworld.wolfram.com/KochSnowflake.html)

For entry 56, a run of one or more center steps followed by its first contracting step always ends above its starting value. In the shifted coordinate $x=2n+1$ the expanding branch multiplies by $9/5$, while a contracting branch has shifted multiplicative factor $3/5$ and positive additive term. Even one center step followed by contraction has slope $27/25$. A proof using first descent from a center residue therefore has to follow the orbit past that first contracting step.

### Finite results for entries 30–59

Every row records entry from each start through 1,000,000. The exclusion column gives the largest checked ordinary period through which no competing positive cycle was found. The Hilbert-octant exclusion uses the analytic block threshold, with 2,000 blocks also covering all ordinary periods through 2,000.

| No. | Rule | $m$ | Least period | Contains 1 | Exclusion cutoff | Latest entry | Smallest witness |
| ---: | --- | ---: | ---: | :---: | ---: | ---: | ---: |
| 30 | Hilbert octant | 8 | 3 | Yes | 2,000 | 25 | 692,569 |
| 31 | Vicsek corners and center | 9 | 6 | No | 1,048 | 43 | 343,131 |
| 32 | Ternary Cantor endpoints | 3 | 2 | No | 664 | 280 | 732,633 |
| 33 | Binary Sierpiński triangle | 4 | 4 | Yes | 1,492 | 28 | 335,535 |
| 34 | Deleted cells, $d=2$ | 9 | 2 | No | 1,048 | 15 | 216,508 |
| 35 | Deleted cells, $d=3$ | 27 | 3 | No | 732 | 17 | 776,536 |
| 36 | Deleted cells, $d=4$ | 81 | 6 | No | 358 | 26 | 397,643 |
| 37 | Deleted cells, $d=5$ | 243 | 15 | No | 1,331 | 49 | 48,613 |
| 38 | Deleted cells, $d=6$ | 729 | 42 | No | 2,000 | 137 | 438,001 |
| 39 | Deleted cells, $d=7$ | 2,187 | 123 | No | 2,000 | 365 | 2,917 |
| 40 | Deleted cells, $d=8$ | 6,561 | 366 | No | 2,000 | 1,094 | 8,749 |
| 41 | Deleted cells, $d=9$ | 19,683 | 1,095 | No | 2,000 | 3,281 | 26,245 |
| 42 | Deleted cells, $d=10$ | 59,049 | 3,282 | No | 2,000 | 9,842 | 78,733 |
| 43 | Thue–Morse, $d=2$ | 4 | 3 | Yes | 1,492 | 66 | 880,446 |
| 44 | Thue–Morse, $d=3$ | 8 | 3 | Yes | 1,566 | 43 | 408,178 |
| 45 | Thue–Morse, $d=4$ | 16 | 3 | Yes | 700 | 36 | 572,408 |
| 46 | Thue–Morse, $d=5$ | 32 | 3 | Yes | 908 | 34 | 530,605 |
| 47 | Thue–Morse, $d=6$ | 64 | 3 | Yes | 2,000 | 29 | 791,843 |
| 48 | Thue–Morse, $d=7$ | 128 | 3 | Yes | 2,000 | 28 | 156,861 |
| 49 | Thue–Morse, $d=8$ | 256 | 3 | Yes | 1,422 | 29 | 186,052 |
| 50 | Thue–Morse, $d=9$ | 512 | 3 | Yes | 2,000 | 35 | 764,941 |
| 51 | Thue–Morse, $d=10$ | 1,024 | 3 | Yes | 2,000 | 38 | 65,488 |
| 52 | Bedford–McMullen carpet | 6 | 3 | Yes | 971 | 109 | 966,204 |
| 53 | Pascal cells modulo 3 | 9 | 3 | No | 96 | 86 | 594,483 |
| 54 | Fibonacci-word curve | 13 | 2 | Yes | 2,000 | 27 | 255,758 |
| 55 | Paperfolding dragon | 16 | 4 | No | 700 | 36 | 701,693 |
| 56 | Vicsek cross adjacency | 5 | 3 | No | 1,298 | 108 | 997,252 |
| 57 | Tribonacci–Rauzy substitution | 7 | 4 | Yes | 112 | 51 | 961,500 |
| 58 | Sierpiński tetrahedron omitted corners | 8 | 2 | No | 81 | 54 | 649,790 |
| 59 | Koch turns at two scales | 16 | 3 | No | 119 | 28 | 873,530 |

For the 29 follow-up rules subject to the slope-count audit, put $N=1{,}000{,}001$. Any competing cycle would have all states at least $N$, because every smaller seed reached its designated cycle. The script groups branches with the same $a_r$, takes the greatest $c_r=mb_r-ra_r$ in each group, and bounds the product of successive step ratios by multiplying their upper bounds at $N$. It uses only coefficient counts with $\prod a_r<m^p$ for period $p$. All numerator offsets are nonnegative for these rules, the product of the actual ratios on a cycle is 1, and every coefficient is a unit modulo $m$. The final product inequality excludes each period within the indicated bound.

## Reproduce the catalogue audit

The pinned source contains the complete coefficient and cycle data, the recorded results, and a standard-library Python checker. In Codespaces, from the pinned SciLayer checkout, run the following. Compare the JSON output with the tracked audit. The checker validates positivity and each ordered cycle, then runs the chosen bounded-start orbit survey. For short-cycle reproduction, use the original sources linked in the corresponding group and proposals. [Pinned map data](https://github.com/ilakkmanoharan/SciLayer/blob/816e966da7b717c2c69f5c423a484e6ffef79aa1/content/articles/twenty-nine-fractal-cycle-conjectures/maps.json) · [Checker](https://github.com/ilakkmanoharan/SciLayer/blob/816e966da7b717c2c69f5c423a484e6ffef79aa1/content/articles/twenty-nine-fractal-cycle-conjectures/check_maps.py) · [Recorded results](https://github.com/ilakkmanoharan/SciLayer/blob/816e966da7b717c2c69f5c423a484e6ffef79aa1/content/articles/twenty-nine-fractal-cycle-conjectures/orbit-audit.json)

~~~sh
cd content/articles/twenty-nine-fractal-cycle-conjectures
python3 check_maps.py --limit 1000000
~~~

For entries 30–59, run the follow-up checker from its pinned LemmaPilot source. It gives the first-entry maxima, ordinary-period exclusions for 29 follow-up rules, and the separate block bound for Hilbert octants. [Pinned checker and mathematical notes](https://github.com/ilakkmanoharan/LemmaPilot/tree/0bde990f69888eb90905eba7f44e35e401b69a28/research/fractal-59-proposals)

~~~sh
cd research/fractal-59-proposals
python3 check_conjectures.py 1000000 --period-limit 2000
~~~

The Lean companion verifies positivity, the designated cycles and their least periods, pairwise distinction, and the counts of cycles containing or omitting 1. It also formalizes the Vicsek-cross inequality above. Appendix A lists declarations, their axiom dependencies, and the exact reproduction command. Proving one of the 59 universal statements requires arithmetic control for that map beyond both the first million starts and its audited period range. [Pinned Lean companion](https://github.com/ilakkmanoharan/SciLayer/tree/ce7bda42ac3a58215bc873d59582a1e3433f8ed6/content/articles/fifty-nine-fractal-cycle-entry-conjectures/Formal)

