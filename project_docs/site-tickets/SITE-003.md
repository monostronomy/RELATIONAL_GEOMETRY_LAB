# SITE-003 · Render proofs, equations and cross-references

**Status** Planned. **Slice** 1. **Depends on** [SITE-002](SITE-002.md).

**Deliverable.** Support dollar and escaped inline/display delimiters in Markdown text nodes. Render KaTeX HTML and MathML at build time with strict errors, self-host CSS/fonts and notices. Preserve author tags. Resolve paths relative to the referring lab file, GitHub heading slugs, duplicate headings and same-section references. Provide pinned-source fallbacks for intentionally unstaged routes.

**Touches in the site repository.** `src/plugins/remark-tex-delims.*`, `remark-lab-links.*`, `rehype-eq-anchors.*`, `src/components/Math*`, `tests/reader/`. These are proposed implementation boundaries.

## Acceptance

1. Render fixtures from the README, CP-003 and CP-005-standing plus aligned, matrix and boxed expressions. Check nonempty MathML, byte-exact Copy LaTeX, original numbering and zero browser math requests. Code spans and fenced examples with dollars or parentheses stay literal.
2. Use two sections both tagging (1), a duplicate heading, a bare numeric parenthesis in prose, and a bare ID next to an existing Markdown link. Assert distinct targets, no nested anchors and no false equation links. Bad math, an ambiguous equation reference or a broken target produces the source location and fails the build.
3. Keyboard-focus the scrollable wide equation, follow the source ID and return with Back. Preserve visible overflow controls and lab link-row order. Pin any external-to-site lab-file fallback to its source commit and exact anchor.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-003`. Apply [MATH](../site-evals.md#math), [SEM](../site-evals.md#sem). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
