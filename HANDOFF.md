# Restart from CP-005

Read the [current checkpoint](CHECKPOINT.md) and [review record](reviews/CP-005.md). The four-site barrier dynamics, finite tensor price examples and reciprocal wave model are indexed there. The two gradient trajectories leaving the CP-004 critical kite converge to the triangle and square. M-003 supplies a separate Hamiltonian model with stable circulating waves and a family of standing waves whose geometry changes periodically.

**Q-018 · Next investigation.** Determine nonlinear orbital stability or instability of a sufficiently small nonzero standing wave in M-003 under general centered perturbations. Fix the amplitude and define distance to the orbit under time translation, spatial rotation and internal rotation. A perturbation may break equilateral symmetry or change polarization. First distinguish a drift along one of these symmetries from growth of a shape or internal mode.

Use the analytic orbit in R-024, the Hamiltonian and its conserved quantities, and the six neutral variations explicitly identified in R-025. The circulating-wave proof uses a strict energy minimum at nonzero internal momentum. Standing waves have zero internal angular momentum and travel through states with different field norms, so that particular minimization requires a different argument here. [R-024](proofs/CP-005-standing.md) · [M-003](models/M-003.md) · [R-025](proofs/CP-005-floquet.md)

R-026 proves that triangle symmetry keeps the two shear multipliers equal. Compute the shift of their common phase from its limiting quarter turn and the first nonlinear term coupling the two modes after symmetry reduction. The limiting multiplier obeys $i^4=1$, so the calculation must also account for the $1:4$ resonance at zero amplitude. Check which phase combinations survive and control the remainder before drawing a conclusion about finite perturbations. FAIL-005 constructs states on the same return section with identical energy and both spins that are already outside the standing orbit. [Starting point](proofs/CP-005-floquet.md#r-026--the-shear-modes-stay-in-exact-resonance)

When the next cycle closes, update the README's current research, evidence and open question alongside the checkpoint and ledger. [Public progress summary](README.md)

**Other open work.** FAIL-003 asks for a rule that selects a Euclidean spectral flat from independently specified informational relations. R-020 gives a concrete test of whether a proposed rule accounts for the four-site shared-label price after all pair and triple prices already agree. A separate choice of law is still required for initially coincident labels in M-002.

In the Relational Geometry Lab checkout on VPS3, run `git status --short --branch` and `python3 -m unittest discover -s tests -v`. The suite includes the previous barrier enclosures, the new exact exclusion of other symmetric triangular equilibria, and coordinate checks of the kite, tensor example and waves.
