# Quantum Information Excitation Universe (QIEU)

## Emergence of Matter, Energy, Geometry and Life from Interacting Quantum Information

**Proposed framework by Ilakkuvaselvi Manoharan (Ilak)**  
LemmaPilot research program | Theoretical research manuscript, version 0.1 | December 2026

**Status:** speculative foundational hypothesis, with independently checkable finite-model mathematical results. Not peer reviewed; not a demonstrated theory of quantum gravity or biological consciousness.

## Abstract

The Quantum Information Excitation Universe (QIEU) hypothesis proposes that the physical universe may arise from the dynamical organization of quantum information. Inspired by the distinction between a computer game's binary substrate, its computational rules, and its rendered objects, QIEU explores an analogous distinction between fundamental quantum degrees of freedom, their interactions, and the effective objects accessible to physical observers. The hypothesis interprets waves as collective propagating excitations, particles as persistent organized modes, invariant mass as rest energy rather than a count of qubits, and geometry as a candidate emergent structure associated with correlations and causal relationships. It also investigates whether physical records provide a mathematically precise meaning of rendering and whether biological systems can be understood as higher-level information processors within the same substrate.

We develop a finite quantum-information graph model, propose testable mathematical reductions, and organize the research into 22 modules spanning quantum dynamics, effective fields, geometry, relativity, gravity, measurement, branching, biological information, computational complexity, and experimental distinguishability. The manuscript provides definitions, conditional results, analytic proofs, counterexamples, research conjectures and executable Lean 4 certificates for discrete or symbolic subproblems in every module. The certificates deliberately distinguish a verified mathematical statement from the unverified physical assumptions required to interpret it. The major unresolved objective is to derive realistic continuous spacetime, Lorentz invariance, gauge matter, and gravitational dynamics from a common microscopic model without assuming the desired laws in advance. The framework is intended as a reproducible research agenda, not established evidence that the universe is a computer, that DNA chooses quantum branches, or that conscious observation generates physical reality.

**Keywords:** quantum information, qubits, tensor networks, quantum cellular automata, quantum fields, emergent spacetime, invariant mass, quantum measurement, decoherence, observer consistency, quantum biology, Lean 4, formal verification.

## 1. Motivation: from a shared game engine to physical information

A rendered video game is a particularly useful engineering analogy. Its trees, oceans, characters and light are not individually fundamental objects at the level of the electronics. Binary data, state transitions, geometry descriptions and rendering algorithms generate their representations. Different players can share a world state and rules while receiving distinct local views. Objects may be represented compactly and evaluated only when needed. The game's underlying computations, however, are implemented by actual physical hardware; the analogy alone cannot explain what implements the universe.

QIEU reverses the usual direction of explanation. Standard quantum theory assigns quantum states to physical systems. The proposed ontology asks whether fundamental quantum degrees of freedom and their relations could instead be sufficient to generate the effective systems themselves. A particle is then analogous to a repeatedly identifiable pattern rather than a separate primitive object. A wave is a propagating change in a pattern; energy measures its dynamical cost or generator; matter is structured excitation. The poetic phrase “the dance of qubits” captures this idea, but does not supply a Hamiltonian, physical units, a measurement theory or an experimental prediction. These are the tasks of the mathematical program.

The analogy has three importantly different layers:

- **Shared substrate:** a joint quantum state, a specified algebra of observables, and interactions. These are the candidate physical primitives.
- **Effective world:** coarse-grained fields, stable excitations, energy and causal geometry. Deriving this layer is the central physics problem.
- **Observer access:** physical instruments and organisms record and interpret some of the available information. Different access maps can produce different perspectives of a common physical system.

Rendering in this paper means acquisition of a physical record, not the claim that an object appears only when watched by a conscious person. A photon scattered from an unobserved object, a chemical reaction, or an environmental interaction can create records. A literal lazy-rendering mechanism must make quantitatively distinguishable predictions or remain an analogy. The hypothesis does not presume an external programmer, a computer outside the universe, or privileged human observers.

## 2. Foundational principles and their research obligations

### P1. Information primacy (QIEU-01, 08, 21)

Quantum information is proposed as the fundamental substrate. The minimal mathematical input is a state space, observable algebra and dynamical law. A qubit is a two-dimensional quantum degree of freedom, not a tiny physical pellet. A 2-dimensional factor is convenient; higher-dimensional local factors or algebraic degrees of freedom may ultimately be needed. The research obligation is to justify the factorization and its physical meaning, not merely rename ordinary matter “qubits.”

### P2. Interaction (QIEU-02, 05)

Physical dynamics are hypothesized to arise from interactions among fundamental degrees of freedom. A local rule can constrain causal influence and conserve selected charges. Define the admissible operators and derive their consequences. A gate sequence is a model of dynamics, not proof an external clock exists. If the graph itself changes, both edge and matter degrees of freedom must participate consistently.

### P3. Excitation (QIEU-03, 07, 08)

Waves, signals and fields are proposed to arise as collective modes. In quantum field theory, particles are excitations of fields; QIEU asks whether those fields can themselves be emergent. The operational tests are dispersion, propagation, polarization and interactions. Phase vibrations are not all literal motion through space, particularly if space is an emergent quantity.

### P4. Matter emergence (QIEU-04, 07)

Persistent patterns may define effective particles. Stability must be quantified: an exact eigenstate, an energetically protected band, a topological defect or a sufficiently long-lived resonance. Localized motion is distinct from a stationary bound state, and a toy dark mode is not an electron. A viable theory must recover particle statistics and empirical scattering.

### P5. Mass emergence (QIEU-05, 06, 11)

Mass is hypothesized to arise from nonzero invariant rest energy in organized configurations. The number of qubits alone cannot determine mass. Different states of the same register can have different energies, and massless excitations carry energy. The rest-frame dispersion relation and effective relativistic symmetry must be established before identifying an energy gap with physical invariant mass.

### P6. Geometry emergence (QIEU-09, 10)

Space and distance are proposed to emerge from correlations, information propagation or graph connectivity. Correlation is not identical to spatial proximity: highly entangled systems may be far apart. The research must construct metric candidates, validate dimension and topology, and distinguish kinematic embedding from dynamical geometry.

### P7. Gravity emergence (QIEU-12, 13)

The relationship between energy and geometry may generate gravity. A successful derivation must recover a metric with Lorentzian signature, a universal coupling to stress-energy, the equivalence principle, appropriate gravitational degrees of freedom and Einstein's equations in a controlled limit. An imposed curvature-energy rule would be a model assumption, not a derivation.

### P8. Rendering (QIEU-14, 15)

Observable records arise through interactions and measurements. Quantum measurement theory provides precise probabilities and state-update maps. Observer-dependent rendering is treated as a quantum instrument followed by classical processing. Measurement does not mean tensor creation, and local perception is distinct from a fundamental collapse postulate.

### P9. Biological emergence (QIEU-18, 19, 20)

DNA and organisms are higher-order biochemical information structures. DNA is not a complete atom-by-atom blueprint; development depends on cellular machinery, physical interactions, environment, regulation and history. Quantum biology motivates experiments on specific processes, but does not establish whole-cell coherent quantum computation.

### P10. Observer relativity (QIEU-15, 16, 20)

Observers have different sensory, memory and computational capabilities. They may have different reduced states and interpret records differently, while jointly agreeing about appropriately shared classical records. The model does not authorize observers to select arbitrary outcomes or control a multiverse through biological information.

### P11. Branching (QIEU-17)

Decoherence permits a useful approximate representation of histories as branches. Superposition is a feature of quantum mechanics; the literal existence of multiple worlds is interpretive. A finite history tree can be mathematically analyzed, but the count of all physical worlds and any particular observer's branch membership are not determined by this abstraction.

### P12. Universality (QIEU-01 through 22)

A common class of quantum rules might generate diverse effective phenomena. Universality requires more than the ability of a quantum computer to simulate other systems. The same calibrated microscopic model should produce multiple independently measured macroscopic quantities, with quantified approximation errors, rather than fitting a new rule for each phenomenon.

## 3. Mathematical architecture and assumptions

### 3.1 State, amplitudes and tensors

For a finite labeled vertex set V with N vertices, choose a local Hilbert space Hᵥ = ℂ². The joint space is H = ⊗ᵥ Hᵥ, with computational basis indexed by N-bit words. A pure state is a normalized complex vector:

$$|Ψ⟩ = Σ_{x∈{0,1}^N} c_x |x⟩,   Σ_x |c_x|² = 1.$$

A mixed state is a positive semidefinite operator ρ with trace one; a pure state has ρ = |Ψ⟩⟨Ψ|. Operators acting on these factors can be represented by tensors of components. Tensor products describe composite spaces; contractions implement sums over shared indices. Entanglement occurs when a pure composite state cannot be written as a tensor product of subsystem states. A tensor is a mathematical representation, not necessarily a material primitive. A tensor can describe a state before any measurement and an observed field after measurement.

A tensor network is a factorization of a high-order array into linked lower-order tensors. For example, a one-dimensional matrix-product state has amplitudes Tr(A₁[x₁] ··· A_N[x_N]) under periodic boundary conditions. Its bond dimension bounds the Schmidt rank across a single open-chain cut. Different networks may represent the same state; network connectivity therefore cannot automatically be identified with physical geometry.

### 3.2 Two alternative microscopic models

**Model A: fixed interaction graph (baseline).** Let G = (V,E), with a finite undirected graph and local matter states. Specify a Hermitian Hamiltonian H = Σ_X h_X for terms supported on small subsets X, or a discrete unitary update U composed of local gates. Time and microscopic adjacency are inputs in this baseline; demonstrating emergent *macroscopic* fields on it does not derive fundamental spacetime.

**Model B: dynamical information graph (open extension).** Give each potential undirected link its own two-state degree of freedom, interpreted in a designated basis as absent or present. For N labeled vertices, there are N(N−1)/2 link factors. The total space is H_vertex ⊗ H_link. A candidate energy is H_link + H_matter + H_coupling; edge-changing operators must be Hermitian, or form unitary steps. The model could suppress high-degree configurations and favor local motifs. It is inspired by quantum graphity [1], but neither the existence nor uniqueness of a low-dimensional continuum phase is assumed.

The choice of basis “edge present” is itself an interpretive modeling decision. If relabeling is not physically observable, a proper gauge-invariant space or quotient is required. Graph superposition is not automatically a superposition of observable classical universes.

### 3.3 Energy, time and physical units

A time-independent Hamiltonian generates unitary evolution U(t) = exp(−iHt/ℏ). Its eigenvalues have units of energy; energy differences generate frequencies ω = ΔE/ℏ. A discrete update has a dimensionless eigenphase. Relating it to energy requires an update interval τ, a branch of the logarithm, and a controlled limit. One cannot obtain absolute masses or seconds from a bare bit count. In formulas for toy models, units are sometimes chosen so ℏ = c = 1; their restoration must be explicit when comparing experiments.

### 3.4 What is being proved?

We use three distinct levels:

- **Established mathematical result:** a result of conventional quantum theory, geometry or probability under stated assumptions. Analytic derivations below are included to explain the relationship to QIEU.
- **Verified finite certificate:** a theorem compiled by Lean 4. The source uses exact integer or natural arithmetic, finite logical structures and abstract maps; it has no unproved placeholders. These certificates do not formalize the entire complex Hilbert-space treatment.
- **Open QIEU conjecture:** a physical emergence claim or a mathematical problem that remains unresolved. A theorem conditional on an assumption does not establish the assumption. An experiment is needed to validate its physical interpretation.

The following modules give definitions, derivations, exact supporting certificates, failure modes, and concrete next steps.

## QIEU-01. Fundamental quantum information graph

**Problem.** Can a common quantum state and relational structure supply all effective degrees of freedom without assuming preexisting physical particles?

**Definition.** A finite quantum-information graph is (V, E, {Hᵥ}, ρ, H), where V is a finite set, E contains admissible interaction edges, ρ is a state on the tensor product, and H is a Hermitian generator. An edge is an admissible interaction, not necessarily entanglement. An entanglement edge, if defined via a threshold, is state dependent. These are two different graph constructions.

**Theory.** The dimension of H is 2ᴺ because every vertex has two basis states and a tensor product multiplies dimensions. The state may require 2ᴺ complex amplitudes, although physical rays identify global phase and normalization constrains amplitudes. Joining disjoint graphs gives a tensor product state space independent of whether the eventual state is entangled. The Bell state (|00⟩ + |11⟩)/√2 cannot be factored: for product amplitudes ac, ad, bc, bd, the determinant ac·bd − ad·bc is zero; for the Bell state the determinant is 1/2. This difference is genuine, not a consequence of merely drawing an edge.

**Theorem 1 (configuration compositionality).** Concatenating basis words a of length n and b of length m gives a word of length n+m whose restrictions recover a and b. Proof: indices less than n read the first word; indices n+j read the second, since j=(n+j)−n. Thus the concatenated encoding is injective. A converse follows by restricting any word to these two segments.

**Lean result.** q01_left_restriction and q01_right_restriction verify the two inverse restrictions using finite indices. q01_bell_not_product verifies the integer-numerator determinant obstruction for the unnormalized Bell pattern. It is not a general complex entanglement classifier.

**Open conjecture.** There exists a vertex/edge algebra and a distinguished family of states whose low-energy physics admits an effective continuum with local degrees of freedom. Define permutation-invariant observables, quantify spectral gaps and compare fixed graphs to dynamical graphs. A counterexample is a highly connected graph with no useful low-dimensional locality. Do not equate all quantum degrees of freedom with a single preferred basis.

## QIEU-02. Local quantum interaction rules

**Definition.** A depth-one layer is a product of unitary gates acting on disjoint vertex subsets. If all supports have graph diameter at most r, define r-local propagation. A continuous alternative is finite-range H = Σ_X h_X, with bounded local terms. These two alternatives have different exact propagation properties.

**Theory.** For a unitary U, ρ′ = UρU† preserves positivity and trace. Disjoint gates commute because they act on distinct tensor factors. In the Heisenberg picture, an observable A evolves to U†AU. Gates disjoint from A cancel; gates intersecting its support enlarge the support by no more than r per layer. After t layers it lies within the tr-neighborhood. Consequently, a change outside the backward causal cone cannot change that local observable. Continuous Hamiltonian dynamics instead generally has small tails, described by Lieb-Robinson bounds in suitable spin systems [2]. It is incorrect to infer exact zero influence from a continuous-time approximation.

**Theorem 2 (exact one-dimensional causal cone).** Let a path move at most one integer site per update. After t updates from x to y, x−t ≤ y ≤ x+t.
Proof: at t=0, y=x. If the bound holds at step t, then z∈[y−1,y+1] is in [x−(t+1), x+(t+1)]. Induction completes the claim. The bound is sharp: repeated right moves reach x+t.

A concrete gate is the Hadamard transform H₂ = (1/√2)[[1,1],[1,−1]]. For real amplitudes a,b, the unnormalized output squared norm is 2(a²+b²); division by √2 restores the norm. Applying the unnormalized transform twice returns (2a,2b).

**Lean result.** q02_light_cone implements the reachability induction; q02_hadamard_norm and q02_hadamard_twice verify exact integer algebra for the real-amplitude gate. These are not a formal proof of the full quantum circuit support theorem.

**Research tasks.** Define finite complex matrices and tensor embeddings, verify unitary gates, derive support bounds for general graphs and compare continuous and discrete propagators. Test whether graph update rules preserve a finite effective speed. A fundamental preferred time step would need to be hidden or recovered consistently in QIEU-11.

## QIEU-03. Emergence of propagating waves

**Definition.** A propagating mode is a solution of the microscopic update with a translating or spreading amplitude envelope. A single-excitation sector of N two-level sites is spanned by the N vectors with exactly one excitation. For an infinite uniform 1D chain, use square-summable amplitudes ψⱼ and Hψⱼ = εψⱼ − J(ψⱼ₊₁+ψⱼ₋₁), with real on-site energy ε and hopping energy J.

**Theory.** Set ψⱼ(t) proportional to exp[i(kja−ωt)]. Substituting in iℏ∂ₜψ=Hψ gives

$$E(k)=ℏω(k)=ε−2J cos(ka),   v_g=(2Ja/ℏ)sin(ka).$$

The group velocity is the derivative of energy with respect to ℏk; its magnitude is bounded by 2|J|a/ℏ. This shows how a wave law can arise from a local interaction rule. It is not a relativistic dispersion relation in general. A localized packet is a superposition of Fourier modes, so a nonlinear dispersion causes packet spreading. The whole state does not have to be classically oscillating: observable oscillations involve interference between distinct phases.

**Theorem 3 (exact ballistic shift).** Define U f(x)=f(x−1) on an integer lattice. Then Uᵗ f(x)=f(x−t). Proof by induction: U applied to the t-step function subtracts one more site. On ℓ²(ℤ), U is unitary, because the change of index preserves the norm; it has inverse shift in the opposite direction.

**Lean result.** q03_traveling_wave proves the exact shift identity for integer-valued functions. It is a discrete propagation certificate, not a proof that the universe uses this shift or that all signals move at light speed.

**Research tasks.** Numerically evolve a Gaussian in a finite periodic chain, estimate its center, group velocity and width, and compare with the dispersion relation. Add coin states or interacting excitations. Distinguish phase velocity, group velocity and information-front velocity. Fit spectral observables without introducing an arbitrary new rule for each wave type.

## QIEU-04. Stable localized excitation patterns

**Definition.** A localized excitation is a normalized state concentrated on a bounded region of a graph, relative to a reference state. A stationary localized eigenmode satisfies Hψ=Eψ and retains its position probabilities under unitary time evolution. Approximate stability can be quantified by leakage 1−⟨ψ|P_R|ψ⟩ over a specified time window.

**Example.** Take a three-site star with center c and two leaves a,b; equal hopping J connects each leaf to c. In the ordered basis (c,a,b), its adjacency action is (α,β,γ) ↦ (β+γ,α,α). The normalized antisymmetric state ψ=(0,1,−1)/√2 has zero amplitude at the center and Hψ=0. The two amplitudes cancel. If the star is connected to another graph only through its center, this eigenmode remains dark to the attached graph under the same linear hopping assumptions.

**Theorem 4 (compact dark eigenmode).** For every amplitude a, the vector (0,a,−a) is in the kernel of the star adjacency operator. Proof: the center receives a−a=0, and both leaves receive zero. Thus a nonzero vector supported on the leaves is an exact eigenmode. Evolution multiplies an eigenmode of energy E by exp(−iEt/ℏ), preserving its probability distribution.

**Lean result.** q04_dark_mode verifies the kernel identity for exact integer amplitudes. Normalizing a nonzero vector and taking the complex exponential are analytic steps not encoded in this certificate.

**Interpretation and failure mode.** Persistence can come from destructive interference, spectral gaps or topology. The dark example is a fragile bound state if its two hoppings cease to be equal. It does not show a nonzero invariant mass, fermionic statistics, or realistic particle scattering. Perturbation robustness is a separate quantitative problem.

**Research tasks.** Derive spectral-projector localization bounds, compare exact eigenmodes with metastable resonances, and analyze perturbations. Measure inverse participation ratio Σⱼ|ψⱼ|⁴ and leakage versus system size. Propose a family of mobile, stable excitation sectors that survives coarse graining instead of equating every stationary lattice pattern with a particle.

## QIEU-05. Energy conservation

**Definition.** For time-independent self-adjoint H, define the expected energy E(ρ)=Tr(ρH). Excitation energy is measured relative to a specified ground-state or reference energy. The absolute offset in a finite nongravitational Hamiltonian can be shifted by a multiple of identity without affecting dynamics.

**Theorem 5 (closed-system conservation).** Under ρ(t)=U(t)ρ(0)U(t)† with U(t)=exp(−iHt/ℏ), E(ρ(t))=E(ρ(0)).
Proof: U commutes with H, so cyclicity of the finite trace gives Tr(UρU†H)=Tr(ρU†HU)=Tr(ρH). For a time-dependent H, differentiating gives d⟨H⟩/dt=Tr(ρ∂ₜH); external driving can change energy. Open subsystems can exchange energy even when a suitably closed total system conserves it.

For a discrete update W, exact conservation holds if W†HW=H. This does not hold for every unitary circuit. The eigenphases of a stroboscopic step define quasienergy modulo 2πℏ/τ, not a unique usual Hamiltonian.

**Lean result.** q05_energy_conservation proves that if every discrete update preserves an integer-valued energy, every finite iteration also preserves it. Proof by induction. The premise is an explicit obligation on the update rule, not a derived physical conservation law.

**Research tasks.** For a chosen graph H, express energy as local contributions and derive bond currents from commutators. Investigate energy transfers between graph and matter factors in Model B. Check total probability, expected energy and conserved excitation count separately. In curved spacetime, local covariant conservation is distinct from an always-defined global total energy. Avoid treating information amount, thermodynamic entropy and energy as interchangeable.

## QIEU-06. Emergence of invariant mass

**Definition.** In special relativity the invariant mass of a system is defined by m²c⁴=E²−c²|p|². For a massive state with a rest frame, m=E_rest/c². In a Lorentz-invariant effective field theory a stable particle has a pole at its mass; in a lattice model a nonrelativistic energy gap is not automatically a relativistic mass.

**Theory.** Two counterpropagating photons of equal energy e have total momentum zero and total energy 2e. Their composite invariant mass is 2e/c² even though the invariant mass of each photon vanishes. If they instead travel in the same direction, their composite invariant mass is zero. Thus both the amount of energy and its momentum organization matter; the number of carriers is insufficient.

**Theorem 6 (organization matters).** In c=1 units take two positive energy null momenta (k,k) and (k,−k). Each has invariant square zero, while their sum (2k,0) has invariant square 4k². Proof by direct substitution. For k>0 the composite mass is 2k. This example does not require the photons to form a stable bound particle. Binding energy can reduce a composite rest mass; internal kinetic and field energy can contribute to it. Lattice QCD analysis illustrates this distinction in realistic proton mass [3].

**Lean result.** q06_single_null and q06_counterpropagating verify the exact invariant-square identities in integer units. They do not prove QIEU's microscopic mass origin.

**Open conjecture.** A stable excitation branch of the same QIEU graph Hamiltonian admits a relativistic low-energy dispersion E(p)²=m²c⁴+c²p²+small corrections with m>0. Derive the coefficient m and show its stability under interactions and changes of discretization. Compare masses of multiple modes using one parameter set. If the model supplies only adjustable on-site gaps without a symmetry or interaction derivation, it has not explained mass. Include known Higgs and QCD physics as benchmarks rather than alternatives replaced by an analogy.

## QIEU-07. Particle classification by excitation modes

**Definition.** An excitation sector is a subspace invariant under H. A conserved charge Q is an observable commuting with H. Symmetry labels may include momentum, spin representation, gauge charge and topological quantum numbers. An eigenvector of the joint commuting observables belongs to a labeled sector.

**Theorem 7 (charge-sector invariance).** If [H,Q]=0 and Qψ=qψ, then Q(Hψ)=H(Qψ)=qHψ. Consequently H preserves the q-eigenspace, and so does exp(−iHt/ℏ). This assumes linear operators and a well-defined common domain; finite models avoid domain subtleties.

**Example.** A spin chain with exchange terms σ⁺ⱼσ⁻ₖ+σ⁻ⱼσ⁺ₖ preserves total excitation number N̂=Σⱼ(I−Zⱼ)/2. Each term moves an excitation without changing the sum; a vacuum, single-excitation modes and many-excitation sectors can be analyzed separately. This resembles mode classification, but a spin flip need not correspond to an elementary particle. Identical particles obey statistics determined by the full effective observable/algebraic framework; simply counting excitations does not supply fermion anticommutation.

**Lean result.** q07_sector_invariance verifies the fixed-point sector version Qψ=ψ for abstract commuting maps. The eigenvalue-general linear result above is provided as a conventional proof, not a compiler-verified statement about complex operators.

**Research tasks.** Determine the symmetry group of candidate microscopic rules, decompose the Hilbert space into irreducible representations and compute degeneracies. Characterize exchange phases, superselection, gauge constraints and selection rules. Derive effective particles of different spins and masses from a common dynamics, then calculate scattering. The target, far beyond the present proof, is to reproduce observed gauge symmetries, particle multiplets and interaction strengths. Failure to obtain chiral fermions or unwanted doubling would be a significant obstacle.

## QIEU-08. Emergence of effective quantum fields

**Definition.** An effective field φ(x,t) is a coarse observable on regions of a microscopic model, assigned to approximate locations after a geometry or embedding is fixed. A continuum limit is convergence of suitably scaled observables or correlations as spacing a and step τ tend to zero, with parameters tuned to keep physical quantities fixed.

**Theory.** Start with a discrete wave equation for a scalar variable f(t,x):
f(t+1,x)+f(t−1,x)=f(t,x+1)+f(t,x−1).
With physical spacings τ and a, Taylor expansion of a smooth interpolant yields τ²∂ₜ²f−a²∂ₓ²f plus higher-order terms. Holding a/τ=c yields the wave equation ∂ₜ²f=c²∂ₓ²f at formal leading order. A convergence theorem additionally needs stability, regularity and boundary control. A quantum field requires operator-valued observables, commutation relations, a state and correlation functions, not merely a scalar solution. For example, the free Klein-Gordon equation in a conventional spacetime is (∂ₜ²/c²−∇²+m²c²/ℏ²)φ=0.

**Theorem 8 (exact discrete massless sector).** For any integer-valued f, define pulse(t,x)=f(x−t). Then it satisfies the above discrete wave equation. Substitute: both sides equal f(x−t−1)+f(x−t+1). This is one family of solutions; left-moving profiles also solve the equation.

**Lean result.** q08_discrete_wave proves the identity for all integer coordinates. The continuum Taylor argument and construction of operator-valued quantum fields are not included in the Lean proof. Discrete quantum walks can recover a Dirac equation in suitable limits [4,5], demonstrating a precedent, not validation of the QIEU ontology.

**Research tasks.** Define coarse-graining kernels, correlation functions, scaling of couplings and a norm of approximation. Test a finite chain then extrapolate. Recover canonical commutators, vacuum correlations and Lorentz-covariant field propagation. Investigate interacting limits, renormalization and ultraviolet regularization. A classical wave observed in a simulator is not evidence that a quantum field has emerged.

## QIEU-09. Entanglement-derived distance functions

**Definition.** For a density matrix ρ_A, von Neumann entropy is S(A)=−Tr(ρ_A log ρ_A). For disjoint subsystems A and B, mutual information is I(A:B)=S(A)+S(B)−S(AB). It is nonnegative and includes classical as well as quantum correlation. It is not a pure measure of entanglement for general mixed states.

Choose an undirected candidate graph of admissible relationships and a positive edge length ℓᵢⱼ = ℓ₀ + α/(ε+I(i:j)), with ℓ₀>0, α≥0 and ε>0. Logs or other monotone transforms could be explored, but the units, floors, cutoffs and normalization must be declared. Define d(i,j) as the least sum of lengths along graph paths, zero for i=j, and infinite between disconnected vertices.

**Theorem 9 (metric via path closure).** On a finite connected graph with symmetric strictly positive edge lengths, d is a metric. Positivity implies nonzero distance for distinct vertices because every path contains an edge and there is a positive minimum edge length. Reversal of a path gives symmetry. Concatenating shortest paths from i to j and j to k gives a walk of length d(i,j)+d(j,k); deleting cycles cannot increase length. Thus d(i,k)≤d(i,j)+d(j,k). A direct transform of mutual information alone need not satisfy the triangle inequality.

**Lean result.** q09_triangle checks the triangle proof for natural-valued path lengths with explicit hypotheses that shortest paths are attained, least, and closed under concatenation. Existence and positivity of shortest paths for the full real-weight graph remain separate lemmas.

**Counterexample to naive geometry.** A GHZ state (|000⟩+|111⟩)/√2 has pairwise classical correlations after tracing the third subsystem; those pairs are not Bell pairs. A Bell pair can be shared between distant laboratories. Thus correlation need not imply physical adjacency, and general multipartite entanglement is not reconstructed from pairwise data. A product state has I=0 for every pair regardless of geometric embedding.

**Research tasks.** Compare path metrics, correlation decay, relative entropy and propagation-based distances. Validate against planted graphs with known dimension. Check robustness under local basis changes, partition changes and noise. Use conditional mutual information and multipartite quantities where required. The choice of metric is a candidate definition; derivation of real physical distance requires operational comparison to signal transit and rods.

## QIEU-10. Emergence of spacetime geometry

**Definition.** A family of graphs Gₐ with distance dₐ, spacing parameter a and vertex measure μₐ is said to approximate a metric-measure space when an explicitly selected convergence criterion holds. Candidate notions include Gromov-Hausdorff convergence for compact metric spaces and spectral convergence of graph Laplacians. A spacetime additionally requires temporal or causal structure, not just a Riemannian distance.

**Theory.** Uniform d-dimensional lattice balls have vertex count growing like Rᵈ away from boundaries. A candidate dimension estimate is the log difference of ball volumes divided by the log difference of radii. Another uses a heat-kernel return probability behaving like t^(−d_s/2) over a scale range, yielding spectral dimension d_s. The two dimensions can differ on fractals or irregular graphs. Graph shortest paths on a square grid recover an L1 metric in a simple refinement, not automatically Euclidean rotation invariance.

**Theorem 10 (exact compatible refinement on a line).** An integer grid with coarse coordinates a≤b and a grid with twice as many subdivisions can identify a↦2a, b↦2b. Fine step distance is 2b−2a=2(b−a). Assigning the fine step half the physical length preserves the original distance. Proof uses distributivity and the nonnegative ordering.

**Lean result.** q10_scale verifies the integer refinement identity. It is only one-dimensional consistency, not a proof of an emergent four-dimensional manifold.

**Holographic connection.** In specific semiclassical AdS/CFT settings, entanglement entropy is related to the area of an appropriate bulk extremal/minimal surface, schematically S_A=Area(γ_A)/(4G_Nℏ) in c=k_B=1 units [6,7]. This powerful relation has particular assumptions; it does not imply that arbitrary qubit graphs determine general cosmological spacetime.

**Open conjecture.** A dynamical graph phase of Model B admits a stable macroscopic (3+1)-dimensional Lorentzian geometry. Define a causal-order observable and volume measure, test dimension across scale, compare geodesic distances and spectral modes, and quantify finite-size errors. Distinguish the imposed microscopic graph from the emergent geometry. Successful emergence requires recovering the metric properties and causal structure rather than choosing an embedding that displays them.

## QIEU-11. Emergence of Lorentz symmetry

**Definition.** A Lorentz transformation preserves the Minkowski bilinear form. In 1+1 dimensions with c=1, the invariant is E²−p² or t²−x². In null coordinates u=t+x and v=t−x, the product uv equals t²−x². Boosts rescale the two null coordinates reciprocally.

**Theorem 11 (exact boost identity).** The transformation u′=λu, v′=v/λ for λ≠0 preserves uv by cancellation. A rational nontrivial example is E′=(5E−4p)/3 and p′=(5p−4E)/3 (β=4/5, γ=5/3). Expanding gives (5E−4p)²−(5p−4E)²=9(E²−p²). Division by 9 proves invariance. A discrete implementation on integers requires restricted divisible inputs or rational outputs.

**Lean result.** q11_null_invariant verifies product preservation on an even-null-coordinate sublattice; q11_boost_scaled formally checks the polynomial identity. These verify the algebra of a boost, not invariance of a QIEU Hamiltonian under boosts.

**Continuum construction.** Consider a two-component quantum walk using a conditional shift and a coin R=exp(−imc²τσₓ/ℏ). For a smooth wavefunction and a=cτ, the shift approximates exp(−iτc p̂ σ_z/ℏ). First-order splitting yields a Dirac-like Hamiltonian c p̂ σ_z + mc²σₓ. Anticommutation σ_xσ_z+σ_zσ_x=0 gives H²=(c²p̂²+m²c⁴)I. This is a formal low-momentum limit; convergence of suitable quantum walks has been studied [4], and a discretized walk can retain a preferred lattice frame at high momentum. The coin already contains a mass parameter; deriving it microscopically is QIEU-06's obligation.

**Research tasks.** Determine symmetry restoration as a/physical wavelength→0. Measure direction-dependent dispersion and derive error terms. Test several species for a common invariant limiting speed. Identify observable violations compatible with existing experimental constraints before fitting data. A lattice respecting an exact graph light cone need not be exactly Lorentz invariant.

## QIEU-12. Energy-induced geometric curvature

**Definition.** In a piecewise-flat two-dimensional triangulation of equilateral triangles, the concentrated curvature at vertex v is the angle deficit δᵥ=2π−dᵥπ/3, where dᵥ is its number of incident triangles in a closed triangulated surface. This is discrete integrated curvature, not the four-dimensional Ricci tensor.

**Theorem 12 (local curvature arithmetic).** In units π/3, the deficit is 6−d. Increasing d by one decreases the deficit by one unit. Proof: 6−(d+1)=(6−d)−1. Degree five has positive deficit, degree six zero, degree seven negative. For a closed triangulated surface, Σᵥdᵥ=3F=2E. The total deficit equals (π/3)(6V−3F)=2π(V−E+F)=2πχ, using 3F=2E. This is consistent with the discrete Gauss-Bonnet relation; boundaries need additional terms.

**Lean result.** q12_deficit_difference proves the local unit-deficit identity. It does not derive dynamics, topology or general relativity.

**Candidate coupling.** Let nᵥ be a matter excitation density and dᵥ an emergent local graph coordination. Include a tunable interaction energy κΣᵥ(nᵥ−n₀)(dᵥ−d₀) together with penalties for unfavorable coordination and graph changes. In a classical diagonal sector this can favor particular local degrees near matter; a full quantum model must implement the operators and preserve unitarity. The sign and units of κ dictate a toy response, not Newton's constant. On fixed-topology closed triangulations, the total deficit is constrained: local curvature changes must be compensated.

**Open conjecture.** Integrating out microscopic edge fluctuations yields a covariant effective action for geometry with the leading matter coupling dictated universally by stress-energy. Compare discrete curvature observables, count global constraints and calculate the linear response to a localized source. Check whether sources with the same total stress-energy but different microscopic composition yield the same large-scale geometry. A fitted graph deformation alone does not demonstrate gravitational curvature, attraction or equivalence.

## QIEU-13. Recovery of Einstein field equations

**Definition.** For a Lorentzian metric g, the Einstein tensor G_μν=R_μν−(1/2)Rg_μν. General relativity requires
G_μν+Λg_μν=(8πG_N/c⁴)T_μν.
The metric, curvature, stress-energy and constants must emerge with consistent units. The covariant derivative satisfies ∇^μG_μν=0 (contracted Bianchi identity) and metric compatibility ∇g=0, implying ∇^μT_μν=0 when G_N is constant and nonzero.

**Theorem 13A (conditional consistency).** If geometric and source sides of an equation are equal and the geometric side is annihilated by a divergence operator, then the source is also annihilated. Proof by substitution. This necessary consistency is much weaker than deriving the field equation.

**Lean result.** q13_conservation_constraint verifies that substitution for an abstract divergence into integers. It does not formalize differential geometry, the Bianchi identity or tensor calculus. These are explicit future obligations, not hidden axioms claimed solved.

**Theoretical route.** If a long-wavelength effective action has the form
S_eff=(c³/16πG_N)∫√(−g)(R−2Λ)d⁴x + S_matter + higher-order terms,
with an appropriate boundary term, varying g yields Einstein's equation when higher-order corrections are negligible. This is a conditional derivation from an already selected action. It cannot explain why the graph generates that particular action. A research approach is to derive coefficients by coarse-graining and exploiting symmetry. Another is entanglement equilibrium: Jacobson's thermodynamic and small-ball entropy approaches relate Einstein dynamics to horizon entropy, temperature and stress-energy under specific conditions [8,9]. Those results require physical assumptions beyond arbitrary correlations.

**Open QIEU conjecture.** The same microscopic rule that yields matter and a causal geometry also yields Einstein gravity in a controlled semiclassical limit. Derive an effective gravitational action including corrections, recover Newton's weak-field Poisson equation ∇²Φ=4πG_Nρ_mass and its force law, test gravitational-wave degrees of freedom, ensure conserved stress-energy, and recover universal free fall. Determine G_N and Λ rather than choosing them to fit after the fact. Compare black-hole thermodynamics only after a reliable causal and geometric model exists. No proof of this conjecture is supplied in this manuscript.

## QIEU-14. Quantum measurement as information extraction

**Definition.** A quantum instrument is a family of completely positive maps Iₐ with trace-preserving sum. For a measurement represented by operators Mₐ with ΣₐMₐ†Mₐ=I, outcome probability pₐ=Tr(MₐρMₐ†) and post-selected state ρₐ=MₐρMₐ†/pₐ when pₐ>0. More general instruments can have several Kraus operators per outcome. This provides a precise link between quantum state and classical record.

**Theorem 14 (normalization).** For a density matrix and complete measurement, Σₐpₐ=ΣₐTr(ρMₐ†Mₐ)=Tr(ρ)=1. Positivity ensures pₐ≥0. In a computational-basis measurement of α|0⟩+β|1⟩, p₀=|α|² and p₁=|β|².

Measurement can be modeled by an interaction |0⟩|ready⟩→|0⟩|r₀⟩ and |1⟩|ready⟩→|1⟩|r₁⟩. Linearity maps a superposition to an entangled state. Tracing the apparatus suppresses off-diagonal terms by the record overlap ⟨r₁|r₀⟩. If records are orthogonal, the reduced density matrix is diagonal. This explains local loss of interference, not by itself why one unique outcome is experienced in all interpretations.

**Lean result.** q14_measurement_partition verifies exact additive accounting of binary outcome weights; dividing by their positive total yields normalized probabilities. q14_interference verifies constructive and destructive integer amplitude numerators for a two-path case. These certificates do not derive the Born rule or general instrument theory.

**Distinction from rendering.** A tensor is not what matter becomes when measured. The state before measurement already has a tensor representation. What the measurement produces is a record distributed according to the instrument. A quantum state need not be superposed in every chosen basis, and ignorance of an outcome is not automatically coherent superposition.

**Research tasks.** Formalize positive matrices, trace and measurement completeness in Lean; simulate a qubit plus environment; vary record overlap and compare interference visibility. Specify whether any novel QIEU rendering rule modifies probabilities, coherence, or measurement costs. If it does not, it is an interpretation of normal quantum dynamics.

## QIEU-15. Observer-relative rendering operators

**Definition.** Let a global state ρ live on H_A⊗H_rest. The reduced state of region A is ρ_A=Tr_restρ. Let observer configuration θ include instrument choice, sensory response, memory and a classical processing rule. Define a quantum-to-classical channel
R_θ(ρ_A)=Σₐ Tr(Eₐ^(θ)ρ_A)|a⟩⟨a|,
where the positive operator-valued measure Eₐ^(θ) sums to identity. A subsequent stochastic kernel K_θ(x|a) defines the distribution of perceived or reported output X. Genome and experience may influence θ via biological development; neither is a quantum branch identifier.

**Theorem 15 (local indistinguishability).** If two global states have equal reduced state on A, all POVMs supported on A give the same outcome probabilities. Proof: pₐ=Tr(Eₐρ_A), equal under substitution. Classical postprocessing preserves equality because the same weighted sums are used. Thus accessible information defines equivalence classes of global states relative to a chosen observer.

**Lean result.** q15_access_equivalence verifies the general factorization identity: if access(a)=access(b), the same render map yields equal outputs. It abstracts away matrix positivity and experimental probability; the Hilbert-space theorem above supplies the intended interpretation.

**Engineering analogy.** Shared world state resembles ρ, local views resemble restricted observables, and rendering resembles measurement plus signal processing. An observer's display can report a different color or feature without requiring different physical worlds. A local observer cannot freely select global quantum outcomes. Ordinary quantum theory also does not permit using entanglement alone to send controllable faster-than-light signals.

**Research tasks.** Define observer access via a subalgebra rather than an arbitrary selected tensor factor where gauge constraints complicate factorization. Compare multiple instruments acting on overlapping subsystems. Quantify information loss, perceptual distortions and whether render maps compose consistently. A novel rendering law must preserve no-signalling, known Bell correlations and observed interference unless it predicts a testable deviation. The hypothesis of an on-demand external computation is separate and unverified.

## QIEU-16. Distributed observer consistency

**Definition.** Two observers share a classical record if both couple to the same pointer variable R through readout channels. In an ideal redundant record state,
ρ = Σ_r p_r |r⟩⟨r|_S ⊗ |r⟩⟨r|_A ⊗ |r⟩⟨r|_B.
This is a correlated classical-quantum state in the record basis. It can arise from copying orthogonal records, not arbitrary unknown quantum states (which cannot be universally cloned).

**Theorem 16 (agreement and noise bound).** If observers A and B read R correctly, their reports agree. More generally if P(A≠R)≤ε_A and P(B≠R)≤ε_B, then P(A≠B)≤ε_A+ε_B. Proof: disagreement implies at least one report differs from R; apply the union bound. The bound does not require independence. With independent binary bit-flip readout errors, the exact disagreement probability is ε_A(1−ε_B)+(1−ε_A)ε_B.

**Lean result.** q16_record_consistency verifies exact noiseless equality transitivity. The probabilistic bound is an analytic theorem, not yet Lean-certified here.

**Theory.** In quantum Darwinism, the environment may carry many redundant records of a selected pointer observable [10]. Observers can access different fragments yet obtain compatible information. This is analogous to replicated read models in distributed systems, except quantum records are correlations created by physical interactions, not arbitrary server snapshots. Noncommuting observables cannot all be simultaneously copied as classical definite values. Different spacelike measurement choices and contextuality impose constraints stronger than simple record equality.

**Research tasks.** Define redundancy using mutual information between system and environment fragments; quantify the fragment fraction needed to recover a specified amount of classical information. Simulate redundant pointer records with tunable noise and check disagreement statistics. Include changes in time, stale records and incompatible observations. Formalize a union-bound lemma over finite probability distributions. Inter-observer consistency is evidence of accessible shared records, not proof of a single global classical hidden-variable state.

## QIEU-17. Fractal quantum branching structures

**Definition.** A history of n binary measurements is a word s∈{0,1}ⁿ. The prefix relation forms a rooted tree. In a decoherent-histories formulation, a sequence of projectors at given times defines a chain operator C_s. The decoherence functional D(s,t)=Tr(C_sρC_t†) determines whether interference between histories can be neglected. Diagonal weights are probabilities only when the relevant consistency conditions hold.

**Theorem 17 (binary branch count).** The complete binary tree has 2ⁿ leaves at depth n. Proof: depth zero has one leaf. Every leaf has two children, so L(n+1)=2L(n), yielding L(n)=2ⁿ by induction. Branches of probability zero can be excluded; branch weights are generally unequal. For independent identical binary outcomes with probabilities p and 1−p, a specific word containing k ones has probability pᵏ(1−p)ⁿ⁻ᵏ; the total probability over all words equals (p+1−p)ⁿ=1 by the binomial theorem.

**Lean result.** q17_branch_count verifies the leaf-count recurrence and closed form exactly. It does not count physical universes or prove decoherence.

**Fractal extension.** Embed infinite binary histories into a metric space with ultrametric d(s,t)=r^L for distinct histories, where 0<r<1 and L is their common-prefix length. The longest common prefix satisfies L(s,u)≥min(L(s,t),L(t,u)), implying d(s,u)≤max(d(s,t),d(t,u)). Under uniform branch scaling, covering at scale rⁿ requires 2ⁿ cylinders; the associated box dimension is log 2/log(1/r). Unequal conditional probabilities generate a nonuniform measure; one can study multifractal Rényi dimensions if scaling limits exist.

**Interpretation.** This relates to LemmaPilot's earlier tree and fractal explorations by common mathematical structure, not by a demonstrated relation between number-theoretic iterations and quantum mechanics. The many-worlds interpretation assigns significance to decohering branches, but conventional interference observations do not uniquely prove it. The basis, coarse-graining, decoherence threshold and temporal resolution affect a branching description. No evidence in this model establishes a hereditary branch key.

**Research tasks.** Calculate D(s,t) for a few qubits and environmental ancillas; retain histories only when off-diagonal terms are sufficiently small. Compare weighted and unweighted dimensions and formalize ultrametric and normalization lemmas. Investigate robustness under measurement refinements, and clearly separate a history-space metric from spacetime distance.

## QIEU-18. Recursive quantum self-organization

**Definition.** A coarse-graining map C transforms a fine description into a coarse one. A refinement map R gives one fine representative of each coarse state. Ideally C∘R=id on the modeled coarse space. Then P=R∘C is a projection on fine descriptions, not necessarily a physically realizable reversible evolution. Real quantum coarse-graining may be a partial trace or channel and lose information.

**Theorem 18 (idempotent coarse representation).** If C(R(c))=c, then P(P(x))=R(C(R(C(x))))=R(C(x))=P(x). Proof by substituting the section property. This is a reusable abstraction result: a stable coarse description is not repeatedly changed by the same projection. It does not prove physical self-organization.

**Lean result.** q18_coarse_idempotence proves the equality for arbitrary types and maps, with the required section property as an explicit hypothesis.

**Theory.** Renormalization iteratively changes scale, often with rescaling of couplings. A fixed point K*=F(K*) under a renormalization transformation can explain universal large-scale behavior. Linearizing F near a fixed point classifies relevant and irrelevant perturbations. This is not the same as idempotence of a single coarse map. In a quantum many-body system, tensor networks can compactly represent correlations; scale-dependent networks can encode multiscale structure and entanglement. A closed unitary universe preserves global von Neumann entropy, although subsystems can become entangled and their reduced entropy can increase. Biological and thermodynamic self-organization in open systems requires energy and material exchange.

**Research tasks.** Choose block-spin or tensor-network coarse-graining, specify lost information and reconstruction errors, and iterate on two candidate microscopic dynamics. Monitor correlation length, entropy, defect densities and stability. Identify a candidate fixed point and quantify approach rates. Determine whether diverse initial conditions converge in coarse observables without asserting global unitary convergence to a single state. Explicitly demonstrate where irreversibility enters: tracing, averaging, environmental coupling or a thermodynamic limit.

## QIEU-19. Biological information emergence

**Definition.** Biological information refers here to molecular sequences, regulatory states, signals and feedback that influence functional behavior. A genetic sequence is a word over {A,C,G,T}, with raw alphabet capacity two classical bits per base if bases are uniformly encoded. Its functional and thermodynamic information are distinct from this raw capacity. A reaction network specifies species counts x and stoichiometric vectors ν_r, with rates determined by appropriate chemical or biochemical models.

**Theory.** DNA is transcribed into RNA; some RNA is translated into protein, while other RNA has regulatory or structural functions. Proteins fold and interact, membranes constrain transport, metabolism supplies energy and regulatory networks modulate expression. Biological organization is driven and history-dependent. A small genome can help generate a complex organism through repeated rules, feedback and interactions rather than explicitly enumerating every atomic position. That is analogous to generative software, but development is not just deterministic code execution.

**Theorem 19 (reaction accounting).** Consider A→B with k reaction events and initial nonnegative counts a,b, where k≤a. The update gives (a−k,b+k). Total count remains a+b because −k+k cancels. Generalize to a stoichiometric matrix N: if a conservation vector w satisfies wᵀN=0, then wᵀ(x+Nξ)=wᵀx for any admissible reaction extent ξ. This models conserved molecular moieties, not an assertion that total species count is conserved for arbitrary chemical reactions.

**Lean result.** q19_reaction_conservation checks the one-reaction count theorem over natural numbers and the nonnegativity premise. The chemical energetics and general matrix version remain unformalized.

**Quantum biology.** Electron and proton tunneling, spin-dependent chemical reactions, and light-harvesting processes motivate investigation of particular quantum effects [11]. A quantum chemical mechanism does not imply coherent universal computing by a whole DNA strand or cell. Noise, environmental timescales and actual controls must be considered. QIEU needs an experimentally justified bridge from microscopic dynamics to chemical kinetics and genetic information.

**Research tasks.** Analyze one well-defined reaction subsystem using a small open quantum model; derive or fit a reaction rate and compare to a classical kinetic model. Coarse-grain into a reaction network and audit conserved quantities, free-energy consumption and measurement uncertainty. Separate thermal effects, ordinary quantum chemistry and any novel mechanism. Do not infer biological complexity from qubit count alone.

## QIEU-20. Genetic information and observer configuration

**Definition.** Let observer configuration θ=F(G,E,D,H), where G denotes genome, E environment, D developmental and epigenetic state and H history. Define a sensory channel S_θ: physical stimuli→probability distributions over sensor records, followed by neural processing and reporting. This is an abstract functional model, not a claim about a complete gene-to-perception map.

**Theory.** Different organisms can observe the same physical environment through different sensory channels. Humans sample a limited range of optical radiation; other species can sense ultraviolet, infrared-associated heat, or acoustic echoes. Sensors transduce physical signals into local biochemical/electrical states. Variation in sensory machinery can affect the resulting record; identical genome segments need not imply identical experience, because development, environment and memory also matter.

**Theorem 20 (non-injective observer map).** Consider a toy two-bit genome (g₁,g₂) and a sensor mapping s(g)=g₁. The two distinct genotypes (0,0),(0,1) produce identical outputs. Therefore the sensor map is not injective and cannot serve as a unique identifier of an underlying world. Proof by explicit witnesses. The result illustrates why biological configuration is insufficient in general to identify a global physical state.

**Lean result.** q20_noninjective_sensor checks the distinct input pair and equal output. It is an example of information loss, not an empirical statement about a specific gene.

**Open branch-selection hypothesis.** A stronger QIEU proposal might posit a map B from biological configurations and quantum histories to branch labels. To be scientific, define the label operationally, supply a dynamical mechanism for B, predict conditional outcome probabilities differing from conventional genetics and quantum mechanics, and explain how the mechanism respects no-signalling and the Born rule. Without these, the map is an untestable relabeling. DNA does not carry an established universe ID, and no evidence presently supports genetic switching or selection of quantum worlds.

**Research tasks.** Model a calibrated synthetic sensory channel with known inputs and readout error. Estimate information retained under different configurations. Use conventional physiology as a baseline. Formalize non-injectivity, invariance under irrelevant genome changes, and distinguish sensory processing from external reality. A test involving humans or animals would require appropriate ethical review; generic simulations do not.

## QIEU-21. Computational complexity of physical evolution

**Definition.** For n two-level factors, a dense pure state vector uses 2ⁿ complex entries; a dense density matrix uses 4ⁿ. A finite local circuit is specified by gate list, topology and precision. Computational cost depends on the requested task: exact amplitude, sampling, local observable, full state, approximating dynamics, or learning an unknown Hamiltonian.

**Theorem 21 (dense representation scaling).** Adding one binary factor doubles the number of computational basis entries: 2^(n+1)=2·2ⁿ=2ⁿ+2ⁿ. Proof by the exponent rule. This is a representation size claim, not a lower bound for every simulation. For example, a product state can be specified by O(n) local amplitudes.

**Lean result.** q21_dense_size proves the doubling theorem over natural numbers. The tree recurrence in QIEU-17 supplies the same combinatorial structure from a different perspective.

**Theory.** For an open-chain matrix-product state with maximum bond dimension χ and local dimension d, storage is at most O(ndχ²). Across a single bond, Schmidt rank≤χ, and entropy≤log χ. Restricted entanglement can make classical simulation efficient [12]. However, χ can grow exponentially with system size, time or entanglement; low initial entropy does not ensure low cost forever. Quantum computers may simulate local quantum dynamics efficiently under conditions, but generic exact classical simulation, arbitrary state preparation and obtaining all amplitudes can be expensive.

**Rendering as computational optimization.** Lazy evaluation is a legitimate algorithmic choice when contraction or sampling can omit parts of a description without affecting requested observables. It does not follow that the physical universe performs less work when observers are absent. If a physical lazy rule changes global evolution, recombination of previously unobserved coherent paths can expose differences. If it does not, it is an alternative computational representation of the same predictions.

**Research tasks.** Implement dense, sparse, tensor-network and causal-cone simulations. Compare approximation error, memory, gate count, wall-clock and total work as n and t grow. For LemmaPilot, verify finite combinatorial bounds and exact equivalence of reduced computations; use GPU only where it genuinely improves throughput. Distinguish classical work from quantum gate complexity. Do not conclude P=NP, universal efficient simulation, or a cosmic computational budget from the exponential dimension alone.

## QIEU-22. Experimental distinguishability

**Definition.** A physical model M predicts p_M(o|e) for an experimental protocol e and outcome o. Two models are operationally equivalent on a class of experiments if all the corresponding distributions agree. They are distinguishable only if at least one admissible experiment has differing probabilities. Parameter identifiability requires that distinct parameter values produce distinct observable distributions under the chosen experimental class.

**Theorem 22 (no discriminator without differing predictions).** If p_M(o|e)=p_N(o|e) for every e,o, no experiment in the class has a different one-event probability. For finite independent repeated trials, product distributions also agree. For adaptive protocols, equality must include every conditional distribution given prior history; induction then yields equal joint history distributions. An arbitrary unobservable difference in ontology cannot be detected through these protocols.

**Lean result.** q22_observational_equivalence checks pointwise equality implies nonexistence of a differing pair (experiment,outcome) for arbitrary types. It does not verify an experimental likelihood model.

**Proposed discriminators.** First, derive a definite microscopic parameterized Hamiltonian. For a candidate lattice, compare dispersion E(k) to a relativistic baseline at multiple wavelengths and directions; compute the leading correction, not merely a favorable fit. Second, compare an observer-rendering alternative to ordinary interference with paths that retain coherence. A toy additional dephasing law could predict visibility V(L)=V₀ exp(−γL), with γ≥0 and L a specified interaction exposure. Conventional theory is recovered at γ=0; such a phenomenological law is not derived by QIEU and must be distinguished from ordinary environmental noise. Third, predict graph-induced geometry response with fixed parameters and compare to established continuum behavior. Fourth, in biology, compare a specific quantum chemical prediction with control models; do not use subjective experiences as evidence of branch selection.

**Statistical plan.** Specify protocol, nuisance parameters, calibration, sample size and uncertainty before collecting data. For finite outcomes use total variation D_TV=(1/2)Σ_o|p_M−p_N|; it is zero exactly when distributions agree. Fit a baseline, test out of sample, and report intervals as well as null results. If all QIEU predictions reduce to conventional quantum mechanics, it may be an interpretation or simulation framework rather than a rival empirical theory. No observations in this paper establish a deviation.

## 4. Integrated demonstrator: a single-excitation graph

The first implementable milestone uses a chain of two-level vertices with one excitation and a three-site star attached at its center. Its Hilbert space in the single-excitation approximation has one basis vector per vertex. The Hamiltonian H=εI−JA(G) is Hermitian for real ε,J and symmetric graph adjacency A(G). The chain yields a dispersive traveling wave (QIEU-03), the star supports the antisymmetric dark mode (QIEU-04), and a time-independent H conserves energy (QIEU-05). The same model represents wave propagation and localization without assigning a separate rule to either. A fixed graph cannot establish emergent spacetime, and this Hamiltonian is not claimed to produce the Standard Model.

A reproducible experiment should initialize either a normalized Gaussian packet on the chain or a normalized dark mode on the leaves. Simulate closed unitary evolution using spectral decomposition for a small graph. For each step calculate normalization error, ⟨H⟩, leaf leakage, and spatial probability distribution. Include a control with unequal leaf coupling: the exact cancellation no longer holds in the initial equal-weight state, although a different weighted dark mode may remain. A second control adds unequal on-site energies and tests whether compact localization is destroyed. A third compares a longer chain and smaller lattice spacing.

Suggested acceptance criteria for the exact models are analytical identities or numerical deviations attributable to a declared floating-point tolerance (e.g., norm and energy residuals below 10⁻¹⁰ for small well-conditioned double-precision runs). Such criteria test code and model consistency only. Experimental agreement requires calibrated physical implementations.

The next milestone is a two-component quantum walk with a known Dirac limit. It should derive the dispersion, test limiting speed, and show error versus spacing. Only after this should graph dynamics and geometry be introduced. A central discipline is to keep the same parameters when predicting different observables.

## 5. Modular mathematical problem and formalization roadmap

Each module has at least one checked theorem below and one substantive target that remains open. The dependency path begins with state and dynamics (01–02), then excitations and energy (03–08), then geometry and relativistic constraints (09–13). Measurement and record modules (14–17) depend on a valid quantum state and operational algebra. Coarse-graining, biology and computational complexity (18–21) can be pursued in parallel using explicitly restricted toy models. QIEU-22 is a crosscutting validation requirement, not a last-minute add-on.

**Phase A — exact foundations.** Formalize complex Hilbert vectors, matrix multiplication, conjugate transpose, trace, support, tensor products, unitary gates and density-matrix positivity in Lean. Prove normalization, gate embedding and support propagation. Replace the integer submodels with exact rational-complex finite examples. Develop graph walks and shortest-path existence.

**Phase B — physical models.** Implement dynamical and fixed graph alternatives; prove spectral statements and energy conservation for concrete H, classify symmetries and compare numerical predictions to analytic models. Formalize selected finite matrix eigenspace identities and graph curvature accounting before attempting limits.

**Phase C — asymptotic and geometric analysis.** Formalize the relevant notions of metric convergence, functional analysis and continuum PDEs as dependencies permit. Derive effective field and Lorentz limits, determine whether a graph phase is geometric, and study gravity as a separate hard conjecture. Do not introduce axioms that merely assert the desired continuum theory.

**Phase D — records and biology.** Implement finite probability and quantum-instrument layers, expected disagreement bounds, decoherence history weights and abstraction maps. Connect a specific chemical quantum model to a reaction network, rather than directly connecting DNA to world selection.

**Phase E — discriminating experiments.** Publish exact protocols, scripts, environment and baseline simulations; preregister measurable differences and compare them with observations. Report null results and model failures. Structural proofs should remain independently useful even if the QIEU ontology fails.

For each modular contribution, create a definition file, theorem statement, proof file, test or counterexample, status metadata and explanatory note. In LemmaPilot, mark results as “checked finite certificate,” “proved analytically,” “conditional reduction,” “proposed conjecture,” or “empirical question.” A branch of formal proof development is not a quantum branch; it is a record of alternative mathematical strategies.

## 6. Principal limitations and criteria for rejection

QIEU deliberately does not yet explain why there are fundamental two-dimensional factors, how time emerges, or why the graph rules are selected. The theory must not conceal these assumptions. Fixed-graph illustrations assume adjacency and externally parameterized time. Dynamic-graph proposals may still assume a labeled vertex set and an update clock. Quantum field theories, especially gauge and gravitational systems, can have subtle subsystem factorizations; the finite tensor product is a modeling choice.

Although conventional physics supports the use of quantum states and information theoretic tools, it does not establish that information exists without a physical implementation. Energy, entropy, correlation, amplitude, frequency, and mass have different definitions and cannot be substituted for each other. An energy eigenstate may acquire a global phase while observable properties are stationary; calling everything “vibration” is therefore a metaphor unless a measurable oscillating observable is specified.

The proposal would fail as a fundamental theory if it could not recover tested quantum probabilities, causal consistency, Lorentz symmetry, known field content, conserved quantities or the observed gravitational regime. It would also fail as a distinct empirical theory if it remained unable to generate a unique prediction beyond conventional physics. A finite toy theorem does not establish that nature instantiates the model. The biological extension has especially large evidentiary gaps: genetic regulation and quantum chemistry are established phenomena, but branch-tied DNA remains speculation without a testable mechanism.

## 7. Conclusion

The QIEU program asks whether waves, signals, particles, mass, geometry, physical records and life can be understood as progressively emergent structures of interacting quantum information. The computer-game analogy motivates a common substrate generating diverse effective phenomena; mathematics sets the limits of the analogy. Local unitary models demonstrate that propagation, interference, localization and conservation can coexist. Correlation-based metrics and discrete curvature give candidates for studying geometry, while Lorentz invariance and gravitational field equations demand much stronger continuum derivations. Measurement can be interpreted operationally as creation of accessible records, and biology as multiscale information processing, without asserting that consciousness renders the universe or that DNA selects its histories.

The central conjecture is not solved here. The contribution is a precise, modular research program with analytic reductions and compiler-checked supporting finite results. Its ultimate value depends on reproducibility, independent mathematical scrutiny, and measurable predictive success.

## References

[1] Konopka, T., Markopoulou, F., and Severini, S. “Quantum graphity: A model of emergent locality.” Physical Review D 77, 104029 (2008). https://doi.org/10.1103/PhysRevD.77.104029

[2] Bravyi, S., Hastings, M. B., and Verstraete, F. “Lieb-Robinson Bounds and the Generation of Correlations and Topological Quantum Order.” Physical Review Letters 97, 050401 (2006). https://doi.org/10.1103/PhysRevLett.97.050401

[3] Yang, Y.-B., et al. “Proton Mass Decomposition from the QCD Energy Momentum Tensor.” Physical Review Letters 121, 212001 (2018). https://doi.org/10.1103/PhysRevLett.121.212001

[4] Arrighi, P., Forets, M., and Nesme, V. “The Dirac equation as a quantum walk: higher dimensions, observational convergence.” arXiv:1307.3524 (2013). https://arxiv.org/abs/1307.3524

[5] Farrelly, T. “A review of Quantum Cellular Automata.” arXiv:1904.13318 (2019). https://arxiv.org/abs/1904.13318

[6] Ryu, S., and Takayanagi, T. “Aspects of Holographic Entanglement Entropy.” JHEP 08, 045 (2006). https://doi.org/10.1088/1126-6708/2006/08/045

[7] Van Raamsdonk, M. “Building up spacetime with quantum entanglement.” General Relativity and Gravitation 42, 2323–2329 (2010). https://arxiv.org/abs/1005.3035

[8] Jacobson, T. “Thermodynamics of Spacetime: The Einstein Equation of State.” Physical Review Letters 75, 1260 (1995). https://doi.org/10.1103/PhysRevLett.75.1260

[9] Jacobson, T. “Entanglement Equilibrium and the Einstein Equation.” Physical Review Letters 116, 201101 (2016). https://doi.org/10.1103/PhysRevLett.116.201101

[10] Zurek, W. H. “Quantum Darwinism.” Nature Physics 5, 181–188 (2009). https://doi.org/10.1038/nphys1202

[11] Lambert, N., et al. “Quantum biology.” Nature Physics 9, 10–18 (2013). https://doi.org/10.1038/nphys2474

[12] Vidal, G. “Efficient Classical Simulation of Slightly Entangled Quantum Computations.” Physical Review Letters 91, 147902 (2003). https://doi.org/10.1103/PhysRevLett.91.147902

## Appendix A. Lean 4 verification

The following source was compiled with Lean 4.33.1 using the standard Lean import. It is intentionally self-contained: no Mathlib dependency and no user-defined axioms or unproved placeholders. Each module has at least one checked finite or symbolic certificate. The more ambitious physical and analytic statements described in the manuscript have separate proof obligations. The standalone QIEU.lean file is identical to the source below.

Run: lean QIEU.lean


```lean
import Lean

/-!
# QIEU: finite-model mathematical certificates
These are exact discrete or symbolic reductions, not a verification of
the physical ontology, continuum limits, gravity, or biology.
-/
namespace QIEU

-- 01: computational basis configurations of n two-level factors.
def Config (n : Nat) := Fin n → Bool
def pairConfig {n m : Nat} (a : Config n) (b : Config m) : Config (n + m) :=
  fun i => if h : i.val < n then a ⟨i.val, h⟩ else b ⟨i.val - n, by omega⟩
theorem q01_left_restriction {n m : Nat} (a : Config n) (b : Config m)
    (i : Fin n) : pairConfig a b ⟨i.val, by omega⟩ = a i := by
  simp [pairConfig, i.isLt]
theorem q01_right_restriction {n m : Nat} (a : Config n) (b : Config m)
    (i : Fin m) : pairConfig a b ⟨n + i.val, by omega⟩ = b i := by
  simp [pairConfig]
  intro h
  omega

-- 02: exact light cone of a nearest-neighbor circuit, represented by paths.
inductive Reach : Nat → Int → Int → Prop
  | zero (x : Int) : Reach 0 x x
  | step {t : Nat} {x y z : Int} : Reach t x y →
      y - 1 ≤ z → z ≤ y + 1 → Reach (t+1) x z
theorem q02_light_cone {t : Nat} {x y : Int} (h : Reach t x y) :
    x - (t : Int) ≤ y ∧ y ≤ x + (t : Int) := by
  induction h with
  | zero x => simp
  | step h hlow hhigh ih => omega

-- 03: exact right-moving lattice shift.
def shift (f : Int → Int) : Int → Int := fun x => f (x-1)
def evolveShift : Nat → (Int → Int) → (Int → Int)
  | 0, f => f
  | n+1, f => shift (evolveShift n f)
theorem q03_traveling_wave (n : Nat) (f : Int → Int) (x : Int) :
    evolveShift n f x = f (x - (n : Int)) := by
  induction n generalizing x with
  | zero => simp [evolveShift]
  | succ n ih =>
    simp only [evolveShift, shift, ih]
    congr 1
    omega

-- 04: compact dark mode of a three-site star with equal hopping.
def star (v : Int × Int × Int) : Int × Int × Int :=
  (v.2.1 + v.2.2, v.1, v.1)
theorem q04_dark_mode (a : Int) : star (0,a,-a) = (0,0,0) := by
  simp [star]
  omega

-- 05: energy conserved for an energy-preserving local update.
def iterate {S : Type} (u : S → S) : Nat → S → S
  | 0, s => s
  | n+1, s => u (iterate u n s)
theorem q05_energy_conservation {S : Type} (u : S → S) (E : S → Int)
    (h : ∀ s, E (u s) = E s) (n : Nat) (s : S) :
    E (iterate u n s) = E s := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [iterate, h, ih]

-- 06: zero-total-momentum example; integer units c = 1.
def invariantMassSq (E p : Int) := E*E - p*p
theorem q06_counterpropagating (k : Int) :
    invariantMassSq (k+k) (k + -k) = (k+k)*(k+k) := by
  have h : k + -k = 0 := by omega
  simp [invariantMassSq, h]
theorem q06_single_null (k : Int) : invariantMassSq k k = 0 := by
  simp [invariantMassSq]

-- 07: exact charge sectors for a commuting observable on an abstract state.
theorem q07_sector_invariance {S : Type} (H Q : S → S)
    (comm : ∀ s, Q (H s) = H (Q s)) (s : S) (h : Q s = s) :
    Q (H s) = H s := by rw [comm, h]

-- 08: discrete wave equation in the massless right-moving sector.
def pulse (f : Int → Int) (t x : Int) := f (x-t)
theorem q08_discrete_wave (f : Int → Int) (t x : Int) :
    pulse f (t+1) x + pulse f (t-1) x =
    pulse f t (x-1) + pulse f t (x+1) := by
  unfold pulse
  have h1 : x - (t+1) = x-1-t := by omega
  have h2 : x - (t-1) = x+1-t := by omega
  rw [h1,h2]

-- 09: weighted shortest path construction: triangle inequality
-- for distances attained by admissible paths and closed under concatenation.
theorem q09_triangle {V : Type} (d : V → V → Nat)
    (Path : V → V → Nat → Prop)
    (attain : ∀ a b, Path a b (d a b))
    (least : ∀ a b k, Path a b k → d a b ≤ k)
    (concat : ∀ a b c k l, Path a b k → Path b c l → Path a c (k+l))
    (a b c : V) : d a c ≤ d a b + d b c :=
  least a c _ (concat a b c _ _ (attain a b) (attain b c))

-- 10: scale consistency of integer lattice distances.
theorem q10_scale (a b : Nat) (h : a ≤ b) :
    (2*b - 2*a) = 2*(b-a) := by omega

-- 11: discrete Lorentz-type transformation in null coordinates.
-- (u,v) -> (2u,v/2) on the sublattice where v is even.
theorem q11_null_invariant (u w : Int) :
    (2*u)*w = u*(2*w) := by
  grind

-- 12: combinatorial curvature deficit of an equilateral triangular star.
def deficit (degree : Nat) : Int := 6 - (degree : Int)
theorem q12_deficit_difference (d : Nat) :
    deficit (d+1) = deficit d - 1 := by
  simp [deficit]
  omega

-- 13: discrete Bianchi consistency: if geometric and source terms
-- agree and geometric divergence vanishes, source divergence vanishes.
theorem q13_conservation_constraint {T : Type} (div : T → Int)
    (G S : T) (fieldEq : G = S) (bianchi : div G = 0) :
    div S = 0 := by simpa [← fieldEq] using bianchi

-- 14: exact binary instrument on nonnegative integer weights.
def weight (p : Nat × Nat) := p.1 + p.2
theorem q14_measurement_partition (a b : Nat) :
    weight (a,0) + weight (0,b) = weight (a,b) := by simp [weight]

-- 15: observer rendering factors through the accessible record.
theorem q15_access_equivalence {S R X : Type} (access : S → R)
    (render : R → X) (a b : S) (h : access a = access b) :
    render (access a) = render (access b) := congrArg render h

-- 16: two correct observers of the same copied classical record agree.
theorem q16_record_consistency {R : Type} (r a b : R)
    (ha : a = r) (hb : b = r) : a = b := ha.trans hb.symm

-- 17: complete binary history tree has twice the leaves at each step.
def leaves : Nat → Nat
  | 0 => 1
  | n+1 => 2 * leaves n
theorem q17_branch_count (n : Nat) : leaves n = 2^n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [leaves, ih, Nat.pow_succ, Nat.mul_comm]

-- 18: abstraction followed by refinement preserves coarse variables.
theorem q18_coarse_idempotence {F C : Type} (coarse : F → C)
    (refine : C → F) (h : ∀ c, coarse (refine c) = c) (x : F) :
    refine (coarse (refine (coarse x))) = refine (coarse x) := by
  rw [h]

-- 19: population accounting in a minimal reaction model.
theorem q19_reaction_conservation (a b k : Nat) (h : k ≤ a) :
    (a-k) + (b+k) = a+b := by omega

-- 20: genetically distinct configurations may have equal rendered output.
def sensor (genome : Bool × Bool) : Bool := genome.1
theorem q20_noninjective_sensor :
    (false,false) ≠ (false,true) ∧
      sensor (false,false) = sensor (false,true) := by decide

-- 21: independent binary registers: dense basis size doubling.
theorem q21_dense_size (n : Nat) : 2^(n+1) = 2^n + 2^n := by
  rw [Nat.pow_succ]
  omega

-- 22: if predictions agree pointwise, no one-event discriminator differs.
theorem q22_observational_equivalence {Experiment Outcome Weight : Type}
    (p q : Experiment → Outcome → Weight)
    (same : ∀ e o, p e o = q e o) :
    ¬ ∃ e o, p e o ≠ q e o := by
  intro h
  obtain ⟨e,o,hn⟩ := h
  exact hn (same e o)

-- Additional exact amplitude and measurement certificates.
-- Real integer numerators, with normalization denominators kept separate.
theorem q01_bell_not_product (a b c d : Int)
    (h00 : a*c = 1) (h01 : a*d = 0) (h10 : b*c = 0)
    (h11 : b*d = 1) : False := by
  have h : (a*c)*(b*d) = (a*d)*(b*c) := by grind
  rw [h00,h01,h10,h11] at h
  omega

theorem q02_hadamard_norm (a b : Int) :
    (a+b)*(a+b) + (a-b)*(a-b) = 2*(a*a+b*b) := by grind

theorem q02_hadamard_twice (a b : Int) :
    (a+b + (a-b), a+b - (a-b)) = (2*a,2*b) := by
  congr 1 <;> omega

-- Interference: coherent plus/minus input with common denominator sqrt(2).
theorem q14_interference :
    (1+1 : Int)^2 = 4 ∧ (1-1 : Int)^2 = 0 := by decide

-- A three-dimensional cone is not required to see an actual integer
-- Lorentz boost with rational coefficients 5/3 and 4/3.
theorem q11_boost_scaled (E p : Int) :
    (5*E-4*p)^2 - (5*p-4*E)^2 = 9*(E^2-p^2) := by grind

end QIEU

```
