# Restart from CP-002

Monostronomy (Mono) is the human collaborator. Open the Relational Geometry Lab checkout in a fresh session and use this restart prompt:

> Read HANDOFF.md and CHECKPOINT.md. Verify the checkout and current branch. Resume from Q-005. Test whether an asymmetric four-site planar configuration beats the equilateral triangle and optimized square at their energy crossing. Preserve any witness, bound or failed search with its assumptions.

**Working state.** CP-002 is complete. R-005 through R-008 establish the minimum, local attraction, a pairwise cubic saddle, and a parameter range where a locally attracting triangle is beaten by a square. See [the checkpoint](CHECKPOINT.md), [model](models/M-002.md), [proof](proofs/CP-002.md) and [independent review](reviews/CP-002.md). The [raw experiment](data/EXP-002.json) and the signed path in R-007 give numerical starting checks.

**First calculation.** At the exact crossing from R-008, center a candidate and normalize its inertia to one. Evaluate the calibrated reward. A value strictly greater than the square root of three beats both reference shapes after optimizing scale. Seek an exact or certified witness before treating a small floating-point excess as a counterexample. The saved lattice excess in energy magnitude is about two parts in ten quadrillion.

**Repository check.** Run `git status --short --branch`, then `python3 -m unittest discover -s tests -v`. The standard library suffices. CI checks Python 3.11 and 3.14. For the producing run, use `python3 -I experiments/cp002.py`. The repository itself is the publication target for this cycle.

**Open items.** Q-005 permits all planar shapes. Rules for evolution through collisions, an informational source for the initial geometry, and oscillatory feedback are separate investigations. A Lean proof and a complete originality search remain open. The pull request records CI and the independent branch review. [CP-002 integration record](https://github.com/monostronomy/RELATIONAL_GEOMETRY_LAB/pull/2)
