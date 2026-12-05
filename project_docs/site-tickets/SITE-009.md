# SITE-009 · Deliver the three-page slice on a read-only preview

**Status** Planned. **Slice** 1. **Depends on** [SITE-007](SITE-007.md), [SITE-008](SITE-008.md).

**Deliverable.** Assemble exactly the three planned public content routes for slice 1 and its assets. Home leads with the current result and open questions. Serve remaining source references against the pinned lab commit. Connect the public site repo to a Pages preview, pin the build environment, produce static dist and required checks. Set owner-only production controls before a live release.

**Touches in the site repository.** `src/pages/{index,proofs,experiments}/`, `public/{_headers,_redirects}`, `site CI`, `Cloudflare Pages settings`. These are proposed implementation boundaries.

## Acceptance

1. On the preview, a new reader can go from the home page to R-024, identify the formula versus numerical motion, and find the raw data from EXP-003. Each visit shows the correct SHA/date. Removing JS leaves math, the static stages, captions, data and provenance visible.
2. Run the STATIC and RELEASE negative checks for functions, storage, inline scripts, form actions and fork isolation. Test real response headers, not only the checked-in header file. Prove missing content or failed CI blocks merging. Inspect all three pages in print and at mobile width.
3. Save the commit-specific preview URL, three-page route crawl, network trace, a11y output and screenshots for mono. Slice 1 passes at a reviewed preview. Any production publication requires mono's merge. Later diagrams and the custom domain do not block this preview.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-009`. Apply [STATIC](../site-evals.md#static), [RELEASE](../site-evals.md#release), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
