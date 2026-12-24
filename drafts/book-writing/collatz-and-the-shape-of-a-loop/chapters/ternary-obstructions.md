# 8. Ternary seven-cycle obstructions

The ternary map $U$ uses $n/3$ on residue 0, $(4n+8)/3$ on residue 1 and $(4n+1)/3$ on residue 2. The orbit of 4 is $4\to8\to11\to15\to5\to7\to12\to4$. Because the seven displayed states before the return are distinct, the least period is seven. The Lean development separately checks the precise trace and the exclusion of all positive return times below seven. It also establishes that universal entry is equivalent to eventual strict descent for every seed above 15. The small cases feed into the cycle and strong induction propagates the descent premise. Codespaces audited every start through one million and checked all 797,160 residue words through period 12. This gives bounded evidence for cycle entry and excludes other positive cycles through that period. Universal entry remains open. [Ternary map preprint](https://sci-layer.vercel.app/articles/collatz-curvature-and-ternary-seven-cycle) · [Least-period preprint](https://sci-layer.vercel.app/articles/ternary-seven-cycle-least-period) · [LemmaPilot PR #5](https://github.com/ilakkmanoharan/LemmaPilot/pull/5) · [Pinned Lean proof](https://github.com/ilakkmanoharan/LemmaPilot/blob/b317a9eb7fb5526cb924aac680caa21d61295cce/activity/collatz-ternary-seven-cycle/TernarySevenCycle.lean) · [Left to Solve proposal #241198](https://github.com/lefttosolve2/open-math-agents/pull/241198)

## Repeated factors and 3-adic coding

Put $x=n+1$ on the two expanding branches. Then $3x_{t+1}=4x_t+7e_t$, with $e_t=0$ for original residue 2 and $e_t=1$ for original residue 1. Each prescribed length-$L$ bit word determines one class modulo $3^L$. Iterating the rule says that $4^L x_0+7\sum_{i=0}^{L-1}4^{L-1-i}3^i e_i$ is divisible by $3^L$. Reducing this test modulo smaller powers gives each intermediate integrality condition. Each expanding state then selects the given bit. There are $2^L$ classes, so the density of surviving the first $L$ steps is $(2/3)^L$.

An infinite all-expanding word corresponds in the 3-adic numbers to $x_0=-\frac74\sum_{t\ge0}e_t(3/4)^t$. If the 3-adic sum is an ordinary integer $x_0\ge2$, its shifted tails and the recurrence successively realize an ordinary positive integer orbit. Every state strictly increases in this case. An equal block of length $k$ at positions $i<j$ forces $3^k\mid x_j-x_i$, while the recurrence gives $x_j-x_i<(x_0+7)(4/3)^j$. The two inequalities force the number $P(k)$ of distinct length-$k$ blocks to obey

$$\liminf_{k\to\infty}P(k)/k\ \ge\ \log 3/\log(4/3).$$

Indeed, among $P(k)+1$ blocks starting at the first $P(k)+1$ positions, an equal pair occurs with $j\le P(k)$. This excludes Sturmian and eventually periodic itineraries. Lean checks the block-difference divisibility and growth inequality supporting the paper deduction. The density computation speaks about how common long finite expansion is. Higher-complexity pointwise possibilities remain open. [LemmaPilot PR #8](https://github.com/ilakkmanoharan/LemmaPilot/pull/8) · [Supporting evidence PR #251065](https://github.com/lefttosolve2/open-math-agents/pull/251065)

## Seven restricted ceiling maps

The expanding update sends $x$ to $-x$ modulo seven, so two consecutive expanding steps preserve the class $c=x\bmod7$. Write $x=7z+c$ and the state two steps later as $7w+c$. Composing the two equations yields

$$9w=16z+c+4e_0+3e_1.$$

The four corrections $0,3,4,7$ encode the two bits uniquely. Conversely, when the correction is one of these four, reduction modulo 3 produces the integer intermediate state and reconstructs both expanding steps. Hence each class is modeled by $z\mapsto\lceil(16z+c)/9\rceil$ on the residue set where $(-(16z+c))\bmod9\in\{0,3,4,7\}$.

In class zero we can work one step at a time. Set $x=7z$. The exact rule is $z\mapsto\lceil4z/3\rceil$ on residues $0,2\bmod3$, stopping at residue 1. This is the $4/3$ termination question recorded by Dubickas and Mossinghoff, and it is a special case of a later question about restricted rational-base maps. A proof that every ternary seed hits a multiple of three would solve this specific prior problem. Lean verifies the residue flip and both ceiling equivalences. [Dubickas and Mossinghoff](https://doi.org/10.1090/S0025-5718-09-02211-X) · [Andrieu, Eliahou and Vivion](https://arxiv.org/abs/2510.11723) · [LemmaPilot PR #8](https://github.com/ilakkmanoharan/LemmaPilot/pull/8)

Every class has arbitrarily long initial expanding runs of prescribed exact length. Given $k\ge1$ and $c\bmod7$, pick a positive $u\equiv1\pmod3$ with $3^k u\equiv c\pmod7$. Begin at $x_0=3^k u$. Then $x_t=4^t3^{k-t}u$ for $0\le t\le k$. The run expands for the first $k$ steps and stops expanding at $x_k\equiv1\pmod3$. Lean verifies the seven-class existence statement. A separate exact Codespaces audit tested the first expanding run for every seed from 1 through 10,000,000. The largest count was 41, first attained at 5,650,394. The audit concerns the first run, including its stopping state, whereas the million-start audit follows the full orbit to its loop. [LemmaPilot PR #8](https://github.com/ilakkmanoharan/LemmaPilot/pull/8)

## Fractional windows and signed errors

Set $\beta=4/3$ and write $z_t$ for a computed path of the restricted one-step map. The real intervals

$$I_t=[\beta^{-t}z_t,\,\beta^{-t}(z_t+1))$$

are nested because $3z_{t+1}=4z_t+e_t$ with $e_t\in\{0,1\}$. If the first forbidden state occurs at time $T$, every $A\in I_T$ gives $\lfloor A\beta^t\rfloor=z_t$ through $T$. Therefore $\{A\beta^t/3\}$ first enters the middle third at $T$. The whole interval of length $(3/4)^T$ certifies the same first-hit time. Each of the seven paired maps likewise gives intervals of length $(9/16)^T$ after centering its coordinate by $c/7$. Lean checks the scaled nesting inequalities. It also checks the counterexample $A=201/100$, for which both first fractional tests avoid the middle third while the two values of $\lfloor A\beta^t\rfloor$ are $2,2$, although the ceiling update sends 2 to 3. [Supporting research and axiom evidence](https://github.com/lefttosolve2/open-math-agents/pull/251065)

A hypothetical infinite path gives a seed-dependent limit $A=\lim \beta^{-t}z_t$ and remainders $r_t=A\beta^t-z_t$ in $(0,1)$. A boundary remainder would force a constant tail of bits, already excluded by divisibility. The nearest integer to $A\beta^t/3$ is $m_t=(z_t+e_t)/3$. Its signed error is $(r_t-e_t)/3=r_{t+1}-r_t$. The finite sum of errors from $i$ up to $j-1$ is therefore $r_j-r_i$ in $(-1,1)$. There is an exact carry relation $3m_{t+1}-4m_t=e_{t+1}-e_t$. Lean verifies integer identities for the carry, the scaled error, and the telescoping sum. The open pointwise task is to force a hit for the limiting $A$ of every positive seed. [Supporting research and axiom evidence](https://github.com/lefttosolve2/open-math-agents/pull/251065)

## Contractions and run boundaries

In shifted coordinates a contraction is $3y=x+2$. Thus modulo seven expansion acts by $c\mapsto-c$ and contraction by $c\mapsto5c+3$. From one run boundary to the next, an even number of expansions gives $E(c)=5c+3$ and an odd number gives $O(c)=2c+3$, all modulo seven. The maps have the cycles below. A first contraction from phase zero goes to 3, and the second can only reach 4 or 2. Lean checks that any positive number of contractions returning to phase zero is at least three. As a paper consequence, at most $1+\lfloor K/3\rfloor$ of the run starts indexed through the first $K$ contractions can have phase zero. [LemmaPilot PR #10](https://github.com/ilakkmanoharan/LemmaPilot/pull/10) · [Left to Solve PR #250974](https://github.com/lefttosolve2/open-math-agents/pull/250974)

| Expanding steps before contraction | Modulo-seven cycles at run boundaries |
| --- | --- |
| Even | $0\to3\to4\to2\to6\to5\to0$ and fixed 1 |
| Odd | $0\to3\to2\to0$, $1\to5\to6\to1$ and fixed 4 |

The original residues `22220` give four expanding steps and one contraction. In shifted coordinates this block satisfies $243y=256x+162$, equivalent to $x=81u$ and $3y=256u+2$. The block increases for $x\ge2$. For each finite number of blocks, each initial phase, and every seed bound, there is a positive start above that bound with this repeated itinerary. In an existing $m$-block prefix, adding $7\cdot243^m t$ to the start adds $7\cdot256^m t$ to its endpoint. This coefficient is invertible modulo 243, so the endpoint can be forced to $81\bmod243$ and one more block appended. Lean checks the itinerary, growth, and arbitrary repetition construction. [LemmaPilot PR #13](https://github.com/ilakkmanoharan/LemmaPilot/pull/13) · [Left to Solve PR #251061](https://github.com/lefttosolve2/open-math-agents/pull/251061)

For a fixed distinct-state orbit remaining above its start, the number of contracting labels through time $t$ is at most $(1-\log3/\log4)(t+1)+O(\log(t+2))$. A sufficient route would bound the mean gap along arbitrarily long initial segments of each such orbit strictly below $1/(1-\log3/\log4)\approx4.819$. The repeated block gives finite windows where every completed gap is five, in every initial phase and above any specified bound. These examples use a seed chosen for each window length. The pointwise mean-gap bound and the conjecture remain open. [Ternary map preprint](https://sci-layer.vercel.app/articles/collatz-curvature-and-ternary-seven-cycle) · [Five-step-gap evidence](https://github.com/lefttosolve2/open-math-agents/pull/251061)
