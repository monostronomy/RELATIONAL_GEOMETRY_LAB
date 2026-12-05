# SITE-023 · Qualify the full site for release and recovery

**Status** Planned. **Slice** 4. **Depends on** [SITE-009](SITE-009.md), [SITE-010](SITE-010.md), [SITE-011](SITE-011.md), [SITE-012](SITE-012.md), [SITE-013](SITE-013.md), [SITE-014](SITE-014.md), [SITE-015](SITE-015.md), [SITE-016](SITE-016.md), [SITE-017](SITE-017.md), [SITE-018](SITE-018.md), [SITE-019](SITE-019.md), [SITE-020](SITE-020.md), [SITE-021](SITE-021.md), [SITE-022](SITE-022.md).

**Deliverable.** Run every slice's gates on the exact release SHA. Finish print across all page types, manual comprehension tasks and color-vision review for V3 and V5. Confirm the intended custom hostname with mono at cutover. Record current production SHA, rollback target and a repeatable restore check.

**Touches in the site repository.** `tests/release/`, `print styles`, `public/{_headers,_redirects}`, `site release record and Pages settings`. These are proposed implementation boundaries.

## Acceptance

1. On the preview, run the release matrix in the eval protocol. Every served page and figure has accessible fallback, attribution and the exact pin, all internal links/anchors resolve, the two JSON downloads hash-match and current open items retain their status. Triage and rerun failed cases.
2. Have at least one reader with color-vision deficiency assess V3/V5 using the specified tasks. Save anonymized outcomes and changes. Check real print/PDF samples for a long proof, wide equations and figures. Preserve captions, tags, notes, external addresses and provenance. Controls are absent.
3. With mono's site merge, verify production content, TLS/hostname, headers, redirects and build.json match the reviewed artifact. Exercise rollback on a disposable preview or approved release rehearsal, verify the restored SHA and both data hashes. A successful build alone does not close release.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-023`. Apply [ACCESS](../site-evals.md#access), [STATIC](../site-evals.md#static), [SYNC](../site-evals.md#sync), [RELEASE](../site-evals.md#release). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
