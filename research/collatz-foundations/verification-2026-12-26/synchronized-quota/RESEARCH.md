# A synchronized Collatz seed family with exact stopping times

**Ilakkuvaselvi Manoharan**  
Independent Researcher, Naperville, Illinois, USA  
[ORCID 0009-0008-8073-5416](https://orcid.org/0009-0008-8073-5416)

Let $T(n)=n/2$ for even $n$ and $T(n)=3n+1$ for odd $n$. Let $S$ be the shortcut map that combines an odd step of $T$ with its following halving. Write $O_m(n)$ for the number of odd inputs to the first $m$ shortcut steps, and let $\tau(n)$ be the least ordinary step at which the orbit reaches 1.

For every depth $d$, a deterministic code gives $3^d$ distinct positive seeds. For each coded seed $n$, and every $k\geq0$, it gives

$$
O_{1200k}(n)\leq 600k\leq756k.
$$

If the code has $j$ nonzero digits, its seed has $\tau(n)=6d+j+5$ and

$$
5\cdot16^d\leq n,\qquad 3^j n\leq 5\cdot64^d.
$$

At depth $d$, exactly $\binom{d}{j}2^j$ of the coded seeds have first stopping time $6d+j+5$. The Lean verification includes the size inequalities and injectivity of the code at each fixed depth. The binomial count follows from that injectivity and the elementary count of words of weight $j$.

## Six shortcut steps

Start at the root $5$. A parent $z\geq5$ with $3\nmid z$ has the all-even inverse block $A(z)=64z$. To obtain a block with one odd input, take an integer $s$ between 1 and 6 such that $2^s z\bmod9$ is 4 or 7. Set

$$
y=\frac{2^s z-1}{3},\qquad B_s(z)=2^{6-s}y.
$$

The congruence makes $y$ an integer congruent to 1 or 2 modulo 3. It is odd since $2^s z-1$ is odd. After $6-s$ initial halvings the seed $B_s(z)$ reaches $y$. The odd shortcut sends $y$ to $2^{s-1}z$, and the next $s-1$ halvings reach $z$. Each block lasts exactly six shortcut steps. Its single odd input is at offset $6-s$, with offset zero at the initial seed.

The six powers $2^1,\ldots,2^6$ run through the units modulo 9, so each parent has exactly two such exponents in this range. The following table orders them from smaller to larger.

| $z\bmod 9$ | Exponents $s$ |
|---:|:---|
| 1 | 2, 4 |
| 2 | 1, 3 |
| 4 | 2, 6 |
| 5 | 3, 5 |
| 7 | 4, 6 |
| 8 | 1, 5 |

Both one-odd children remain prime to 3. They satisfy $3 B_s(z)=64z-2^{6-s}$, so $16z\leq B_s(z)<64z$ for $z\geq5$. The all-even child also preserves the domain and satisfies the growth bound. Each child therefore admits another inverse block.

## Coding, quota, and stopping time

Starting at 5, choose one child per digit, with $0$ selecting $A$ and $1,2$ selecting the smaller and larger exponents. Applying $S^6$ recovers the preceding state. The all-even parity word differs from either one-odd word, and the two one-odd words place the odd input at different offsets. A seed thus determines its last digit and its parent. Repeating gives an injective code at each fixed depth $d$, with $3^d$ distinct seeds.

Forward iteration retraces the chosen blocks in reverse, using at most one odd input per six steps until it reaches 5. From 5 the shortcut orbit is $5,8,4,2,1,2,1,\ldots$. There are no successive odd inputs on this tail, so each six-step block of the tail has at most three odd inputs. The root lies on a six-step block boundary. A prefix of length $1200k$ consists of $200k$ complete blocks, each with at most three odd inputs. This gives the bound for every $k$, whether the prefix ends before or after reaching 5.

Each all-even block uses six ordinary steps. Each one-odd block uses seven, since its odd shortcut takes two ordinary steps. Within a one-odd block, the states before the odd shortcut are at least $y$, and $y\geq3$ since $z\geq5$. The states after the odd shortcut are at least $z$, and the extra ordinary state is $3y+1>1$. The all-even block stays at least $z$. The ordinary first hit of 1 therefore occurs only after the entire block sequence and the terminal orbit $5,16,8,4,2,1$, reaching it at exactly $6d+j+5$. There are $\binom{d}{j}$ ways to select the positions of the $j$ nonzero digits and $2^j$ ways to fill them. Injectivity turns the count into the stated stopping-time distribution. Each child multiplies the seed by at least 16, and each nonzero digit adds a factor of 3 to the left side of the upper size inequality. Multiplying the block inequalities gives the claimed bounds. In particular, $\tau(n)\leq7\log_{16}(n/5)+5$ on this family.

## Lean verification

GitHub Codespaces compiled the standalone proof with Lean 4.33.1 at toolchain commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`. The kernel reports `[propext, Quot.sound]` for every public theorem listed in the audit. The eight theorems cover the shortcut clock, quota, exact ordinary first hit, injectivity at a fixed depth, both size estimates, and the ordinary stopping-time bound. [Lean source](Solution.lean) · [Kernel axiom report](AXIOMS.txt)

Run from this directory in Codespaces.

```sh
lean +leanprover/lean4:v4.33.1 -o Solution.olean Solution.lean
LEAN_PATH=. lean +leanprover/lean4:v4.33.1 Audit.lean
```

## Relation to inverse-tree estimates

Crandall’s Lemma 5.2 uses the same two admissible exponent choices in every six consecutive exponents. Applegate and Lagarias use weighted counts of leaves in inverse trees to control trajectory lengths and odd-step proportions. Borgatta proves a logarithmic clock for inverse-tree cuts from feasible Krasikov–Lagarias rows. Younso studies joint shortcut time and odd-count bounds for passage to a floor. The results here use the same classical reverse arithmetic and synchronize the choices with an all-even third branch at a common six-step boundary. The synchronization makes the quota hold for every specified prefix of each coded seed and gives a stopping-time distribution from the code weights. [Crandall, Lemma 5.2](https://www.ams.org/mcom/1978-32-144/S0025-5718-1978-0480321-3/S0025-5718-1978-0480321-3.pdf#page=6) · [Applegate and Lagarias](https://arxiv.org/abs/math/0103054) · [Borgatta](https://rstation.ai/problems/collatz/papers/220/v1) · [Younso](https://hexagonmath.org/pdf/2612.01860v1)

**AI assistance.** OpenAI Codex assisted with the mathematical investigation, exposition, and Lean formalization.
