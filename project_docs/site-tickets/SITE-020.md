# SITE-020 · Publish the recorded EXP-002 snapshot series (V12)

**Status** Planned. **Slice** 4. **Depends on** [SITE-010](SITE-010.md), [SITE-006](SITE-006.md).

**Deliverable.** Build measured small multiples and a stepped, keyboard-usable scrubber from the saved consensus and collective snapshots. Show the cubic table, lattice crossing and source command. Read recorded times from the data.

**Touches in the site repository.** `src/figures/exp002/`, `experiment exp-002 wrapper`, `tests/figures/snapshots*`. These are proposed implementation boundaries.

## Acceptance

1. At the baseline there are six snapshots of three consensus points and six of four collective points, twelve cubic rows and the saved lattice crossing. Compare each displayed coordinate to the corresponding saved array and its stored point order. Verify first, last and reset frames.
2. Shuffle the order of object keys, remove one time, swap series or pass a nonfinite coordinate. Key order is harmless. Malformed or mismatched records fail with their key. Stepping must land on recorded times and cannot present interpolated points as Measured.
3. The static overview and accessible tables expose all snapshots with JS off. Save SVG-to-JSON comparisons and a keyboard recording of the last frame on both themes.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-020`. Apply [DATA](../site-evals.md#data), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
