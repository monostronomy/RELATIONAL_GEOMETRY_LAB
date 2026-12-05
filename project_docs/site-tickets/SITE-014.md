# SITE-014 · Map the energy barrier and its two downhill branches (V5)

**Status** Planned. **Slice** 3. **Depends on** [SITE-010](SITE-010.md), [SITE-011](SITE-011.md).

**Deliverable.** Compute the scale-optimized energy rise on the axial slice on a roughly 400 by 400 grid. Show the four landmarks, edge/kite contours, hover/tap shape and rise. Compute both downhill paths at build time. Add a draggable and keyboard-movable start point. Label each numerical path as an illustration and distinguish a shape-space descent from a projected physical trajectory.

**Touches in the site repository.** `src/figures/landscape/`, `scripts/landscape*`, `proof wrapper cp-004`, `src/pages/explore/landscape.*`, `tests/figures/landscape*`. These are proposed implementation boundaries.

## Acceptance

1. Evaluate the four off-grid coordinates in LAND against the analytical formula, independently of raster binning. Check scaling/translation invariance and guard zero inertia. At a focused coordinate the four positions, numerical readout and table represent the same shape. Verify both named contours and the sequential scale direction in both themes.
2. For two perturbations on opposite sides of the kite, run step halving and record endpoints, energy history and the signed crossing diagnostic from R-023. If using ordinary descent on a 2D chart, label that algorithm explicitly. Only a trajectory demonstrably following the physical gradient may be named as such.
3. Save numerical landmark/branch reports, a no-JS figure, the keyboard alternative and separate legend entries for computed paths and derived levels. A swapped edge/kite label, a missing endpoint or a false Derived path must fail.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-014`. Apply [LAND](../site-evals.md#land), [DATA](../site-evals.md#data), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
