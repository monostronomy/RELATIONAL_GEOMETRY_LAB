# SITE-002 · Index the actual corpus and classify claims

**Status** Planned. **Slice** 1. **Depends on** [SITE-001](SITE-001.md).

**Deliverable.** Define canonical ID targets, source locations, first sentences, labels, review references and separate question disposition. Parse all ten ID families, including prose, heading-led and ledger entries. Resolve repeated mentions and range notation using definitions. Use a narrow source-cited manifest for genuinely ambiguous authoring, with source text fingerprint and review. Keep original text verbatim.

**Touches in the site repository.** `src/content/index.*`, `src/plugins/remark-claims.*`, `src/plugins/remark-lab-ids.*`, `tests/content/`. These are proposed implementation boundaries.

## Acceptance

1. Inventory the pin and round-trip all definition IDs to a source location. R-001 has a Source classification despite its R prefix. DEF-007 is recognized with the ID before its bold label. R-030 is Derived and points to open Q-018. Q-016 is a resolved historical question. FAIL-003 keeps its Failure classification and an open disposition.
2. Exercise duplicate canonical definitions, an unknown substantive label, a label-free ordinary paragraph, unresolved ID, IDs in a code block, footnotes and a stale exception. Invalid substantive records fail with path, line and ID. Ordinary prose and code examples render without invented badges.
3. Compare the ID catalog to an independently enumerated inventory from the ledger, proof headings and checkpoint. Record missing/ambiguous cases individually. No unreviewed default to Derived or formally verified.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-002`. Apply [SEM](../site-evals.md#sem). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
