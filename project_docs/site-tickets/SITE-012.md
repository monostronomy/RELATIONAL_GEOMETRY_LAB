# SITE-012 · Replace the research diagram with its evidence key (V7)

**Status** Planned. **Slice** 2. **Depends on** [SITE-009](SITE-009.md).

**Deliverable.** Match the README's known Research direction block and replace it with static hand-written SVG. Preserve five named concepts, the directions of the arrows, edge text and the author's exact adjacent caption. Show a Schematic figure and Speculative badge.

**Touches in the site repository.** `src/plugins/remark-mermaid-swap.*`, `src/figures/research-direction/`, `home wrapper`, `tests/content/diagram*`. These are proposed implementation boundaries.

## Acceptance

1. Count three solid sequence edges, one dotted proposed feedback edge directed from Harmonics to Information, and two dashed Investigate edges ending at Emergent organization. Assert the caption text node is exactly "This diagram represents a research program, not a proven mathematical or physical mechanism." and matches the pinned README.
2. A second Mermaid block or a meaningful edit to the known graph must fail with path and line and appear in the sync report. Missing caption, reversed edge and all-solid variants must fail. Compare the accessible relationship list with the six SVG edges.
3. Check the home page at mobile width and in print with JS disabled. Labels and line patterns remain distinguishable in grayscale and the browser requests zero Mermaid assets.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-012`. Apply [SEM](../site-evals.md#sem), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
