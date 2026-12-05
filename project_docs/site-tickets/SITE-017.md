# SITE-017 · Show the circulating field and stationary triangle (V10)

**Status** Planned. **Slice** 3. **Depends on** [SITE-008](SITE-008.md), [SITE-010](SITE-010.md).

**Deliverable.** Use the same stage for R-016's closed-form radius and internal rotation. Animate the field arrows and show radius/frequency versus amplitude. Distinguish the geometry's contraction from internal rotation, and R-019's small-amplitude scope from R-021's finite-amplitude result.

**Touches in the site repository.** `src/figures/circulating/`, `model m-003 and standing-wave explorer wrappers`, `tests/figures/circulating*`. These are proposed implementation boundaries.

## Acceptance

1. Check A=0 gives (r,omega)=(1,sqrt(8)), and A=sqrt(3)/2 gives (1/2,sqrt(5)) to 1e-12. At positive amplitude the four site positions are fixed across time and the internal field advances by a quarter turn in a quarter period.
2. Mutations that rotate the sites, swap angular frequency for turns per time, or use the standing-wave breathing trajectory must fail. Switching between the two tabs cannot start playback or leave stale axes/units behind.
3. Publish the independent numerical table, static frames with phase labels, and full explorer/compact-page parity report.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-017`. Apply [DATA](../site-evals.md#data), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
