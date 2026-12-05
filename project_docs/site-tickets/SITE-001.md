# SITE-001 · Pin the lab and bootstrap the static site

**Status** Planned. **Slice** 1. **Depends on** None.

**Deliverable.** Create the public site repository under mono's account when implementation begins. Use Astro static output, strict TypeScript, pinned Node/pnpm and a frozen lockfile. Start with the baseline recorded in the plan. Build from the local submodule only. Emit its full commit and commit date, attribution and license map. Inventory license notices for bundled code and fonts.

**Touches in the site repository.** `astro.config.*`, `package manifest and lockfile`, `.node-version`, `.gitmodules`, `content/lab`, `src/content/`, `build.json generator`. These are proposed implementation boundaries.

## Acceptance

1. From a fresh recursive checkout, build twice with a frozen lockfile. The published research manifest and data hashes must match between builds. Compare the SHA to git rev-parse in content/lab, even when the site commit differs.
2. Build with a deliberately empty submodule and with an expected pin that disagrees with HEAD. Each must stop before rendering, identifying the submodule and expected/actual pin. A build of a detached historical pin must never silently pick latest main.
3. Inspect the output and network log. The home stub is static HTML and the build has made zero edits in content/lab. Retain the reproducibility manifest and the empty-pin failure log.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-001`. Apply [PIN](../site-evals.md#pin). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
