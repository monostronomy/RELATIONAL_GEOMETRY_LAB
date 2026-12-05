# SITE-015 · Build the mean-width and price explorer (V6)

**Status** Planned. **Slice** 3. **Depends on** [SITE-010](SITE-010.md), [SITE-006](SITE-006.md).

**Deliverable.** Let the reader move two to six labeled points, rotate the projection direction and vary integer q. Show the exact half-perimeter/segment/singleton width, current projection and W log2 q. Display the caption qualification "Source (SRC-001), not checked by the lab" and link to the ledger's precise scope for the full source proof. The R-018 and R-014 subpanels use derived results to test candidate distances and dimensionality.

**Touches in the site repository.** `src/figures/mean-width/`, `src/pages/explore/mean-width.*`, `model m-002 and home wrappers`, `tests/figures/width*`. These are proposed implementation boundaries.

## Acceptance

1. Pass WIDTH for one coincident location, a segment, a square and an interior point. Compare the normalized directional average to exact hull width. When q=1 price is zero. Doubling q adds W. Keyboard point movement must produce the same values as dragging.
2. With four equal positive weights the distances are Euclidean of minimum dimension three, so there is no faithful planar drawing. Use the pinned non-Euclidean star and zero-weight cases to catch division by zero and false planar layouts. A diagram claiming Source was independently verified must fail.
3. Provide abbreviated home/model views and full explorer using one calculation. Save table values, accessible point controls and citation with the source theorem's Euclidean-flat hypothesis on the displayed law.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-015`. Apply [WIDTH](../site-evals.md#width), [SEM](../site-evals.md#sem), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
