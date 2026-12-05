# SITE-019 · Plot rational shear estimates and unknown coefficients (V11)

**Status** Planned. **Slice** 4. **Depends on** [SITE-010](SITE-010.md), [SITE-006](SITE-006.md).

**Deliverable.** Draw a precomputed, labeled log-axis sequence using p=(q+1)/8, c_s=1555/84816 and A_q² approximately 1/(8c_s q). State whether the x axis shows A_q or A_q². Distinguish exact rational phases/counts, asymptotic locations, and unknown numerical coefficient values.

**Touches in the site repository.** `src/figures/resonances/`, `proof wrapper cp-007-resonance`, `tests/figures/resonances*`. These are proposed implementation boundaries.

## Acceptance

1. For q=7,15,23,31 independently enumerate permitted powers and get 1,3,4,5. Check p/q is reduced, only q congruent to 7 mod 8 appears, and doubling the scale behaves as the correct axis variable. Limit the displayed q window explicitly.
2. R-037 guarantees an actual small wave only for sufficiently large q. No plotted asymptotic point may be labeled a certified measured location. Coefficient values are hatched and labeled Values not computed. Reject numeric zero placeholders and captions that infer instability.
3. Retain the independent integer count, floating-point location comparison and accessible table with separate columns for value status, exact ratio and approximate location.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-019`. Apply [DATA](../site-evals.md#data), [SEM](../site-evals.md#sem), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
