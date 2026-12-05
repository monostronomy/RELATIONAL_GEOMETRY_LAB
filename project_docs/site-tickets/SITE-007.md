# SITE-007 · Render the five EXP-003 frequency panels (V3)

**Status** Planned. **Slice** 1. **Depends on** [SITE-006](SITE-006.md).

**Deliverable.** Build the five A² small multiples, error plot and shared-limit plot from the saved JSON. Put the compact version beside R-033 when its page is present. Draw predictions hollow/solid, measured data as points, label both resolutions and distinguish extrapolation. Make full values available by keyboard and in the table.

**Touches in the site repository.** `src/figures/exp003/`, `src/pages/experiments/exp-003.*`, `tests/figures/exp003*`. These are proposed implementation boundaries.

## Acceptance

1. Use the independent V3 oracle in the evals. Match 8 records, 5 keys and 40 measured half-coefficients. Test shared limits, signed high-field shifts, full versus half shear and all five two-point extrapolations. Require finite output for the zero/small log-error fixture.
2. Shuffle JSON records and keys. Plotted data must be invariant. Swap a mode, remove the 128-step record, or substitute the full shear prediction into a half panel. The contract must fail. Treat the integration-step difference as numerical spread, with period and units explicit.
3. Compare SVG marks, labels and table against the independent extraction. Capture dark/light, keyboard and no-JS evidence. Caption separates testing the perturbation calculation from the mathematical confinement result.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-007`. Apply [DATA](../site-evals.md#data), [V3](../site-evals.md#v3), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
