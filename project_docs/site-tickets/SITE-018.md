# SITE-018 · Expose the reference graph with a matching text view (V8)

**Status** Planned. **Slice** 4. **Depends on** [SITE-010](SITE-010.md), [SITE-012](SITE-012.md).

**Deliverable.** Use the canonical ID index to build a layered SVG with checkpoints as columns. Draw actual references between entries, preserve their source anchors and distinguish kind, classification and open status. Add pan, zoom, focus and an equivalent nested list.

**Touches in the site repository.** `src/figures/reference-graph/`, `scripts/layout-graph.*`, `src/pages/results/graph.*`, `tests/figures/graph*`. These are proposed implementation boundaries.

## Acceptance

1. For a fixture with repeated mentions, a backward reference, two co-defined IDs, an isolated entry and a cycle, compare the directed edge set against explicit source links. Unresolved graph endpoints fail. Rebuilding the same pin yields the same node IDs and stable layout.
2. The list and diagram expose exactly the same nodes and edges. Keyboard users can follow any edge, including from R-037 to Q-027. The caption describes source references. It must not promise a formal proof dependency or put open IDs in the Results listing.
3. Save the graph/list set comparison, a readable no-JS alternative and a keyboard traversal from a result to an open question and back.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-018`. Apply [SEM](../site-evals.md#sem), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
