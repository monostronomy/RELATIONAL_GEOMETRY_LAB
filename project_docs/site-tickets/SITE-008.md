# SITE-008 · Animate the standing wave with honest scale controls (V1)

**Status** Planned. **Slice** 1. **Depends on** [SITE-006](SITE-006.md).

**Deliverable.** On the proof page integrate the two R-017 equations and overlay the R-024 asymptotic series from the pinned proof. Document initial data, time step, truncation order and model-time units. The four-site view and time traces share one clock. Reuse it in the later full explorer.

**Touches in the site repository.** `src/figures/standing-wave/`, `src/pages/proofs/cp-005-standing.*`, `tests/figures/standing*`. These are proposed implementation boundaries.

## Acceptance

1. At A=0, radius is one and field zero for the entire run. At saved small amplitudes compare the independent shooting/period data and step-halving errors in V1. Distinguish the estimated starting radius from a shot periodic orbit. An approximate initialization cannot promise exact periodicity.
2. At A=0.08 verify the leading peak-to-peak swing, twice-per-cycle breathing and sign reversal of the field at a half cycle. At 0.15 keep numerical-only status visible. A missing range certificate hatches every unquantified positive setting. Reject any invented proven boundary or certified sampled point.
3. Verify displayed magnification as a ratio of rendered displacements relative to radius one, the stage HUD and True scale, including after reset and URL reload. Scrubbing preserves numerical readouts and never changes source evidence.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-008`. Apply [V1](../site-evals.md#v1), [DATA](../site-evals.md#data), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
