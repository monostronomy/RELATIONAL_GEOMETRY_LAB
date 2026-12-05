# SITE-005 · Enforce evidence, attribution and publication wording

**Status** Planned. **Slice** 1. **Depends on** [SITE-002](SITE-002.md), [SITE-003](SITE-003.md).

**Deliverable.** Require figure manifests with figure/panel evidence, source IDs, file/key dependencies, expected classifications, statement fingerprint, rights and planned routes. Resolve claim classification, open/closed disposition and formal review independently. Tag site-written copy separately from verbatim lab material, including chart labels, captions, accessible descriptions and search snippets.

**Touches in the site repository.** `src/content/evidence.*`, `src/plugins/remark-figures.*`, `src/components/{Claim,Provenance}*`, `tests/integrity/`. These are proposed implementation boundaries.

## Acceptance

1. At this pin the open index includes Q-018, Q-027, Q-031 and FAIL-003. Partial derived answers link back to their Open question. Neither an open question nor speculation appears as a result. Every rendered page carries commit/date, linked attribution and licenses. Source material keeps its original notices.
2. Omit an evidence prop, remove a data key, change a dependency label, or use the strong words from Site §2 without an exact signed exception in site copy. Each mutation must fail with figure/ID and source location. Literal author wording still renders, and changing a signed string invalidates its exception.
3. Mixed panels distinguish a source law, derived relationship, measured input, and an illustrative browser calculation. The same distinctions survive in captions, legends, tables, SVG alternatives and screen-reader text. Review reports and AI agreement cannot mint a verifier badge.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-005`. Apply [SEM](../site-evals.md#sem), [DATA](../site-evals.md#data). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
