# SITE-022 · Rerun each saved experiment on demand

**Status** Planned. **Slice** 4. **Depends on** [SITE-020](SITE-020.md), [SITE-007](SITE-007.md), [SITE-013](SITE-013.md).

**Deliverable.** Launch pinned official Pyodide in a dedicated worker only on Run. Provide the reviewed Python files as the experiments package so cp006 can import .cp002. Run the pinned module entry point unchanged, compare its JSON and show meaningful differences, progress, cancel, retry and failed download states. Keep browser output labeled Illustration.

**Touches in the site repository.** `src/workers/replay.*`, `src/components/Replay*`, `experiment wrappers`, `public/_headers`, `tests/replay/`. These are proposed implementation boundaries.

## Acceptance

1. Run both modules in a real browser. Use the per-field comparison rules in REPLAY, compare all keys/records/arrays, and show runtime-version metadata separately. Changing one matrix entry outside tolerance, a sign, an array dimension or a missing key must identify the exact path and suppress Matches.
2. Verify zero Pyodide/CDN requests on load, including when figures hydrate. Once Run is pressed only the pinned bootstrap assets and declared same-origin experiment inputs are read. Once ready the worker completes offline. Cancel or error and retry leave one active worker at most and do not change the saved record.
3. Pass with the actual enforced CSP on a preview, responsive keyboard controls during the run, and no content saved across tabs. Save both browser-vs-native reports, network trace and failure-state screenshots.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-022`. Apply [REPLAY](../site-evals.md#replay), [STATIC](../site-evals.md#static), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
