# CP-004 · The energy barrier between four-site minimizers

**Q-006 is resolved.** At the triangle/square crossing in M-002, the least energy rise required to move continuously between the two shapes is $0.0177474839317\ldots$ above their common minimum of $-3/2$. An optimal path exists. Every optimal path passes through a convex kite. Its fourth site has already crossed the triangle's edge, which alone costs only $0.0137095387122\ldots$ at the best contact. The result covers paths with collisions and changes of hull. [Proof, path and coordinates](proofs/CP-004.md)

**How the bounds meet.** R-011 optimizes the energy at hull contact. R-012 constructs a path through symmetric kites, choosing the best height at each diagonal fraction. Every competing path must either pass through a higher-energy degeneracy or realize the same diagonal fraction as the critical kite. A bound on all quadrilaterals with that fraction forces the same barrier. Size is optimized at every shape. [Independent review and exact arithmetic](reviews/CP-004.md)

| Research record | Status and scope |
| --- | --- |
| M-001, R-001 to R-004, EXP-001 | Reconstruction from compatible distances and collapse under pure attraction. [Founding ledger](relational_geometry_research_ledger.md) |
| M-002, DEF-005 and DEF-006, R-005 to R-008, CE-001, FAIL-004, EXP-002 | Local attraction of the triangle and center, its pure pair cubic saddle, and comparison with the square. [Proofs](proofs/CP-002.md) · [Experiment and audit](reviews/CP-002.md) |
| R-009 and R-010 · DERIVED | Q-005 classifies all global minimizers. The equilateral triangle with its center wins below pair weight $t_*=0.737399124\ldots$, the square wins above it, and only the two tie at the crossing. [Global classification](proofs/CP-003.md) · [Prior work on the pair objective](reviews/CP-003.md) |
| DEF-007, R-011 and R-012 · DEFINITION / DERIVED | Exact first-contact cost and full path barrier at $t_*$. With the horizontal vertices fixed at $(\pm1,0)$ the critical kite has vertical vertices near $(0,1.23381804)$ and $(0,-0.19727835)$. [Barrier proof](proofs/CP-004.md) · [Rational certificate](tests/test_cp004.py) |

**Review.** CYCLE-004, 2026-12-05 UTC. Separate research contexts checked the geometry, critical-point calculation, lower bound over unrestricted paths and numerical enclosures. The proof is handwritten, with executable exact checks on its numerical comparisons. Formal verification and a comprehensive priority search remain open. [REV-003 and run record](reviews/CP-004.md)

**Next action · Q-007 (open).** Determine the Hessian signature of the critical kite at its optimal scale. Remove translations and rotation, separate the radial direction, and count the four remaining shape modes. This tests which small perturbations lead downhill at the barrier. [Restart instructions](HANDOFF.md)

The origin of the Euclidean input geometry (FAIL-003), evolution through collisions, and oscillatory feedback (Q-004) remain open.
