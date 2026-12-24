# 6. Curvature, refinement, and the ternary seven-cycle

The Collatz animation that inspired this project suggested a question about geometry. Could the way a fractal bends or repeats explain why integer trajectories return to a loop? This chapter follows that question through two controlled comparisons and then into a new arithmetic rule. The proposed ternary rule gives a case in which we can prove the loop exactly, measure the basin over a specified range, and identify the universal statement still to prove. [Collatz Curvature and the Ternary Seven-Cycle Conjecture](https://sci-layer.vercel.app/articles/collatz-curvature-and-ternary-seven-cycle)

## The curvature of a chosen interpolation

Write $S(n)=n/2$ on even integers and $S(n)=(3n+1)/2$ on odd integers for shortcut Collatz. The real function

$$
p(x)=\frac{1-\cos(\pi x)}2,\qquad F(x)=\frac x2+\left(x+\frac12\right)p(x)
$$

interpolates $S$ at every integer. Its signed Euclidean curvature as a graph is $F''(x)/(1+F'(x)^2)^{3/2}$. Differentiating twice gives

$$
F''(x)=\pi\sin(\pi x)+\frac{\pi^2(1+2x)}4\cos(\pi x).
$$

At even integers the slope is $1/2$ and the signed curvature is $2\pi^2(1+2n)/(5\sqrt5)$. At odd integers the slope is $3/2$ and the signed curvature is $-2\pi^2(1+2n)/(13\sqrt{13})$. Between successive positive integers of the same parity the ratio of curvature magnitudes is $(2n+5)/(2n+1)$. For example, the ratios for $2\to4$ and $4\to6$ are $9/5$ and $13/9$.

Now replace the switching function $p$ with $h\circ p$, where $h(u)=3u^2-2u^3$. At every integer, $p$ is $0$ or $1$, $p'=0$, and $h'$ vanishes at the corresponding endpoint. The replacement preserves $F(n)$ and $F'(n)$, but the new second derivative vanishes at every integer. The two graphs therefore have identical integer trajectories and different curvature at integer inputs. Curvature measures the chosen real interpolation.

## The exact scale of a residue tree

A shortcut parity word of length $k$ determines a residue modulo $2^k$. Appending a letter selects one of its two lifts modulo $2^{k+1}$. In the $2$-adic metric a class modulo $2^k$ has diameter $2^{-k}$. A child class has half its parent's diameter. This scale comes from the itinerary and the metric.

The scale is shared by rules with different dynamics. Let $S_-$ use $n/2$ on even integers and $(3n-1)/2$ on odd integers. Its real extension $-F(-x)$ is the half-turn of the full graph of $F$. It has the same binary refinement and a positive cycle $5\to7\to10\to5$. On the word odd, odd, even the return is $(9n-5)/8$, which fixes $5$. For $S$ the same word gives $(9n+5)/8$, which fixes $-5$. The additive offset determines on which side of zero this cycle occurs. A second control, $n\mapsto\lceil n/2\rceil$, also has binary refinement and strictly decreases for every integer $n>1$.

The original exact survey of starts $1$ through $100{,}000$ provides a finite comparison. Here a cycle is named by its smallest member. [Published binary results](https://github.com/ilakkmanoharan/SciLayer/blob/816e966da7b717c2c69f5c423a484e6ffef79aa1/content/articles/collatz-curvature-and-ternary-seven-cycle/binary-results.json)

| Rule | Entry counts within the tested interval |
| --- | --- |
| Shortcut Collatz $S$ | 100,000 to the cycle through 1 |
| Reflected rule $S_-$ | 33,030 to fixed point 1, 32,104 to the cycle through 5, 34,866 to the cycle through 17 |
| Ceiling halving | 100,000 to fixed point 1 |

## Designing the three-branch rule

Start with a ternary control $G_0$. It divides multiples of $3$ by $3$ and sends every other input to $\lceil4n/3\rceil$. In numerator form its nonzero residues use offsets $2$ and $1$. Replace the first offset with $8$. This preserves integrality since the difference is a multiple of $3$. The resulting rule is

$$
G(n)=\begin{cases}
n/3 & n\equiv0\pmod3,\\
(4n+8)/3 & n\equiv1\pmod3,\\
(4n+1)/3 & n\equiv2\pmod3.
\end{cases}
$$

Both rules use the same ternary refinement. If a length-$k$ itinerary has $s$ nonzero residues, its composed map is $(4^s n+B)/3^k$. All starts in a residue class modulo $3^k$ have that same length-$k$ itinerary. To see the refinement inductively, take its three lifts modulo $3^{k+1}$. Their values at time $k$ differ by successive increments of $4^s$ modulo $3$. As $4^s$ is a unit modulo $3$, the next residues run through all three labels. Starting at depth zero yields a bijection between residues modulo $3^k$ and length-$k$ itineraries. In the $3$-adic metric each child has a third of the parent's diameter.

**Ternary Seven-Cycle Conjecture.** For every $n\in\mathbb Z_{>0}$ there exists $k\ge0$ such that $G^k(n)$ belongs to the cycle

$$4\to8\to11\to15\to5\to7\to12\to4.$$

Direct substitution certifies every arrow. The seven values are distinct, so the least period is seven. Along this cycle the residues are $(1,2,2,0,2,1,0)$ and the return is $(1024n+4652)/2187$. Solving $2187n=1024n+4652$ gives $n=4$, the unique candidate for the indicated word. The loop is forward invariant. The statement that its basin contains all positive integers remains open. [Original Left to Solve proposal #241198](https://github.com/lefttosolve2/open-math-agents/pull/241198)

## Exact experiments and a descent formulation

The original offset screening used starts through $30{,}000$. The subsequent experiment ran every positive start through $1{,}000{,}000$ under both $G_0$ and $G$, allowing at most $10{,}000$ newly evaluated transitions per start. An orbit was resolved on an exact repeat or on entry into a trajectory whose outcome was already known. No tested start reached the cap. [Published ternary results](https://github.com/ilakkmanoharan/SciLayer/blob/816e966da7b717c2c69f5c423a484e6ffef79aa1/content/articles/collatz-curvature-and-ternary-seven-cycle/ternary-results.json)

| Rule | Observed cycles in orbit order | Starts entering |
| --- | --- | ---: |
| $G_0$ | $1\to2\to3\to1$ | 33,210 |
| $G_0$ | $7\to10\to14\to19\to26\to35\to47\to63\to21\to7$ | 966,790 |
| $G$ | $4\to8\to11\to15\to5\to7\to12\to4$ | 1,000,000 |

A separate exact enumeration examined the $797{,}160$ words of lengths $1$ through $12$ for each rule. On a length-$k$ word the return equation is $(3^k-4^s)n=B$. A positive integer candidate must be divisible as indicated by this equation and replay the prescribed residues. The enumeration recovered only the cycles in the table. Its period bound applies to cycles containing arbitrarily large positive values. The orbit survey has a different bound, on the starts themselves. In the later consolidated audit the largest first-entry time for $G$ in the tested interval was 278 updates, first attained at $919{,}758$. [Consolidated orbit audit](https://github.com/ilakkmanoharan/SciLayer/blob/816e966da7b717c2c69f5c423a484e6ffef79aa1/content/articles/twenty-nine-fractal-cycle-conjectures/orbit-audit.json)

The long-growth starts have a closed form. For $k\ge3$ set $n=3^k-8$. Then

$$G^j(n)=4^j3^{k-j}-8\qquad(0\le j\le k).$$

For each $j<k$ the displayed value is $1$ modulo $3$, so applying $G$ multiplies the value plus $8$ by $4/3$. This proves the formula inductively and shows that these first $k$ updates strictly increase. They stay above $15$, the largest element of the target cycle. In particular, entry times and times to first strict numerical descent cannot be bounded uniformly in the starting value.

Every start in $[1,15]$ reaches the cycle. Besides its seven members, $1,2,3,6,9$ reach it via $1\to4$. The other paths are $10\to16\to24\to8$, $13\to20\to27\to9$, and $14\to19\to28\to40\to56\to75\to25\to36\to12$. It follows by strong induction that universal cycle entry is equivalent to eventual strict numerical descent from every $n>15$. In one direction, descent brings the trajectory to a smaller starting value for which entry holds by induction. In the other direction, entry itself reaches a value at most $15$.

A uniform random finite ternary residue makes all finite itineraries equally likely. In that ensemble the mean logarithmic multiplier is $\frac23\log4-\log3<0$ for both ternary rules. Turning that ensemble estimate into a conclusion about an arbitrary positive integer requires a bound on its actual infinite itinerary. The reflected and ternary controls show how identical refinement and slope data can accompany different cycle structures.

## Reproduction and publication record

From the pinned SciLayer directory in Codespaces, run the standard-library experiment below and compare the output with `ternary-results.json`. The same directory contains `measure_curve.py` and `binary-results.json` for the interpolation and binary controls. [Pinned source directory](https://github.com/ilakkmanoharan/SciLayer/tree/816e966da7b717c2c69f5c423a484e6ffef79aa1/content/articles/collatz-curvature-and-ternary-seven-cycle)

```sh
python3 ternary_experiment.py --limit 1000000 --cap 10000 --cycle-depth 12
```

The corresponding preprint appeared on SciLayer on December 9, 2026 and has a Zenodo record. Chapter 7 keeps $G$ as the first conjecture in the expanded catalogue and links the original consolidated audit. [SciLayer preprint](https://sci-layer.vercel.app/articles/collatz-curvature-and-ternary-seven-cycle) · [Zenodo record](https://doi.org/10.5281/zenodo.25014267)
