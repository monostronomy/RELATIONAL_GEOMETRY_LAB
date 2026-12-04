# CP-002 · Four-site collective width

Cycle CYCLE-002, begun 2026-12-04 UTC. Monostronomy (Mono) directs the lab. The long-term question is whether independently specified relations can generate geometry that supports persistent organization. This cycle tested the narrower question Q-003 inside a planar Euclidean model.

**Result.** For four free labeled sites, quadratic attraction to their common centroid competing with a reward for the width of their convex hull selects three equilateral outer sites and a central fourth. Every sufficiently small perturbation converges to a translated or rotated copy at the prescribed scale. Rewarding the six separate wire lengths instead gives an equilibrium at the same shape which admits a downhill cubic perturbation. The two objectives agree on stationarity and disagree on local minimization.

| ID and classification | Working conclusion | Evidence |
| --- | --- | --- |
| M-001; R-001 to R-004; EXP-001 | Euclidean reconstruction, collapse under pure attraction, Gram evolution, and the fixed-linear obstruction retain their founding scopes. | [Founding ledger](relational_geometry_research_ledger.md) and [audit with independent replay](reviews/CP-002.md) |
| M-002; DEF-005, DEF-006 · ASSUMPTION / DEFINITION | Four planar labels, quadratic inertia, collective width reward, and a scale-matched pair baseline. One coefficient sets absolute size. | [Model and sources](models/M-002.md) |
| R-005, R-006 · DERIVED | For unit width coefficient the global minimum is -9/8 at side 3/2. The five normal Hessian eigenvalues are 1/2, 1/2, 1, 1, 1. The static sharp bound is a case of the established Gaussian propeller inequality. | [Proof and equality cases](proofs/CP-002.md) |
| CE-001; FAIL-004 · COUNTEREXAMPLE / FAILURE | Side-one rhombi are stationary for the collective objective. Exact square initialization can persist above the minimum. | [Counterexample](proofs/CP-002.md#r-006--local-attraction-and-its-scope) |
| R-007, R-008 · DERIVED | The symmetric six-pair baseline has a cubic saddle at the triangle and a local minimum at a square. With both rewards, the triangle stays locally attracting for every positive collective fraction. The optimized square beats it for pair weight greater than 0.737399124... | [Calculations](proofs/CP-002.md#r-007--the-equal-pair-baseline-has-a-cubic-saddle) |
| EXP-002 · EXPERIMENT | A perturbed triangle returns toward equilibrium. Signed displacements resolve the pairwise cubic. A 25-point grid at the crossing found a square tied with the triangle to numerical precision. | [Script](experiments/cp002.py), [raw output](data/EXP-002.json), [run and review record](reviews/CP-002.md) |

**Status.** The CP-001 audit and two independent mathematical derivations were completed in separate agent contexts. REV-001 identifies what each reviewed. Formal verification is open. The tensor source identifies price on compatible Euclidean flats. It supplies neither the proposed competition law nor its scale. No physical or novelty claim follows.

**Next action · Q-005 (open).** In the calibrated interpolation of DEF-006, determine whether the triangle remains globally minimizing up to the triangle/square crossing. At the crossing, either exhibit a centered shape with reward divided by square root of inertia exceeding the square root of three, or prove an upper bound over all planar shapes, including boundary strata. For a fixed normalized shape the reward is affine in the mixture parameter. A bound at the crossing together with R-005 at zero would therefore settle the entire preceding interval. Start with asymmetric quadrilaterals and off-center triangle configurations. The finite search in EXP-002 only samples lattice shapes.

Q-001 and Q-003 now have a positive scale-dependent example. Q-002's dynamical extension has a concrete baseline distinction. Characterizing all attraction basins and choosing a collision law remain open. Generating prices from a deeper process (FAIL-003) and oscillatory feedback (Q-004) remain separate unresolved questions.

To resume, read [M-002](models/M-002.md) and [R-008](proofs/CP-002.md#r-008--a-stable-triangle-can-lose-the-energy-comparison), then run `python3 -m unittest discover -s tests -v`. The [cycle record](reviews/CP-002.md) gives the source commits, runtime, unavailable usage metadata and verification boundaries.
