# SITE-011 · Show the triangle-square energy crossing (V4)

**Status** Planned. **Slice** 2. **Depends on** [SITE-009](SITE-009.md).

**Deliverable.** Draw both scale-optimized shapes and the closed-form energy branches against pair weight t. Show the current weight, the tie and the citation R-010. The shape and energy chart must agree for keyboard slider, click and initial URL state.

**Touches in the site repository.** `src/figures/crossing/`, `proof wrapper cp-003`, `tests/figures/crossing*`. These are proposed implementation boundaries.

## Acceptance

1. Independently evaluate E_triangle=-3/2 and E_square=-2*((1-t)*sqrt(2/3)+t*(1+sqrt(2))/(1+sqrt(3)))². At t=0 the triangle wins, at 1 the square wins, and at 0.737399124047507 both energies agree within 1e-10. Test values immediately on both sides.
2. Use scientific values for classification before formatting or rounding. Swapping branches must fail. At the actual crossing both minimizers are labeled. At nearby weights rounding to the same displayed decimal cannot create a false tie. Distinguish switching minimizers from a time evolution.
3. Save the numeric checkpoint table, static SVG at the crossing and an accessible slider replay from one endpoint to the other.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-011`. Apply [DATA](../site-evals.md#data), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
