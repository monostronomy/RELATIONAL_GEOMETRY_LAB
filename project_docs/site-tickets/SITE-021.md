# SITE-021 · Show the centered Floquet spectrum and measured blocks (V13)

**Status** Planned. **Slice** 4. **Depends on** [SITE-010](SITE-010.md), [SITE-007](SITE-007.md).

**Deliverable.** Separate R-025's full centered spectrum and limiting phases from numerical eigenvalues computed by the site from the two saved projected matrices. Document coordinate order, multiplicity, period convention and numerical method. Site-computed eigenvalues are Illustration over Measured input.

**Touches in the site repository.** `scripts/floquet-spectrum.*`, `src/figures/floquet/`, `proof wrapper cp-005-floquet`, `tests/figures/floquet*`. These are proposed implementation boundaries.

## Acceptance

1. At the small-wave theorem level count 18 nonreal multipliers and six at one (three neutral pairs). Draw limiting conjugate phases ±1/4, ±1/sqrt(8) and ±(sqrt(7)/2 - 1) with the documented multiplicities. A saved row contains two 6x6 blocks, not a saved 24x24 matrix.
2. At both resolutions validate numerical reciprocal/conjugate pairing and the three nonneutral phases of the reflection block against the source phase readouts. Use characteristic residuals or the recorded reciprocal sums for neutral pairs, where a repeated root is ill-conditioned. Reject an implementation that snaps numerical roots to the circle or silently pads missing modes.
3. Save per-block residuals and the comparison tolerance justified from saved symplectic defects and the two grids. No-JS SVG and table distinguish prediction, measured matrix and computed eigenvalues in words.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-021`. Apply [DATA](../site-evals.md#data), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
