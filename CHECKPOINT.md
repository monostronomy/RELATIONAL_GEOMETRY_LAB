# CP-003 · When four planar sites change shape

**Q-005 is resolved.** In the calibrated model M-002, an equilateral triangle with its fourth site at the center is the unique lowest-energy shape below pair weight $t_*=0.737399124\ldots$. At the crossing it ties with the square, and every other shape has higher energy. Above the crossing the square uniquely minimizes. Uniqueness here allows rigid motions and relabeling at the optimal scale. The comparison includes all asymmetric, collinear and coincident configurations. [Exact threshold, energies, sizes and proof](proofs/CP-003.md)

**What changed.** R-008 compared two candidate shapes. R-009 bounds every shape by using either the barycentric coordinates of an interior site or the intersection of the diagonals of a quadrilateral. R-010 interpolates the resulting inequalities and optimizes the common scale. The triangle still attracts nearby configurations for $t_*<t<1$ by R-008, even though the square has strictly lower energy. [Model](models/M-002.md) · [Local stability](proofs/CP-002.md#r-008--a-stable-triangle-can-lose-the-energy-comparison)

| Research record | Status and scope |
| --- | --- |
| M-001, R-001 to R-004, EXP-001 | Compatible distances reconstruct Euclidean geometry. Purely attractive dynamics contract it. [Founding ledger](relational_geometry_research_ledger.md) |
| M-002, DEF-005 and DEF-006, R-005 to R-008, CE-001, FAIL-004, EXP-002 | Collective width selects the triangle and center. The pure pair model has a cubic saddle there. The old grid run remains a floating-point baseline. [Proofs](proofs/CP-002.md) · [Audit and replay](reviews/CP-002.md) |
| R-009 and R-010 · DERIVED | Sharp crossing bound, pure pair bound and complete global classification on $0\leq t\leq1$. [Proof and equality cases](proofs/CP-003.md) |
| SRC-006 to SRC-008 · SOURCE | Equal-target multidimensional scaling supplies prior work on the pure pair square and the triangle saddle, including cubic descent. [Exact change of objective and sources](reviews/CP-003.md#relation-to-multidimensional-scaling) |

**Review.** CYCLE-003, 2026-12-05 UTC. Separate Codex research contexts developed and challenged the bounds. An independent reader checked the assembled proof and identified a missing triangle qualifier, now corrected. The result has a handwritten proof. Formal verification and a comprehensive priority search remain open. The competition law and Euclidean geometry are assumptions of M-002. [REV-002 and run record](reviews/CP-003.md)

**Next action · Q-006 (open).** At $t_*$, what is the smallest energy rise required to pass continuously from the triangle with its center to the square? Optimize scale along each centered shape of unit inertia. Construct an explicit path for an upper bound. For a lower bound, use the first point at which the fourth site reaches the boundary of the triangle, including degenerate limits, and compare the bounds. [Restart instructions](HANDOFF.md)

The origin of the input geometry (FAIL-003), a law for continuing dynamics through collisions, and oscillatory feedback (Q-004) remain open.
