# Relational Geometry Lab — Research Ledger

Founding version: 0.1.1 | Latest checkpoint: [CP-004](CHECKPOINT.md) | 2026-12-05

This document is the portable working state, not a publication or a claim of original mathematics. Keep the source paper alongside it. The research name and initial model are provisional choices made for this first exploration.

## 1. Charter

**Central question:** Can geometrical structure arise from algebraic/informational relationships, and can that structure in turn modify harmonic interactions so as to support persistent, nontrivial organization?

The conversation began with a speculative unified field theory, higher-dimensional tensors, quantum geometry, harmonics, and cosmological motifs. It later encountered a substantive source: OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors* (November 24, 2026). The earlier speculative frameworks are inspiration, not mathematical results or validated physical models.

Investigate finite relational models first. Do not assume a spatial manifold, twelve physical dimensions, quantum gravity, sentient matter, or a cosmological mechanism. A finite Euclidean realization may be used as a mathematical representation when justified. Do not mistake the existence of that representation for emergence of spacetime.

## 2. Operating rules

- Assign a stable identifier to every definition, imported result, derived result, conjecture, experiment, and failure. Never silently redefine an identifier; record revisions and dependencies.
- Label imported results SOURCE; independent deductions DERIVED; unproved statements CONJECTURE; numerical observations EXPERIMENT; and fictional or physical possibilities SPECULATION.
- Write assumptions and proof with every mathematical result. Seek counterexamples, special cases and independent verification before promoting a conjecture.
- Compare a construction against established literature before claiming novelty. A novel presentation or application of a standard result does not establish new mathematics.
- Distinguish mathematical consistency, computational evidence, novelty and physical validity. Never infer one from another.
- Keep the failure archive. A negative result should constrain future models, not disappear from the record.
- Revise the checkpoint after every substantive research cycle. Keep it small, with pointers to detailed entries. If this grows into multiple files, use a version-controlled repository; keep source PDFs separate from summaries.
- Explain the intuition in plain language before introducing technical detail. Creative speculation is welcome, but keep it clearly segregated from the results ledger.

## 3. Sources and foundations

### SRC-001 — OpenAI tensor geometry paper

OpenAI. *Euclidean geometry in the asymptotic spectrum of tensors*. November 24, 2026. User-supplied PDF, 86 pages. Specific locations: Theorems 1.1 and 1.2 (pp. 2–3); Sections 2.1–2.2 (pp. 7–8); Theorem 4.3 (p. 21); Theorem 5.3 (pp. 25–26); Theorem 6.1 (pp. 27–28).

Status: SOURCE; main statements read from the paper, not an independent audit of the full proof.

- For each field and each real Hilbert space, the paper states the existence of compatible tensor spectral prices with binary wire price equal to Euclidean distance. On each finite support S of positive diameter, the price is a scaled logarithm of a spectral point F_S, which preserves direct sum and tensor product and is monotone under local restriction.
- For a q-valued common label on a finite nonempty set S, the paper derives H(Δ_S(q)) = W(S) log₂(q), with W the Gaussian mean width normalized so a segment costs its length. In dimension two, W of a convex polygon is half its perimeter. A singleton has width zero. Adding sites within the convex hull does not change the common-label price.
- Every complete geodesic spectral space is CAT(0) (Theorem 4.3); spectral spaces need not all be Euclidean. Euclidean spectral flats exist in every positive finite dimension (Theorem 1.2).
- This is a mathematical cost invariant, not physical energy, communication time, or a force. The existence theorem does not specify unique prices for every tensor, a physical dynamics, or a mechanism that creates physical space.

### SRC-002 — Euclidean distance reconstruction

*Classical multidimensional scaling on metric measure spaces*, Information and Inference (2024), DOI: https://doi.org/10.1093/imaiai/iaae007 . Also Stanford STATS 305C, https://web.stanford.edu/class/stats305c/slides/MDS.html .

Status: SOURCE; classical result (Schoenberg / classical multidimensional scaling), not new here.

For a finite symmetric nonnegative hollow matrix D of candidate distances, let J = I - 11ᵀ/n and G = -(1/2) J (D∘D) J, where ∘ means entrywise product. D is a Euclidean distance matrix if and only if G is positive semidefinite. Its minimal Euclidean embedding dimension is rank(G). Zero distances between distinct labels are allowed in this representation. If D is known to arise from a spectral price system, that additional provenance is not needed for the algebra of this reconstruction.

### SRC-003 — Alignment and consensus literature

S. Motsch and E. Tadmor, *Heterophilious Dynamics Enhances Consensus*, SIAM Review 56(4), 577–621 (2014), DOI: https://doi.org/10.1137/120901866 ; https://arxiv.org/abs/1301.4123 .

Status: SOURCE; preliminary literature overlap identified, not exhaustive.

State-dependent distance-weighted interactions and convergence of alignment models are established subjects. Our initial model is a standard type of consensus dynamics, so no novelty is claimed for its equation or its collapse proof. The connection with the shared-label spectral-price law is used here as an exploratory synthesis, not asserted to be unprecedented.

## 4. Notation and definitions

DEF-001 (placed label system): n ≥ 2 labeled sites x_i in real Hilbert space, with finite affine span. A site index is a mathematical label, not a particle or observer. Repeated placements are allowed.

DEF-002 (wire price): d_ij = ||x_i - x_j|| = H(Δ_{i,j}(2)), using the compatible price system of SRC-001. For coinciding placements take price zero. For nonempty index subset A, P_A(x) = W({x_i : i ∈ A}) is the price of its shared binary label. More generally multiply by log₂(q). For a finite set S, W(S) = sqrt(2π) E[max_{s∈S} ⟨g,s⟩], using a standard Gaussian g in a finite-dimensional linear space containing S; translation leaves the expectation unchanged.

DEF-003 (relational geometry): Given candidate wire prices D = (d_ij), calculate G = -(1/2) J (D∘D) J. When G is positive semidefinite, recover centered coordinates X with XXᵀ = G. This determines the geometry up to isometry, with embedding dimension rank(G). If G is not positive semidefinite, the Euclidean model cannot represent D exactly. It is not established that arbitrary Euclidean distance input describes a particular experimentally accessible physical system.

DEF-004 (first dynamical assumption, M-001): For ℓ > 0 let a_ij = exp(-d_ij²/ℓ²)/n for i ≠ j, a_ii = 0. Evolve x_i by

    dx_i/dt = sum_j a_ij (x_j - x_i).

Define graph Laplacian L = diag(A1) - A. Then Ẋ = -L(X)X. The eigenvectors of the instantaneous symmetric L are graph harmonic modes, with eigenvalues giving instantaneous diffusion rates; modes may change in time. This is a dissipative feedback law, not an oscillatory wave equation. It changes placements, not the internal coefficients of the tensor. It assumes all pairwise interactions are attractive and strictly positive. The paper does not propose or entail this dynamics.

## 5. Results ledger

### R-001 — Euclidean geometry can be represented relationally

Status: SOURCE + direct application of SRC-001 and SRC-002, not new mathematics.

When the pairwise binary-wire prices form a Euclidean distance matrix, they determine centered geometry up to isometry by DEF-003. No coordinate axes or number of embedding dimensions need be provided separately. For general spectral wire distances the Euclidean test may fail; CAT(0) is not equivalent to Euclidean. The reconstruction does not explain why particular price relations arise.

### R-002 — Purely attractive price-dependent diffusion destroys nontrivial geometry

Status: DERIVED for M-001; elementary proof below; known consensus-type mechanism; not independently or formally verified and no novelty claimed. Dependencies DEF-001–004 and SRC-001 shared-label formula.

Let D₀ be the initial diameter, and c = exp(-D₀²/ℓ²) > 0. For every t ≥ 0:

1. The convex hull of the full set of sites is nested in time. In particular, the diameter is nonincreasing and the common-label spectral price P_all is nonincreasing.
2. P_all(t) ≤ exp(-ct) P_all(0).
3. All sites converge to their initial centroid. The centered Euclidean embedding dimension stays constant at every finite time, but collapses to zero in the limit. Thus this dynamics cannot create additional dimensions or sustain a nontrivial limiting geometry.

**Proof.** The vector field is smooth in the finite-dimensional span of the initial positions and bounded on bounded sets. Fix a direction u and define y_i(t) = ⟨u,x_i(t)⟩, m = min_i y_i, M = max_i y_i, and ȳ = mean_i y_i. At a maximizing index the derivative is nonpositive; at a minimizing index it is nonnegative. Hence every directional support maximum is nonincreasing and the convex hull is nested (support functions characterize closed convex sets). This gives bounded solutions and global existence, and d_ij(t) ≤ D₀. Thus a_ij ≥ c/n for i ≠ j. At an active maximizer, since y_j - M ≤ 0,

    Ṁ ≤ (c/n) sum_j (y_j - M) = c(ȳ - M).

Similarly ṁ ≥ c(ȳ - m). The finite maxima/minima are locally Lipschitz; these bounds apply almost everywhere, including ties by the active-index derivative bounds. Consequently (M-m)̇ ≤ -c(M-m), and integration gives M(t)-m(t) ≤ exp(-ct)[M(0)-m(0)]. Apply this inequality in every Gaussian direction g. By Gaussian symmetry, W(S) = (sqrt(2π)/2) E[max ⟨g,s⟩ - min ⟨g,s⟩]. Averaging proves the spectral-price bound. The same projection bound gives D(t) ≤ exp(-ct)D₀ (take the supremum over unit directions). Symmetry of a_ij preserves the centroid because the pairwise terms cancel. Every site is at distance at most D(t) from that centroid, so all converge to it.

For finite-time dimension, center X(t) by subtracting the fixed centroid from each row. Its equation is Ẋ = -L(t)X. The fundamental matrix U(t) of this continuous linear time-dependent equation along the trajectory satisfies U(0)=I and is invertible for finite t. Thus X(t) = U(t)X(0) has constant rank, which equals the dimension of the affine span of the sites. The limit centered matrix is zero. QED.

Caveat: Nested convex hull and the price bound here concern the full set of interacting sites. A subset's convex hull can expand, because its sites interact with outside sites. Do not generalize monotonicity to all individual subset prices.

### R-003 — Coordinate-free formulation of M-001

Status: DERIVED, standard matrix manipulation; dependencies DEF-003–004. No novelty claimed.

For the centered Gram matrix G = XXᵀ, the dynamics satisfy

    Ġ = -L(G)G - G L(G),
    d_ij² = G_ii + G_jj - 2G_ij.

Therefore the evolution can be computed from the price-derived Gram matrix without selecting a coordinate embedding. Positive semidefiniteness is preserved because G(t)=U(t)G(0)U(t)ᵀ, with the same invertible U as in R-002. This does not derive dynamics from the asymptotic spectrum alone: the weight law was added as an assumption.

### R-004 — Four-site common-label prices are not fixed sums of wire prices

Status: DERIVED, elementary consequence of SRC-001, not a novelty claim. Dependencies DEF-002 and SRC-001 (Theorem 5.3).

For two sites, the shared-bit price is the wire distance; for three sites in a real Hilbert space it is half the sum of the three pairwise distances (their affine span has dimension at most two). For four sites, no universal constants c_ij can satisfy

    W({x_1,x_2,x_3,x_4}) = sum_{i<j} c_ij ||x_i-x_j||

for all Euclidean configurations. This is a statement about fixed linear pairwise decompositions, not about nonlinear functions of distances.

**Proof.** The left side is invariant under every permutation of the labels. If a fixed linear formula held, average it over the 24 permutations to obtain W = a sum_{i<j} d_ij with a = (sum c_ij)/6. On the line, W is the length of the convex hull. The four distinct sites (0,1,2,3) have W=3 and pairwise distance sum 10, whereas (0,1/2,2,3) have W=3 and pairwise sum 10.5. These would require two different values of a. Contradiction. QED.

All pairwise distances together still determine W via Euclidean reconstruction (R-001). Thus no extra independent information beyond the complete distance matrix has been established. The point is that a common-label cost can act as a genuinely multi-site term in an objective rather than a fixed sum of individual pairwise costs.

**Useful modeling implication:** Fix three noncollinear sites in the plane and let a fourth move inside their triangle. The four-site common-label price is constant, and its gradient with respect to the fourth site is zero in the open interior. This follows immediately from the unchanged convex hull. This flat direction is not automatically a restoring force or stable equilibrium. It suggests testing collective price constraints that distinguish boundary geometry from interior rearrangements.

## 6. Experiment ledger

### EXP-001 — Three-site triangle collapse

Status: EXPERIMENT, executed 2026-12-04 using NumPy/SciPy solve_ivp, RK45 default, rtol=1e-10, atol=1e-12. Only one example; theorem proof does not depend on it.

Initial sites (0,0), (3,0), (0,4); ℓ=5 chosen for this test. Initial diameter 5, centroid (1,4/3), price 6 (half perimeter). For three points in the plane, half the sum of the three pairwise distances gives the normalized width even when collinear. Bound from R-002 = 6 exp(-exp(-1)t).

| t   | Numerical price | Proven upper bound |
| ---:| ---------------:| ------------------:|
| 0   | 6.000000000     | 6.000000000        |
| 1   | 3.127840937     | 4.153203765        |
| 2   | 1.267470320     | 2.874850253        |
| 4   | 0.174651137     | 1.377460663        |
| 8   | 0.003199956     | 0.316232980        |
| 12  | 0.000058609     | 0.072599748        |

The recorded prices are all within the analytic bound; the numerical centroid remained (1,4/3) to displayed precision. The numerical trajectory illustrates, rather than verifies, the general proof.

Reproduction code:

```python
import numpy as np
from scipy.integrate import solve_ivp
X0 = np.array([[0.,0.],[3.,0.],[0.,4.]])
ell = 5.
n = len(X0)
def f(t, y):
    x = y.reshape(n, 2)
    delta = x[None,:,:] - x[:,None,:]
    w = np.exp(-np.sum(delta*delta, axis=-1)/ell**2)/n
    return np.sum(w[:,:,None]*delta, axis=1).ravel()
s = solve_ivp(f, [0,12], X0.ravel(), t_eval=[0,1,2,4,8,12],
              rtol=1e-10, atol=1e-12)
assert s.success
for t,y in zip(s.t,s.y.T):
    x = y.reshape(n,2)
    d = np.linalg.norm(x[:,None,:]-x[None,:,:],axis=-1)
    price = np.triu(d,1).sum()/2
    bound = 6*np.exp(-np.exp(-1)*t)
    assert price <= bound + 1e-10
    print(t,price,bound,x.mean(axis=0))
```

## 7. Failure archive

FAIL-001 — Prior Hyperdimensional Tensor Algebra: tensors in arbitrary dimensions are already standard. Tensor order and dimension are different. No new operation or unification proof was supplied. Do not treat the earlier chat's named theorems as results.

FAIL-002 — M-001: purely attractive, everywhere-positive pairwise diffusion is a valid model, but cannot sustain nonzero limiting geometry or generate higher embedding dimension. Its structure is already established in consensus research. Keep it as a baseline and a constraint, not a candidate unifying theory. A finite-time pattern is not automatically a stable structure.

FAIL-003 — Reconstruction is not emergence: R-001 reconstructs geometry encoded by a set of Euclidean-compatible prices. Neither it nor M-001 explains how those prices arise from a deeper informational process. Do not equate coordinate independence with physical spacetime emergence.

## 8. Open questions and next experiment

Q-001 (CONJECTURE / research question): Can a state-dependent price dynamics support stable nonzero geometry without hardcoding all distances? We need to violate an assumption of R-002 or add a genuine mechanism maintaining structure.

Q-002: RESOLVED in the fixed-linear sense by R-004: four-site common-label prices cannot universally be expressed as fixed weighted sums of pairwise wire prices. They are nonetheless determined by the complete Euclidean distance matrix. Open extension: investigate whether these collective terms have useful dynamical consequences beyond the pairwise baselines. Check convex geometry and many-body interaction literature before claiming novelty.

Q-003: Construct a model using competing multi-site label prices, e.g. minimizing some costs subject to keeping others nonzero, or with an independent conserved quantity. Derive its equilibria and stability, check for degeneracy and trivial scale collapse, and compare with purely pairwise baselines. Use a finite model before moving to infinite-dimensional limits. No physical interpretation until a validated mathematical mechanism exists.

Q-004: Later test oscillatory graph dynamics (e.g., second-order wave evolution or coupled phase fields) rather than assuming graph diffusion is literal harmonic oscillation. Derive coupled laws and invariants before visualizing. Do not assume that adding phase or repulsion guarantees emergence.

SPEC-001 — The earlier cosmic turbulence, dark matter, sentient matter, Quantumonsters, and twelve-dimensional imagery can motivate creative questions or visualizations. None is an established consequence of SRC-001 or the current models.

## 9. Current checkpoint (CP-001)

Purpose: information/price → relational geometry → geometry-dependent harmonic modes → investigate emergence with feedback.

Established/imported: SRC-001 supplies spectral price existence and shared-label mean width; SRC-002 supplies a Euclidean reconstruction criterion. The full 86-page proof has not been independently checked.

Derived: R-001 reconstructs a compatible Euclidean configuration; R-002 proves collapse for M-001; R-003 gives the Gram-only evolution; R-004 proves the four-site obstruction to a fixed linear pairwise price decomposition. EXP-001 illustrates the collapse numerically. No demonstrated mathematical novelty or physical prediction yet.

Critical boundary: initial compatible prices are inputs; neither their origin nor physical geometry has been explained. Pure attraction cannot sustain structure.

Next best action: build M-002 (Q-003) with competing collective label costs or a justified nonzero constraint, using R-004 to motivate the first genuinely multi-site term. Test a four-site example with an interior degree of freedom, derive equilibria and examine stability, compare with pairwise baselines, and avoid hardcoding every distance. Read related research as needed, record proof or counterexample, and update CP-001 to CP-002. Retain M-001 as a negative baseline.

### Continuation prompt for any new session

> Continue the Relational Geometry Lab from the attached research ledger and source paper. Read the current checkpoint, then the entries it references. Preserve identifiers and distinctions between imported facts, derived results, conjectures, experiments, and speculation. Do not recreate missing work from memory or repeat completed work without reason. Pursue the next tractable question by deriving a result, finding a counterexample, or running a reproducible experiment. Check relevant literature before novelty claims. Record all substantive changes and update the checkpoint, including failures and unresolved assumptions. Explain results in plain language alongside the mathematics. You may make clearly labeled provisional modeling choices; do not present those choices as physical laws or proven facts.

## 10. CP-002 cycle index

CP-002 continued the founding checkpoint with four-site competing interactions.

- [M-002, DEF-005 and DEF-006](models/M-002.md) define the width objective, pair baseline and interpolation, with sources SRC-004 and SRC-005.
- [R-005 through R-008, CE-001 and FAIL-004](proofs/CP-002.md) record the extremal classification, local stability, stationary rhombi, cubic saddle and energy crossing.
- [REV-001 and EXP-002](reviews/CP-002.md) record the founding audit, independent mathematical passes, computations, limitations and raw-data links.
- Q-005 asked when the triangle first loses global optimality among all planar shapes. See the CP-003 resolution below.

## 11. CP-003 cycle index

- **Q-005 · resolved.** R-009 bounds the reward for every four-site planar configuration at the crossing, with equality only for the two reference shapes at positive inertia. R-010 gives every global minimizer for the full interpolation, including the pure pair endpoint. [Proof](proofs/CP-003.md)
- **REV-002, SRC-006 to SRC-008.** Independent mathematical review checked the hull cases, degeneracies and equality. The pure pair triangle saddle and square optimum have prior formulations in metric multidimensional scaling. [Review, sources and run record](reviews/CP-003.md)
- **Q-006** asked for the least energy rise along a continuous path between the two minimizing shapes at the crossing. See CP-004 below.

## 12. CP-004 cycle index

- **Q-006 · resolved.** DEF-007 defines the barrier after optimizing scale. R-011 proves the least cost of touching the hull boundary. R-012 proves the exact barrier of $0.0177474839317\ldots$ and constructs a path attaining it at a convex kite. [Proof and coordinates](proofs/CP-004.md)
- **REV-003, SRC-009.** Independent research contexts checked the minimax argument and equality conditions. The numerical enclosures have a standard-library rational certificate. [Review and source](reviews/CP-004.md) · [Certificate](tests/test_cp004.py)
- **Q-007** asked for the Hessian signature and unstable directions of the critical kite. See CP-005 below.

## 13. CP-005 cycle index

| Question | Outcome |
| --- | --- |
| Q-004 · resolved for M-003 | DEF-008, R-016 and R-017 give a reciprocal graph wave, its integrals, an amplitude-dependent equilibrium radius and internal modes that move the sites. [Coupled model](models/M-003.md) |
| Q-007 · resolved | R-013 finds the unique downhill shape mode at the critical kite. [Stationarity and Hessian](proofs/CP-005-kite.md) |
| Q-008 · resolved | R-014 and CE-002 give a compatible four-party spectral system with non-Euclidean wires. [Functional and witness](proofs/CP-005-prices.md) |
| Q-009 · resolved for distinct initial sites | R-015 gives unique continuation, finite-time separation and a crossing through a hull change. CE-003 gives incompatible departures from an initial full collision under a specified differential inclusion. [Flow](proofs/CP-005-flow.md) |
| Q-010 and Q-011 · resolved | R-018 characterizes dimension and realizability in the singleton family. R-020 separates finite pair and triple agreement from a Euclidean flat extension by an exact four-site price gap. [Proofs](proofs/CP-005-realization.md) |
| Q-012 and Q-013 · resolved | R-019 gives small-amplitude constrained stability of the circulating wave. R-021 gives orbital stability for every finite amplitude, including nearby momentum levels. [R-019](models/M-003.md#r-019--orbital-stability-at-small-nonzero-amplitude) · [R-021](proofs/CP-005-amplitude.md) |
| Q-014 · resolved | R-022 proves convergence of every distinct-data descent and classifies its only possible limiting collision. [Finite length and limits](proofs/CP-005-convergence.md) |
| Q-015 · resolved | R-023 identifies the triangle and the square as the two destinations of the barrier kite's unstable manifold. [Branches and root certificate](proofs/CP-005-destinations.md) |
| Q-016 · resolved near zero amplitude | R-024 constructs periodic scalar standing waves and computes their frequency and geometric response. [Shooting proof](proofs/CP-005-standing.md) |
| Q-017 · resolved at the linear level near zero amplitude | R-025 determines the full centered Floquet spectrum's stability and identifies three neutral drift directions. [Floquet proof](proofs/CP-005-floquet.md) |
| Q-018 · partial | R-026 proves an exact $1:1$ resonance of the two shear modes. FAIL-005 excludes the direct fixed-spin energy-minimum argument. Nonlinear orbital stability is open. [Proof and counterexample to isolation](proofs/CP-005-floquet.md#r-026--the-shear-modes-stay-in-exact-resonance) |

REV-004 records independent mathematical review, reproducible checks and the scope of SRC-010 to SRC-016. Q-018 asks about nonlinear orbital stability of the standing waves. FAIL-003 remains open for a law selecting the Euclidean spectral input. [Review record](reviews/CP-005.md) · [Current checkpoint](CHECKPOINT.md)

## 14. CP-006 cycle index

| Question | Outcome in the four-site Hamiltonian M-003 |
| --- | --- |
| Q-018 · partial | R-027 lifts the quarter-turn shear resonance for nonzero small amplitude. The two shear modes remain locked to each other. All-time stability is proved within an invariant family, and finite-time bounds hold for unrestricted centered disturbances. General all-time stability remains open. [Detuning](proofs/CP-006-detuning.md) |
| Q-019 · resolved | R-029 computes nonzero twist of the radial return map and proves all-time orbital stability for equilateral fixed-polarization perturbations. [Twist and trapping curves](proofs/CP-006-twist.md) |
| Q-020 · resolved | R-030 obtains a lower bound proportional to $\delta^{-8}$ on the confinement time for every sufficiently small nonzero amplitude and general disturbance of size $\delta$, including changes of the integrals. [First general bound](proofs/CP-006-confinement.md) |
| Q-021 · resolved at leading nonlinear order | R-028 computes the two quartic shear coefficients at equilibrium. R-031 obtains their fixed-energy standing-wave return counterparts with scalar polarization and zero spatial spin. [Equilibrium quartic](proofs/CP-006-shear.md) · [Return quartic](proofs/CP-006-section.md) |
| Q-022 · resolved | R-032 extends all-time stability to the equilateral, collective-field family with varying polarization and both spins. [Reduction and stability](proofs/CP-006-polarization.md) |
| Q-023 · resolved to second order | R-033 computes the shifts of all five distinct positive half-return phases. [Coefficients and derivation](proofs/CP-006-other-phases.md) |
| Q-024 · resolved | R-034 obtains every prescribed polynomial confinement time by shrinking the amplitude range. Outside a countable dense set a fixed amplitude works for all prescribed powers. [Quantifiers and resonance set](proofs/CP-006-arbitrary-order.md) |
| Q-025 · resolved | R-035 bounds nonzero integer combinations of the five phases away from integers by an amplitude-dependent inverse power for almost every small amplitude, for each exponent greater than 33. [Small divisors](proofs/CP-006-small-divisors.md) |
| Q-026 · resolved | R-036 proves confinement for at least $\exp(c_A\delta^{-1/70})$ time in both directions at almost every sufficiently small fixed amplitude. [Analytic normalization](proofs/CP-006-effective.md) |
| Q-027 · open | Which nonlinear terms survive at the exceptional waves with rational shear phase, and what do their coefficients imply for the dynamics? CP-007 below classifies the first permitted pure shear term. [Explicit family](proofs/CP-007-resonance.md) |

REV-005 records independent derivations and the scope of SRC-017 to SRC-020. EXP-003 measures all five shifts at four amplitudes and two resolutions. The mathematical time bounds come from the return-map estimates. [Review and experiment](reviews/CP-006.md) · [Raw data](data/EXP-003.json) · [Current checkpoint](CHECKPOINT.md)

## 15. CP-007 cycle index

| Question | Outcome |
| --- | --- |
| Q-027 · partial | R-037 finds the first pure shear terms capable of changing total shear action at the rational-shear waves $A_q$. FAIL-006 constructs reversible symplectic maps with identical lower jets and different allowed coefficients. The actual M-003 coefficient and full-space consequences remain open. [Proof and comparison](proofs/CP-007-resonance.md) |
| Q-028 · resolved | R-038 bounds the low-order phase divisors uniformly in all small amplitudes up to height proportional to $A^{-1/2}$. General disturbances have a polynomial confinement time with at least that order of growth in its exponent. [Elementary estimate](proofs/CP-007-cutoff.md) |
| Q-029 · resolved for the stated exponents | R-039 raises this cutoff to a constant times $A^{-2/(3+\eta)}$ for every $\eta>0$. R-040 proves the generic dual divisor bound for every $\tau>5$ and, using R-036, confinement for $\exp(c\delta^{-p})$ time for each $0<p<1/12$. [Finite-order arithmetic](proofs/CP-007-cutoff.md) · [Generic arithmetic](proofs/CP-007-generic.md) |
| Q-030 · resolved | R-041 exploits cancellation between the two canonical flows and sums the removed coefficients over the normalization. It gives the generic confinement time $\exp(c\delta^{-p})$ for every $0<p<1/6$. [Analytic proof](proofs/CP-007-effective.md) |
| Q-031 · open | Give an explicit, certified physical-time bound for a prescribed disturbance at a specific wave, starting with $A=0.02$. [First calculation](HANDOFF.md) |

REV-006 records checks of the model-specific calculations and the hypotheses of SRC-021 to SRC-023. The sharper arithmetic does not settle Q-018. [Review record](reviews/CP-007.md) · [Current checkpoint](CHECKPOINT.md)

## 16. CP-007A cycle index

This companion checkpoint studies Q-031 at $A=1/50$ in full centered phase space. Its suffixed identifiers keep the specified-wave interval investigation free to continue independently.

| Result | Outcome |
| --- | --- |
| R-041A · DERIVED | The least Hamiltonian energy for the interior site to reach an edge is $7/90$ above the triangle ground state. Threshold contact is a tangency, and each higher energy admits a crossing. [Proof and equality configuration](proofs/CP-007A-hull.md) |
| R-041B · DERIVED | A first-zero shooting bracket gives a scalar periodic wave at every $0<4A^2/3<1$. For $0<4A^2/3\le1/1000$ the root in the bracket is unique and belongs to the R-024 branch, including $A=1/50$. [Construction](proofs/CP-007A-wave.md#r-041b--an-explicit-shooting-bracket) |
| R-041C · DERIVED | For $A=1/50$, any centered disturbance $\delta\le10^{-6}$ tracks the reference within $100\delta$ for $|s|\le8$. At $\delta\le10^{-3}$ the interior label is retained for all time with explicit distortion bounds. [Tracking proof](proofs/CP-007A-wave.md#r-041c--tracking-a-full-disturbance-for-eight-time-units) |

REV-006A records independent adversarial calculations and exact arithmetic checks. Extending tracking at the same tolerance and deciding Q-018 remain open. [Review](reviews/CP-007A.md) · [Handoff](HANDOFF.md)

## 17. CP-007B cycle index

For Q-031 at $A=1/50$ and $\delta\le10^{-6}$, R-041D (**DERIVED**) guarantees fixed-orientation tracking to $100\delta$ through 99.9 units of model time in each direction. With the spatial orientation aligned at each observation, the error is at most $87\delta$ through 150. R-041E (**DERIVED**, with a counterexample to uniform fixed-orientation tracking at 99.99) uses the exact angular variational equation and an average over starting phases. A tiny initial rotation and spin can produce the required drift. REV-006B records independent proof review and rational arithmetic checks. Extending the spatially aligned bound and deciding Q-018 remain open. [R-041D](proofs/CP-007B-tracking.md) · [R-041E](proofs/CP-007B-spin.md) · [REV-006B](reviews/CP-007B.md) · [Checkpoint](CHECKPOINT.md)
