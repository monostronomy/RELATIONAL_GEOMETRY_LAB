# SITE-006 · Build one accessible figure and motion framework

**Status** Planned. **Slice** 1. **Depends on** [SITE-004](SITE-004.md), [SITE-005](SITE-005.md).

**Deliverable.** Provide evidence-aware Figure, validated labData, palette resolution, indexed captions, static SVG and data/list alternatives. Stage handles pixel density, step/reset/scrub, off-screen pause, reduced motion, and true scale. Use Canvas 2D for motion, SVG for fixed diagrams and build-time Plot for charts. Factor one small RK4 for the reduced equations.

**Touches in the site repository.** `src/components/figures/{Figure,Stage,SiteDiagram}*`, `src/lib/{labData,tokens,rk4}*`, `tests/figures/`. These are proposed implementation boundaries.

## Acceptance

1. Use a two-panel fixture with one measured layer and one derived layer. Toggle a theme without changing series identity, reordering data or resetting the reader's parameters. Every layer names its evidence and every declared data key is checked.
2. At load, after scrolling off-screen and under reduced motion, test the frame counter and observable state per ACCESS. Test keyboard-only points/controls, tap targets, table parity, DPR 1/2 and 1x true-scale calibration. With JS disabled or print enabled the exact same source snapshot has a visible labeled static frame.
3. Independently test RK4 on a known oscillator under step halving before using the solver in V1. Deleting an accessible equivalent, evidence kind or source entry must produce a named failure. Save the chart accessibility tree and the numerical test output.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-006`. Apply [VIEW](../site-evals.md#view), [ACCESS](../site-evals.md#access), [DATA](../site-evals.md#data). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
