# SITE-016 · Show the five linearized mode shapes (V2)

**Status** Planned. **Slice** 3. **Depends on** [SITE-008](SITE-008.md), [SITE-010](SITE-010.md).

**Deliverable.** Export mode directions from the pinned cp006 basis and auxiliary basis without running the experiment. Label the displacement channel, reference configuration and frequency convention. Add the mode picker to the standing-wave explorer and the compact Floquet proof figure.

**Touches in the site repository.** `scripts/export-modes.*`, `src/figures/modes/`, `src/pages/explore/standing-wave.*`, `proof wrapper cp-005-floquet`. These are proposed implementation boundaries.

## Acceptance

1. Check the projection back to the pinned coordinate order, zero sums, norms and parallel/perpendicular directions with independent fixtures. Deduplicate symmetry copies explicitly. Show all five modes in the documented color, marker and order. The zero-amplitude reference frequencies agree with R-025.
2. Selecting one mode updates the stage, readout, legend and accessible table together. Every animation displays Linearized mode shape and starts paused. A swapped field channel, a rotated site marker in place of a displacement arrow, or running EXP-003 during basis export fails.
3. Retain a basis export diff, mode-by-mode keyboard replay and a true-scale/reduced-motion screenshot on both routes.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-016`. Apply [DATA](../site-evals.md#data), [VIEW](../site-evals.md#view), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
