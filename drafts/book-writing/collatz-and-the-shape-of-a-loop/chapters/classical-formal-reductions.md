# 4. Classical Collatz reductions and parity-count witnesses

This chapter follows the reduction records' notation. The ordinary map $C$ sends even $n$ to $n/2$ and odd $n$ to $3n+1$. Here $T$ is the shortcut map, using $(3n+1)/2$ for odd $n$. A shortcut step uses one ordinary step on an even input and two ordinary steps on an odd input. Exactly one of those ordinary inputs is even. This accounting lets a statement about a shortcut word certify an inequality stated in ordinary time.

## Repeating a prescribed parity word

A nonempty shortcut word $w$ of length $\ell$ has affine update $F(x)=(Ax+C_0)/D$, with $A=3^{o(w)}$, $D=2^\ell$ and $C_0\ge0$. Put $q=D-A$. The positive starts that follow $m$ copies of $w$ are exactly those satisfying

$$D^m\mid qx-C_0.$$

Indeed, the affine block equation implies $D(qF(x)-C_0)=A(qx-C_0)$. Iterate and cancel $A^m$ using coprimality with $D^m$. This proves necessity. Both the congruence, whose coefficient $q$ is odd, and the parity word select a single class modulo $D^m$, which proves sufficiency. If $qx-C_0\ne0$, its magnitude is at least $D^m$, so $x\ge(D^m-C_0)/|q|$. The exceptional positive integer $C_0/q$, when it exists, gives a periodic point. After any fixed preperiod the same argument applies at the end of its affine update. In the example $w=110$, $F(x)=(9x+5)/8$ and the least positive start for $m$ repetitions is $8^m-5$. The recurrence identity and its divisibility corollary have Lean checks. The equivalence with the specified parity class and the bound on the least start are paper deductions. [Parity literature by Terras](https://doi.org/10.4064/aa-30-3-241-252) · [LemmaPilot PR #9](https://github.com/ilakkmanoharan/LemmaPilot/pull/9) · [Left to Solve PR #251049](https://github.com/lefttosolve2/open-math-agents/pull/251049)

## What a repeated factor tells us

Write the formal state after $t$ prescribed branches as $X_t(n)=(A_t n+B_t)/2^t$, where $A_t$ is odd. Let two length-$L$ factors at positions $i<j$ match, with $L\ge1$. For a realizing seed, the actual states at $i$ and $j$ have the same first $L$ parities and are congruent modulo $2^L$. If they differ by less than $2^L$ in absolute value, they coincide, and the tail is periodic. This excludes a computable interval of candidate seeds from any non-eventually-periodic extension. Lean checks the integer separation step. [LemmaPilot PR #12](https://github.com/ilakkmanoharan/LemmaPilot/pull/12) · [Left to Solve PR #251056](https://github.com/lefttosolve2/open-math-agents/pull/251056)

There is also an exact converse. Fix a representative $r$ of the prescribed prefix through depth $j+L$. Then for any integer $n$,

$$X_j(n)-X_i(n)\in2^L\mathbb Z\quad\Longleftrightarrow\quad n\equiv r\pmod{2^{j+L}}.$$

Clearing the denominator gives the divisibility of $(A_j-2^{j-i}A_i)n+B_j-2^{j-i}B_i$ by $2^{j+L}$. The same expression is divisible at $r$. The coefficient of $n$ is odd, so we can cancel it after subtracting the expression for $r$. Lean checks this cancellation and the resulting equivalence given divisibility at the reference seed. Once both bits have appeared, each succeeding bit repeats a previous one, and length-one matches already recover each subsequent prefix class. [LemmaPilot PR #15](https://github.com/ilakkmanoharan/LemmaPilot/pull/15) · [Left to Solve PR #251173](https://github.com/lefttosolve2/open-math-agents/pull/251173) · [Parity-factor preprint](https://sci-layer.vercel.app/articles/collatz-repeat-parity)

Now intersect the exact residue tests with the requirement that every state stay at or above the seed. A non-eventually-periodic word that survives at a positive integer seed gives a divergent orbit. All states are distinct, so eventually they exceed any fixed bound. Conversely, starting a divergent orbit at its least value produces just such a word. Eliminating this escape class would rule out divergence. Nontrivial positive cycles remain a separate case.

## How the parity deficit enters Left to Solve

The higher-level parity target `R2.H2` makes the wave question quantitative. For $n\ge1000$ with $n\bmod32\in\{7,15,27,31\}$ and $n\bmod3\ne2$, it asks for an ordinary prefix with odd and even input counts $o$ and $e$ such that $3001^o<2^e1000^o$. If the orbit has stayed at or above $n$, each odd update multiplies its value by at most $3.001$ and each even update halves it. The required inequality would therefore force descent by the end of the prefix. The register's descendants use different domains and clock conventions, including the shifted seed and deficit below. [Registered `R2.H2` statement](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture.R2.H2)

Along the registered reduction path studied in December 2026, an open hypothesis asks eligible odd seeds $n$ to supply an ordinary prefix from $y=(3n+1)/2$ with $27m+10\le44E_m$, where $E_m$ counts the even inputs among the first $m$ ordinary steps. Define $D_m=27m+10-44E_m$. An odd ordinary step adds 27 to this deficit and an even ordinary step subtracts 17. Over a shortcut prefix of length $t$ and odd count $s$, the deficit is $27s+10-17t$.

The registered finite result verifies the 240-step inequality for its eligible inputs from 10,000 through 32,767. The merged split at 32,768 isolates a tail hypothesis after the forced odd–even prefix. Its merged status and the finite certificate concern their own exact statements. The tail remains open. [Signed finite-result certificate](https://lefttosolve.com/c/CollatzConjecture.collatz_conjecture.R2.H2.R1.H3.R2.H2.R1.H1/ilakkmanoharan) · [Finite-result PR #231185](https://github.com/lefttosolve2/open-math-agents/pull/231185) · [Split PR #225197](https://github.com/lefttosolve2/open-math-agents/pull/225197)

### Exact delays in residue 27 modulo 4,096

For $n=27+4096q$, the shifted seed is $41+6144q$. The first eleven shortcut branches form `10111110101`, using 19 ordinary steps and reaching $137+19683q$ with deficit 39. All earlier deficits are positive. This finite prefix has Lean proofs. To prescribe further growth, fix $L\ge0$, put $E=\lceil(39+10L)/17\rceil$, and impose

$$3^L(138+19683q)\equiv2^L\pmod{2^{L+E}}.$$

The left side has an odd coefficient of $q$. We can also arrange $q\equiv0\pmod3$ and $q\ge8$ by the Chinese remainder theorem and a positive lift. The congruence gives $L$ odd shortcut pairs then at least $E$ consecutive halvings. The first nonpositive deficit occurs at ordinary step $19+2L+E$. For example, $n=3{,}068{,}731{,}419$ first qualifies at step 48. This family has no uniform witness-time cutoff. Each construction chooses a seed for the desired delay. [Pinned prefix and witness proofs](https://github.com/ilakkmanoharan/open-math-agents/tree/fdc0f4a42229aaf57dd741893e88bf7e0e1dc768/research/CollatzDelayedWitness) · [Reduction PR #248096](https://github.com/lefttosolve2/open-math-agents/pull/248096)

In a dyadic subclass $q=q_0+3\cdot2^k s$, the first $k$ shortcuts after step 19 are common to its members. Their endpoint is affine in $s$ with an odd coefficient. One congruence in $s$ forces enough consecutive halvings to satisfy the deficit by step $W_k=19+2k+\lceil(39+10k)/17\rceil$. The source also constructs two eligible cofactors sharing those decisions, one with no crossing through a specified cutoff and a strictly larger one with a crossing by $W_k$. Thus a lift can certify a different member of the same subclass while the original seed still needs its own witness. For $q=9$, the actual orbit crosses at step 24 even though it never meets the uniform halving budget from this construction. [Pinned delayed-witness proofs](https://github.com/ilakkmanoharan/open-math-agents/tree/fdc0f4a42229aaf57dd741893e88bf7e0e1dc768/research/CollatzDelayedWitness)

### Meeting a smaller orbit

Define a certificate for $n$ to be a positive $m<n$ coprime to three and some $i,j\ge0$ with $T^i(n)=T^j(m)$. The two starting orbits share a future from their meeting point. For example,

$$T^6(64q+15)=T(54q+13)=81q+20.$$

This can help even when the known prefix of $n$ never drops below $n$. A sieve leaves four possible classes for the least failing seed coprime to three, namely $7,19,23,31$ modulo 36. These have 512 refinements modulo 4,608. Affine certificate checking covers 400, leaving 112. The Lean implication `convergence_from_survivors` proves classical convergence from the premise that the remaining classes all admit the required intersections. It handles seeds divisible by three and translates shortcut convergence to ordinary convergence. Registry variations treat the remaining classes as groups of 84 and 28, with boundedness or orbit-intersection premises on one route and negative-prefix premises on another. These are open reduction submissions with focused verification records. [Boundedness PR #244188](https://github.com/lefttosolve2/open-math-agents/pull/244188) · [Parity-deficit PR #244462](https://github.com/lefttosolve2/open-math-agents/pull/244462)

A separate paper argument shows why a fixed two-sided search horizon cannot complete this sieve. Force the opening $K$ shortcuts to be odd with $n\equiv-1\pmod{2^K}$, and impose $n\equiv1\pmod{3^J}$. In the shifted coordinate $x=n+1$, the shortcut inverse operators are $2x-1$ and $2x/3$. Replaying a proposed inverse word over the rationals from the comparison value $2(3/2)^i$ gives an integral comparison once it is needed, provided the word uses at most $i+J$ odd inverses. Its endpoint comparison forces the proposed prior seed to be at least $n$. The Chinese remainder theorem gives arbitrarily large starting values with these conditions for every fixed $K,J$.

## An exact density criterion

Let $o_x(t)$ be the number of odd inputs in the first $t$ shortcut steps. For positive $x$ the Lean theorem `CollatzTailDensity.densitySlack_iff_hits_one` gives the equivalence

$$\left[\exists b\ge1\;\forall N\;\exists t\ge N:\quad 27b\,o_x(t)+t\le17b\,t\right]\quad\Longleftrightarrow\quad
\left[\exists i:\ T^i(x)=1\right].$$

The left side says that the lower limiting odd fraction is strictly less than $17/27$, by some fixed rational margin. To see the forward direction, suppose every orbit value is at least 256. The odd shortcut estimate $512T(z)=768z+256\le769z$, together with the exact even update, gives $2^t256^o T^t(x)\le769^o x$ for $o=o_x(t)$. The integer inequality $769^{17}\le2^{27}256^{17}$ gives $2^{17t} T^t(x)^{17}\le2^{27o}x^{17}$. The margin can supply any fixed debt $D$ in $27o+D\le17t$. Taking $D=x^{17}$ contradicts $2^D\le x^{17}$. The orbit must enter $1,\dots,255$, where a kernel-checked finite table completes the proof. For the reverse implication, the eventual shortcut cycle $1\leftrightarrow2$ has odd fraction $1/2$.

The same argument converts any prescribed shortcut debt to an ordinary parity-count witness. In the residue-27 reduction, the residual tail for $q=9$ starts at $44{,}321$ and reaches 1 in 49 shortcuts. The source establishes the density condition for this tail. The density criterion for *every* eligible tail is equivalent to convergence of those tails. [SciLayer preprint and audit](https://sci-layer.vercel.app/articles/collatz-tail-density-equivalence) · [Pinned Lean source and output](https://github.com/ilakkmanoharan/SciLayer/tree/4f5ebb26a080268e36b6db9452ce1a11902c4c11/content/articles/collatz-tail-density-equivalence)

## Analytic reductions and finite descent certificates

The parity-count question becomes more useful when we can say what a successful window buys. The analytic reductions preprint gives a finite deadline, a logarithmic test for descent, and a way to turn the least remaining seed into a weighted sum. A finite test can settle an individual seed. The assertion that all relevant seeds eventually pass it needs a separate argument. [Analytic Collatz Reductions and Finite Descent Certificates](https://doi.org/10.5281/zenodo.25169667)

### What 1,200 shortcuts can certify

For a positive seed $x$, write $y_j=T^j(x)$ and let $O_j(x)$ count the odd inputs among $y_0,\ldots,y_{j-1}$. The shortcut index $j$ corresponds to ordinary step $j+O_j(x)$, because each odd input uses an extra ordinary step. If $y_i\ge M>0$ for all $i<j$, then

$$y_j\,2^jM^{O_j(x)}\le x(3M+1)^{O_j(x)}.$$

The reason is local. An even shortcut gives $2y_{i+1}=y_i$. An odd shortcut gives $2My_{i+1}=M(3y_i+1)\le(3M+1)y_i$. Multiplying the respective factors carries the inequality through the window.

The integer comparison $2(3M+1)^{756}\le2^{1200}M^{756}$ holds for $M\ge500$. In a window of $1200k$ shortcut steps with at most $756k$ odd inputs, the bound forces an iterate below $M$ whenever $x<M2^k$. If the orbit stayed at or above $M$ through that window, one could extend the odd exponent in the product bound to $756k$. Raising the comparison to the $k$-th power would then give $2^k y_{1200k}\le x$, contradicting $M2^k>x$.

With $M=500$, the checked table below 500 gives a visit to 1 within a further 129 shortcuts and an ordinary-time deadline of $2400k+258$ steps from $x$. With $M=x\ge500$ and $k\ge1$, the same window proves strict descent below the starting seed. If every $x\ge500$ has some such window, strong induction proves convergence. In the converse direction, reaching 1 eventually gives the shortcut cycle $1\leftrightarrow2$ and an odd fraction tending to $1/2$, so a qualifying window eventually exists. The forward conditional reduction and deadline have Lean checks. The converse is a paper argument. [Odd-window research PR #289230](https://github.com/lefttosolve2/open-math-agents/pull/289230) · [LemmaPilot PR #28](https://github.com/ilakkmanoharan/LemmaPilot/pull/28)

### A harmonic allowance for odd steps

On the ordinary clock, let $z_i=C^i(n)$. Put $L_k=(\#\text{odd inputs})\log3-(\#\text{even inputs})\log2$ for the first $k$ steps. At an odd input the actual log change exceeds $\log3$ by $\log(1+1/(3z_i))$. This correction is at most $1/(3z_i)$, while an even input has zero correction. If the first $k$ inputs are distinct and all at least $b$, their sorted values are at least $b,b+1,\ldots,b+k-1$. Thus

$$0\le\log(z_k/n)-L_k\le B(b,k),\qquad B(b,k)=\frac13\sum_{j=0}^{k-1}\frac1{b+j}.$$

If $L_k+B(n,k)<0$, then the prefix has descended by time $k$. A prefix with no earlier descent has inputs at least $n$, so the upper bound forces its endpoint below $n$. Now imagine an injective positive orbit and restart at its least visited value. All future values stay at or above that minimum. A universal certificate of the stated kind for all such tails would therefore exclude injective orbits. Every remaining orbit would repeat, and excluding cycles outside $\{1,2,4\}$ would finish the classical proof. The harmonic bound is a paper argument. Lean checks the reduction for an abstract sound descent certificate. [Harmonic-certificate research PR #289164](https://github.com/lefttosolve2/open-math-agents/pull/289164) · [LemmaPilot PR #27](https://github.com/ilakkmanoharan/LemmaPilot/pull/27)

### Counting what survives a horizon

Let $S_{k,N}$ consist of seeds from 1 through $N$ whose orbits neither visit 1 nor go below the seed at times 0 through $k$ on the ordinary clock. If a least nonhitting seed $n_0$ exists, it stays in $S_{k,N}$ for every $k$ and every $N\ge n_0$. A descent would give it the future of a smaller seed, which hits 1 by minimality. Conversely, if every seed hits 1, each finite interval empties at some horizon. Lean checks this equivalence as finite survivor exhaustion.

At exponent $\sigma>1/2$, assign each survivor the positive mass $n^{-2\sigma}$. Exhausting every finite interval is equivalent to this total mass becoming arbitrarily small as $k$ grows, uniformly in $N$. The forward implication uses the summable tail beyond a large cutoff. In the reverse direction a single persistent seed would contribute its fixed positive mass at every horizon. The same quantity is the infinite-height mean square of the finite Dirichlet polynomial $\sum_{n\in S_{k,N}}n^{-\sigma-it}$. Distinct frequencies $\log n$ have zero limiting cross terms, leaving the diagonal masses. This analytic argument takes the averaging limit at fixed $k,N$, then the cutoff limit, then the horizon limit. It remains open whether the resulting mass vanishes for the classical map. [Survivor-exhaustion research PR #289150](https://github.com/lefttosolve2/open-math-agents/pull/289150) · [LemmaPilot PR #26](https://github.com/ilakkmanoharan/LemmaPilot/pull/26)

A hypothetical least nonhitting seed must be at least 500, have more than $756k$ odd inputs in every $1200k$-step shortcut window starting at itself, and keep contributing its own mass to the survivor sum. If its orbit never repeats, it must also evade every negative harmonic certificate. This is a pointwise problem about that seed, even if almost all other seeds pass a finite test. [Preprint and Lean files](https://sci-layer.vercel.app/articles/analytic-collatz-reductions)

## Further parity-count records

The maximal-odd-block reduction uses the identity that a run of $k$ odd shortcuts followed by an even shortcut comprises $2k+1$ ordinary steps and supplies $k+1$ even inputs. Its research record reports a Lean arithmetic harness check and leaves its tail hypotheses open. The mixed-horizon candidate studies integrality and noncontraction in rational inverse replay. The 28-class candidate records an affine lift verifier, a count of 727 certified lifts, and exact delayed witnesses. The two-predecessor candidate gives exact ordinary iteration formulas for two affine families. Their source listings preserve the exact statements. The indexed credit record marks these candidates as awaiting an independently confirmed checker record. [Maximal-odd-block PR #242565](https://github.com/lefttosolve2/open-math-agents/pull/242565) · [LemmaPilot companion records #16](https://github.com/ilakkmanoharan/LemmaPilot/pull/16)

## Finite correction, progression rigidity, and residue-27 witnesses

Three December 12 research PRs develop ideas from Manoharan's wave-damping discussion. One bounds the correction left after multiplying the odd-to-odd ratios. Another transfers a spacing question from the Hilbert study to three equally spaced starts following the four-block family. The third turns a residue-27 example into a fixed-window classification with witnesses for whole cofactor classes. The companion records credit Ilakkuvaselvi Manoharan and disclose OpenAI Codex assistance. [Visualizing Collatz Waves](https://chatgpt.com/share/6b1de3ca-1754-83ea-9fb8-9722054e00f9)

### A finite product bound for odd-to-odd transitions

Let $x_0,\ldots,x_t$ be consecutive odd states of an ordinary Collatz orbit. Set $a_j=\nu_2(3x_j+1)$ and $A_t=\sum_{j<t}a_j$. Then $2^{a_j}x_{j+1}=3x_j+1$, so the multiplicative correction $R_t$ satisfies

$$R_t=\prod_{j<t}\left(1+\frac{1}{3x_j}\right),\qquad \frac{x_t}{x_0}=\frac{3^t}{2^{A_t}}R_t.$$

If the $t$ input states are distinct, coprime to 3, and at least $M\ge5$, then

$$R_t^9\ \le\ \frac{3M+9t-7}{3M-7}.$$

The allowable odd inputs have residues 1 and 5 modulo 6. When sorted, the element with index $j$ is at least $M+3j-1$. The finite binomial inequality $(1+q)^9(1-4q)\le1+5q$ for $q\ge0$ yields $(1+1/(3x))^9\le(3x+5)/(3x-4)$ for $x\ge5$. At the lower envelope, the successive ratio bounds telescope. Since each odd state after an odd-to-odd transition is coprime to 3, an initial odd input divisible by 3 can be accounted for by keeping its factor separately. The integer comparison

$$2^{9A_t}(3M-7)>3^{9t}(3M+9t-7)$$

suffices for strict descent $x_t<x_0$. The bound gives an explicit finite test. Garcia and Tal's orbit-count estimates give a stronger asymptotic bound on the correction along a divergent orbit. Producing a descending prefix for every seed remains open. [Garcia and Tal, equation (6) and Corollary 1](https://geodesic.mathdoc.fr/articles/10.4064/aa-90-3-245-250/) · [LemmaPilot PR #17](https://github.com/ilakkmanoharan/LemmaPilot/pull/17) · [Left to Solve PR #277414](https://github.com/lefttosolve2/open-math-agents/pull/277414)

Lean checks `CollatzWaveDamping.sorted_residue_lower_envelope` with `[propext, Quot.sound]` and `CollatzWaveDamping.sorted_residue_correction` with `[propext, Classical.choice, Quot.sound]`. The latter checks the product of ninth powers for an increasing list of allowed inputs. Sorting the orbit inputs preserves the product, and the transition identity and descent comparison are paper deductions. Reproduce in Codespaces with Lean 4.33.1 and the matching Mathlib environment using `lake env lean /path/to/FiniteCorrection.lean`. [Pinned source, report, and reproduction](https://github.com/ilakkmanoharan/LemmaPilot/tree/b8fff0e49166ed17c0c9e9a7d7b652578862569b/activity/collatz-finite-wave-correction)

### Three equally spaced starts in the four-block family

Let $B\ge1$. If $a,a+d,a+2d$ all follow $B$ aligned five-shortcut blocks from `11110`, `11101`, `11011`, and `10111`, then $4\cdot32^{B-1}\mid d$. In particular, no nonconstant three-term arithmetic progression lies in the set of starts that follow the four-block family forever.

The first-block residues are 7, 9, 15, and 27 modulo 32, with $T^5(32q+r)=81q+T^5(r)$. When a second allowed block follows, $T^5(n)$ is odd, restricting the original residue modulo 64 to 27, 39, 41, or 47. The ten unordered pair sums, including equal pairs, are all distinct modulo 64. The three terms of a surviving progression therefore agree modulo 64 at this stage. Their images under the first block still form a progression, with gap scaled by $81/32$. At a final block the allowed residues force the gap to be 0, 12, or 20 modulo 32, and consequently a multiple of 4. Induction through the earlier blocks cancels odd factors of 81 and gives the divisibility claim.

The same propagation fixes the first $B-1$ blocks across any three-term progression. Each of the $4^{B-1}$ histories has two ordered nonconstant final modular progressions, corresponding to $(15,27,7)$ and its reversal. The total $2\cdot4^{B-1}$ is a paper result. Exact Codespaces enumeration gives 2, 8, 32, 128, and 512 at depths 1 through 5. Whether even one positive seed follows this family forever remains open. [LemmaPilot PR #18](https://github.com/ilakkmanoharan/LemmaPilot/pull/18) · [Left to Solve PR #277424](https://github.com/lefttosolve2/open-math-agents/pull/277424)

Lean proves `CollatzFourBlock.midpoint_propagates`, `CollatzFourBlock.surviving_progression_gap`, and `CollatzFourBlock.no_infinite_surviving_progression`, each with `[propext, Quot.sound]`. The check used Lean 4.33.1 in Codespaces and Formal Conjectures commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Its command is `lake env lean -j 1 -DElab.async=false /path/to/FourBlockRigidity.lean`. [Pinned Lean file and proof notes](https://github.com/ilakkmanoharan/LemmaPilot/tree/0bc7a9cbc7283d650d771106e62478414e69a69e/activity/collatz-four-block-rigidity)

### Five fixed-window cofactor classes

Write $n=27+4096q$. Count the odd inputs $p(t)$ in the first $t$ shortcut steps starting at $n$. Positive credit $17t-27p(t)>0$ occurs for some $t\le16$ exactly when $q\bmod16\in\{4,5,9,11,13\}$. At $t=16$ the credit is 29 for class 13 and 2 for classes 4, 5, 9, and 11. Each of these classes yields an ordinary prefix of length $m\le24$ from $(3n+1)/2$ for which $27m+10\le44E_m$. Here $E_m$ is its even-input count. Changing $q$ by a multiple of 16 changes $n$ by a multiple of $2^{16}$. A lift by a multiple of $2^t$ preserves the first $t$ shortcut choices, so a checked finite table covers every cofactor in the indicated window.

The first maximal halving run in the parent reduction pays the debt in classes 4, 5, and 13. Classes 9 and 11 leave debts 5 and 22. For $q=16s+9$, the residual state is $44321+78732s$, which is 1 modulo 4. For $q=16s+11$, it is $108325+157464s$, which is 5 modulo 8. The next two shortcuts in class 9 and three in class 11 each include one odd input over their respective segments, so the residual debt is paid in at most four ordinary steps. The remaining cofactor classes and universal Collatz convergence stay open. [Parent reduction #248096](https://github.com/lefttosolve2/open-math-agents/pull/248096) · [LemmaPilot PR #19](https://github.com/ilakkmanoharan/LemmaPilot/pull/19) · [Left to Solve PR #277443](https://github.com/lefttosolve2/open-math-agents/pull/277443)

The exact residual theorem takes the factorization hypotheses $138+19683q=2^ku$ and $3^ku=2^ev+1$ with odd $v$. For $q\bmod16\in\{9,11\}$ it gives $m\le4$ with $27m+39+10k\le44E_m(v)+17e$. In namespace `CollatzResidue27`, `oddCount_add_pow`, `credit_at_sixteen`, and `credit_by_sixteen` each report `[propext, Quot.sound]`. The theorems `ordinary_witness` and `residual_second_wave` each report `[propext, Classical.choice, Quot.sound]`. The pinned instructions compile the companion `CollatzTailDensity.lean` and check `Residue27.lean` under strict implicit settings. The Codespaces run used Lean 4.33.1 at `819816b2e0a3bf405af45ae5c7af2491d8f5bee6` and Formal Conjectures `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. [Pinned source and commands](https://github.com/ilakkmanoharan/LemmaPilot/tree/0ecde753ddca1fa7b7e16f8e1e45d15eeca0f44c/activity/collatz-residue27-credit)

## What amplification records would need to prove

In the shortcut clock, write $x_t=T^t(n)$, let $o_t$ count the odd inputs before time $t$, and put $G_t=3^{o_t}/2^t$. Then $x_t/n=G_tR_t$, where $R_t$ is the product of $1+1/(3x_i)$ over odd inputs before $t$. Thus $G_t$ measures the contribution from branch slopes, and $R_t$ measures the correction from the added 1.

Suppose the inputs are distinct and greater than 1. The $j$th smallest odd input, indexed from $j=1$, is at least $2j+1$. Hence $R_t^6\le o_t+1\le t+1$. To see the telescope, use $6\log(1+1/(6j+3))\le2/(2j+1)\le\log((j+1)/j)$. The second inequality follows by averaging the convex function $1/x$ on $[j,j+1]$. Summing and exponentiating gives the bound. [Shared derivation](https://chatgpt.com/share/6b1de3ca-1754-83ea-9fb8-9722054e00f9)

An unbounded positive orbit has no repeats and never hits 1. The largest of its first $N+1$ states is at least $N+1$. With $M_n(N)=\max_{0\le t\le N}G_t$, the correction bound then forces

$$M_n(N)\ge\frac{(N+1)^{5/6}}{n}.$$

For a bounded orbit with upper bound $B$, the identity gives $G_t\le B/n$ since $R_t\ge1$. Thus boundedness for an individual seed is equivalent to $n^6M_n(N)^6<(N+1)^5$ holding for arbitrarily large $N$. The ninth-power estimate above strengthens the divergent-orbit lower bound to order $N^{8/9}$. Separate the first odd factor, at most $10/9$, and apply the bound with $M=5$ to the remaining odd inputs. This gives $M_n(N)\ge 9(N+1)/(10n(1+9N/8)^{1/9})$. These are paper deductions. The registered boundedness step still needs an independent argument controlling the records of each positive seed. [Registered boundedness target `R1.H1`](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture.R1.H1) · [Finite correction source](https://github.com/ilakkmanoharan/LemmaPilot/pull/17)

## The cycle equation on the other branch of the proof tree

In Left to Solve's `R1` reduction, boundedness pairs with exclusion of every nontrivial positive cycle. A bounded orbit repeats, so those two statements together imply convergence. To see what cycle exclusion asks for, list the odd states in cyclic order as $x_0,\ldots,x_{r-1}$ and write $2^{b_i}x_{i+1}=3x_i+1$ with cyclic indices and $b_i\ge1$. At the least odd state of a nontrivial cycle, $b_i\ge2$ would make the next odd state smaller. Thus $b_i=1$ there and the next odd state is larger. Rotate the list so that exponent is last. There are at least two odd states.

Composition of the odd-to-odd transitions gives

$$Dx_0=C_0,\qquad D=2^{\sum_i b_i}-3^r,\qquad C_0=\sum_{j=0}^{r-1}3^{r-1-j}2^{b_0+\cdots+b_{j-1}}.$$

The initial empty exponent sum is zero. Positivity gives $D>0$ and $D\mid C_0$. This is the arithmetic behind the registered extraction step `R1.H2.R2.H1`, which writes the word as a nonempty list followed by 1. The cycle parameterization is classical. The checked parent reduction is credited to `@patrik-weibull`. This derivation records the mathematics discussed in the conversation. [Registered extraction step](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture.R1.H2.R2.H1) · [Parent reduction #216045](https://github.com/lefttosolve2/open-math-agents/pull/216045) · [Lagarias, *The Set of Rational Cycles for the 3x+1 Problem*](https://matwbn.icm.edu.pl/ksiazki/aa/aa56/aa5614.pdf)

Let $C_i$ be the numerator from the rotation starting at $x_i$. The identity $2^{b_i}C_{i+1}=3C_i+D$ shows that $D\mid C_i$ propagates around the word, since $D$ is odd. Simply demanding the same divisibility at every rotation supplies no additional congruence. The positive quotients do have to satisfy simultaneous size and order constraints. One way to group them is by the local minima in the shortcut clock. If $x+1=2^ku$ at such a minimum with odd $u$, then the $k$ growing shortcuts reach $3^ku-1$. Dividing out its powers of two gives the next local minimum. Hercher's work excludes nontrivial cycles with at most 91 local minima in this convention. The universal cycle-exclusion step remains open. [Hercher's paper and corrigendum](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.html)
