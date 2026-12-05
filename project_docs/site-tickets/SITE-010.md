# SITE-010 · Publish the reader catalog, search and confinement card (V9)

**Status** Planned. **Slice** 2. **Depends on** [SITE-009](SITE-009.md).

**Deliverable.** Generate wrappers for every in-scope lab file and the public route inventory in the build plan. Index the ledger for definitions that have no standalone page. Give both experiments an evidence page with native command and data download. Include CP-001 as the founding entry and subsequent checkpoint timeline. Pagefind searches IDs, titles and prose against the built site.

**Touches in the site repository.** `src/pages/{proofs,models,reviews,results,open,sources,checkpoints,about,experiments}/`, `src/figures/confinement/`, `Pagefind config`. These are proposed implementation boundaries.

## Acceptance

1. At the baseline compare routes to 26 proof files, two model files, six reviews and the two saved experiment datasets. Each R-001 through R-041 resolves exactly once to its canonical entry. Test R-041, a partial answer, a historical Q and a source-only record. Downloaded JSON must byte-match its pinned blob.
2. Open and results filters match the semantic index. Test keyboard search, exact ID lookup, empty query, no matches and navigation without JS. On /open/ and the original R-030 proof, V9 preserves each statement's scope and links forward to R-041. The open Q-031 strip has no numeric ticks or invented time constants.
3. Delete a wrapper or add a new proof/data fixture. Surface its path in the sync inventory. Undeclared content or a broken local link fails publication. A known intentionally deferred route uses a visible pinned-source fallback. Include a content-coverage and search report.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-010`. Apply [SEM](../site-evals.md#sem), [MATH](../site-evals.md#math), [DATA](../site-evals.md#data). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
