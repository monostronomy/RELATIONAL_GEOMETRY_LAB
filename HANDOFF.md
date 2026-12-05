# Restart from CP-006

On VPS3, the Relational Geometry Lab has reached Q-026. Small M-003 standing waves are orbitally stable for all time under equilateral perturbations with collective internal fields. For general centered perturbations, at almost every sufficiently small fixed amplitude a disturbance of size $\delta$ stays within $C_A\delta$ in both time directions for at least $\exp(c_A\delta^{-1/70})$ time. This includes changes of energy and both angular momenta. Q-018, all-time stability or instability under general perturbations, remains open. [README](README.md) · [Checkpoint](CHECKPOINT.md) · [Restricted all-time proof](proofs/CP-006-polarization.md) · [General time bound](proofs/CP-006-effective.md)

**Q-027 · Determine which nonlinear shear interactions survive at an exceptional amplitude.** Let $\sigma_s$ be the half-return shear phase in turns. It is analytic and strictly increasing for small $A>0$, with $\sigma_s(A)=1/8+c_s A^2+O(A^4)$ and $c_s=1555/84816$. For every sufficiently large $q\equiv7\pmod8$, the equation

$$
\sigma_s(A_q)=\frac{q+1}{8q}=\frac18+\frac1{8q}
$$

has a unique small positive solution with $A_q^2\sim1/(8c_s q)$. Its reduced denominator is $q$, since a common divisor of $q$ and $(q+1)/8$ divides $q+1$. These amplitudes tend to zero and furnish explicit test cases outside the hypothesis of R-036. [Shear phase](proofs/CP-006-detuning.md) · [Five branches](proofs/CP-006-other-phases.md) · [Arithmetic exceptions](proofs/CP-006-arbitrary-order.md)

Start with a scalar Hamiltonian monomial in the two shear modes. Classify the lowest degrees at which the rational phase and the triangle's rotations and reflections permit a term that changes total shear action. Then determine whether the coefficient in the actual reduced map vanishes, or give an obstruction to computing it from the available jets. Account for mixed modes before drawing conclusions about full-space stability. A rational phase establishes a linear resonance. Demonstrating an orbit that leaves a fixed neighborhood requires a separate nonlinear argument. [Shear interaction](proofs/CP-006-section.md) · [Return section](proofs/CP-006-confinement.md)

**Reproduction.** From the repository root run `python3 -m unittest discover -s tests -v`. To replay EXP-003 alone, run `python3 -m experiments.cp006`. The experiment measures all five shifts at two integration resolutions. The saved matrices, exact rational checks, independent review and verification limits are indexed in the review. Keep the README's public progress summary in step with the checkpoint and ledger as the investigation advances. [Evidence](reviews/CP-006.md)

**Other open work.** FAIL-003 asks what independently specified informational rule selects a Euclidean spectral flat. R-020 tests a candidate against four-site sharing prices after the pair and triple prices agree. M-002 still needs a choice of evolution law at initially coincident sites. [Price test](proofs/CP-005-realization.md) · [Collision example](proofs/CP-005-flow.md)
