# QIEU conjectures for Left to Solve
Proposed by Ilakkuvaselvi Manoharan (@ilakkmanoharan), 19 December 2026. AI-assisted drafting and computational investigation. Two independently reviewable research proposals derived from QIEU-03, QIEU-08, QIEU-17 and QIEU-22. Neither is a proven theorem; neither establishes an informational ontology of the universe. A focused literature search found related methods, but novelty and open status require independent review.

## QIEU-C01 — Restricted base-5 self-similarity of quantum-walk return valuations
Field: Mathematics (number theory, combinatorics, quantum walks).

### Exact statement
Define finitely supported integer sequences A_t(x), B_t(x) for t >= 0, x in Z by A_0(x)=1 if x=0 and 0 otherwise, B_0(x)=0, and
A_(t+1)(x)=3 A_t(x-1)+4 B_t(x-1),
B_(t+1)(x)=3 B_t(x+1)-4 A_t(x+1).
For n >= 1 let N(n)=A_(2n)(0)^2+B_(2n)(0)^2, and v(n)=v_5(N(n)), taking v_5(0)=infinity. The physical return probability is N(n)/25^(2n), since each coin update has denominator 5 in amplitude.

Conjecture: for every integer k>=1 and 1<=n<5^k/2, v(n) is finite and:
v(5^k+n)=v(n),
v(3*5^k+n)=v(n)+2,
v(4*5^k+n)=v(n)+2.
Prove or find a counterexample. In particular, the restriction on n is essential in this formulation.

### Evidence and failure of stronger version
Computed the recurrence in Z/(5^14)Z through n=3124. Every tested squared norm was nonzero modulo 5^14, hence its integer 5-adic valuation is recovered exactly. All 1,164 restricted identities for k=1,2,3,4 pass. Maximum observed valuation is 12. The unrestricted identity v(5^k+n)=v(n) fails at k=4,n=313 (6 versus 8), and n=314 (11 versus 10). Thus this is a revised conjecture, not an extrapolation of an already disconfirmed unrestricted rule. The code uses int64 residues with small coefficients (intermediate values safely within range), and Python unbounded integers when squaring.

### Approach and verification
Express the return amplitudes using coefficients of the Laurent polynomial matrix [[3z,4z],[-4/z,3/z]] raised to 2n. Connect with binomial or Legendre polynomial expressions; examine p-adic recursions and digit carries. A universal proof should specify the digit conditions and protect against additional cancellation of equal-order amplitude squares. A verifiable counterexample supplies explicit k,n and exact nonzero residues establishing different valuations. Lean can define a finite coefficient recurrence over integers and formalize valuation properties; no proof of the conjecture has been supplied.

### References
Kiumi, Konno, Tamura, Return probability of quantum and correlated random walks (2022): https://arxiv.org/abs/2203.07674
Related source (not a claim that this precise valuation conjecture appears there). The conjecture was formulated during the QIEU follow-up on 19 December 2026. Its open status and originality have not been independently established.

## QIEU-C02 — Existence and strict anomalous transport exponent for a fixed Fibonacci quantum walk
Field: Physics (mathematical physics, quantum walks).

### Model and measurable quantity
Let alpha=(sqrt(5)-1)/2 and w(x)=floor((x+1)alpha)-floor(x alpha) in {0,1} for each integer x. For w(x)=0 use (u_x,v_x)=(3/5,4/5); for w(x)=1 use (12/13,5/13). Define the two-component quantum walk U=C followed by a conditional shift on l2(Z; C^2), with coin C_x=[[u_x,v_x],[-v_x,u_x]]. The + component shifts one step right, the - component shifts one step left. Initially psi_0(0)=(1,0), and psi_0(x)=0 elsewhere. Write psi_t=U^t psi_0 and P_t(x)=|psi_t,+ (x)|^2+|psi_t,- (x)|^2. For integer T>=1 let
M_2(T)=(1/T) sum_{t=1}^T sum_{x in Z} x^2 P_t(x).
Conjecture: the limit beta_2=lim_{T->infinity} log M_2(T)/(2 log T) exists and lies strictly between 0 and 1. Stronger numerical target (not independently established): certify or rule out beta_2 in [0.70,0.85].

### Motivation and present evidence
Fibonacci quantum walks are a known class of systems with anomalous transport; existing transfer-matrix methods give general transport estimates, and the particular model above defines a fixed quantitative target. The question here is the existence and value/bounds of this specific initial-state, Cesaro second-moment exponent, rather than the already-known existence of anomalous transport in some Fibonacci models. A floating-point simulation through T=8192 using exact floor computations for the Fibonacci word produced the following estimates for half the successive dyadic logarithmic slopes:
T=256: 0.737568; 512: 0.739811; 1024: 0.746329; 2048: 0.754123; 4096: 0.753070; 8192: 0.756165.
The final M_2 is approximately 199182.60884, norm approximately 1.000000000000697. Finite-time slopes do not establish the limit; the calculation is numerical evidence, not a certificate.

### Verification contract
A proof of existence with strict lower and upper bounds away from 0 and 1, or a rigorous disproof, settles the primary conjecture. A certified enclosure of beta_2, if it exists, would settle the stronger numerical target; a finite numerical fit does not count. Appropriate approaches include CMV reduction, transfer matrices and trace-map estimates for the specified coins, with explicit control of the effect of the chosen initial state and Cesaro averaging. Prove the transfer-matrix bounds and derive the moment asymptotics, or establish unequal liminf and limsup. This is not a claim about physical spacetime or a revision to tested quantum mechanics.

### References
Damanik, Fillman, Ong, Spreading Estimates for Quantum Walks on the Integer Lattice via Power-Law Bounds on Transfer Matrices: https://arxiv.org/abs/1505.07292
Related literature on Fibonacci walk transport, not a source claiming this exact numerical target remains open. Formulated in the QIEU follow-up on 19 December 2026; independent novelty/open-status checking is still required.
