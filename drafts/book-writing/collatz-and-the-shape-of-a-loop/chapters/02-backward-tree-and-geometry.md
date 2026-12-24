# 2. The backward tree and the question of three dimensions

## Turning the arrows around

In the standard map, an integer $m$ always has the even predecessor $2m$. An odd predecessor would satisfy $3u+1=m$, so it is $(m-1)/3$ precisely when $m\equiv4\pmod6$. At 1, going backward gives 2, then 4. From 4 one can go to 8 or to the prior 1. Omit the latter edge to organize the graph by **first arrival** at 1.

```text
1
└─ 2
   └─ 4
      └─ 8
         └─ 16
            ├─ 32
            └─ 5
               └─ 10
                  ├─ 20
                  └─ 3
```

An edge goes from a state to one of its predecessors. A vertex of this tree has a finite path to the root under $T$. Conversely, a positive start that reaches 1 has a first-arrival path whose reversal appears in the tree. Completeness of the tree is the Collatz conjecture expressed as a covering problem. Lean checks both the predecessor formula and this equivalence. [Backward-tree paper and proof archive](https://sci-layer.vercel.app/articles/backward-collatz-fractal-descent) · [Interactive tree and orbit explorer](https://ilakk-manoharan.vercel.app/lemmapilot/collatz-geometry.html)

## What repeats in the tree

On a doubling ray from a value coprime to 3, the even terms alternate between 2 and 4 modulo 6. Odd predecessors appear at the terms congruent to 4. Following an odd predecessor divides the relevant numerator by 3, however, so retaining one residue label gives finite information about future branches.

Take the backward instruction “double twice, then take an odd predecessor.” It is the partial map $B(m)=(4m-1)/3$, legal exactly when $m\equiv1\pmod3$. The identity $B(m)-1=4(m-1)/3$ tracks the precision consumed by repeating it. Given any modulus $M=3^r d$ with $3\nmid d$, compare

$$x=1+2d3^r,\qquad y=1+2d3^{r+1}.$$

The starts agree modulo $M$ and both admit $r$ repeats. At that point the offsets from 1 are $2d4^r$ and $6d4^r$. Only the second is divisible by 3, so only the path from $y$ admits the next repeat. The calculation is about unbounded inverse depth for a fixed modulus. It leaves room for a construction whose precision grows as the branch deepens. [Backward-tree paper](https://sci-layer.vercel.app/articles/backward-collatz-fractal-descent)

## The descent property a drawing would need

Suppose $e\colon\mathbb Z_{>0}\to\mathbb R^3$ is injective and the update $F$ on these embedded points satisfies $F(e(n))=e(T(n))$. Then $F^k(e(n))=e(T^k(n))$. Faithfulness carries along every orbit of the original map. It can carry a diverging orbit too: $n\mapsto n+1$ has the faithful realization $e(n)=(n,0,0)$ and advances one unit along the axis forever. The same example fits any ambient dimension of at least one.

The 3D paper gives a conditional theorem. Suppose a rank $R$ takes nonnegative integer values on the embedded points and, for every $n>1$, some positive time $k$ satisfies

$$R(F^k(e(n)))<R(e(n)).$$

Then every positive orbit hits 1. To prove it, choose a start of minimum rank among starts avoiding 1. Each of its forward iterates also avoids 1. The rank drop produces a start of strictly smaller rank in that same set, which is impossible. The same reasoning works for a suitable well-founded order.

If convergence is assumed, the first hitting time of 1 is already a rank. Existence of an arbitrary such rank is therefore equivalent to convergence. The geometric research question asks for a specified rank derived from the coordinates and a proof that it decreases using an independently established geometric property. A role for three dimensions would need to occur in that proof. This is the unresolved part of the geometric program. [Three Dimensional Geometry and Collatz Descent](https://sci-layer.vercel.app/articles/three-dimensional-collatz-descent) · [Collatz Geometry, Parity, and Descent](https://sci-layer.vercel.app/articles/collatz-geometry-parity-and-descent)

### The conditional criterion in Lean

`GeometricDescent.convergence_of_eventual_rank_descent` formalizes the criterion for the ordinary Collatz iterator `orbit n k`. The geometric rank on embedded points induces a rank on states by $n\mapsto R(e(n))$. In Lean the rank on states is the explicit argument `rank : Nat → Nat`.

```lean
theorem convergence_of_eventual_rank_descent (rank : Nat → Nat)
    (descent : ∀ n : Nat, 1 < n → ∃ k : Nat, 0 < k ∧
      rank (orbit n k) < rank n) :
    ∀ n : Nat, 0 < n → ∃ k : Nat, orbit n k = 1
```

The proof uses strong induction on the rank. At 1 it takes zero steps. For a larger positive start the premise supplies a smaller-ranked state after $i$ steps. Positivity lets the induction hypothesis supply $j$ further steps to 1. The iterate-composition lemma joins the two paths in $i+j$ steps. Lean 4.33.1 reports `propext` and `Quot.sound`. The construction of a rank satisfying `descent` remains open. [SciLayer research note](https://sci-layer.vercel.app/articles/collatz-geometric-descent-research-note) · [Pinned Lean file](https://github.com/ilakkmanoharan/SciLayer/blob/30ad49506e271e829aeccd7b0f6080248d192d9e/content/articles/collatz-geometric-descent-research-note/GeometricDescent.lean)

## Numerical descent and long increasing prefixes

One can ask for a simpler property without choosing coordinates: each $n>1$ has a positive iterate less than $n$. Necessity follows from hitting 1. For sufficiency, apply strong induction to the first smaller value. The designated loop handles 1. This proof also explains why a numerical descent certificate can settle a whole class of starts when it works uniformly on the class.

There is no fixed uniform time for this property. For integer $r\ge2$, start at $2^r-1$. For $0\le j\le r$, the shortcut states are $3^j2^{r-j}-1$. The values before the last step are odd, so induction on the shortcut formula verifies the sequence. Those $r$ steps strictly increase, and in the standard clock the intervening odd-step outputs are twice the next shortcut values. Thus the first $2r$ standard steps stay above the start. The family leaves the question of a seed-dependent descent time open. [Three-dimensional descent paper](https://sci-layer.vercel.app/articles/three-dimensional-collatz-descent)

## A finite experiment far from the root

The backward-tree project ran exact standard iterations on the 4,096 consecutive starts from 9,444,732,965,739,290,427,393 through 9,444,732,965,739,290,431,488. All reached 1. The first state, $2^{73}+1$, descended at step 3 and reached 1 at step 567. The longest run took 872 standard steps. The latest first descent took 171 standard steps and came from 9,444,732,965,739,290,428,095. This was an interval experiment with a declared starting point, not a sweep of all starts up to that point. Lean kernel-checked the first endpoint with no reported axiom dependencies. The other 4,095 endpoints and the aggregate statistics came from exact integer computation. [Backward-tree paper and artifacts](https://sci-layer.vercel.app/articles/backward-collatz-fractal-descent)
