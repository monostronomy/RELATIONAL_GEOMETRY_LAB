# SITE-013 · Sync lab changes by reviewed pull request

**Status** Planned. **Slice** 2. **Depends on** [SITE-009](SITE-009.md).

**Deliverable.** Handle lab-updated dispatch and daily fallback using only the canonical lab main that the site job fetches itself. Compare immutable pins, build the candidate once, attach change inventory/checks/preview and open or reuse sync/<full-lab-SHA>. Record last observed trigger and scheduled fallback. The lab-side sender and its fine-grained site-only Contents-write credential are mono's later lab change.

**Touches in the site repository.** `.github/workflows/ in the site repository`, `scripts/sync*`, `fixtures/sync/`, `site operations record`. These are proposed implementation boundaries.

## Acceptance

1. Replay identical, concurrent and out-of-order dispatch/schedule fixtures. Same pin produces no branch or PR, two triggers for one new pin produce one PR, and stale jobs cannot move the live or candidate pin backwards. Newer pins supersede or visibly invalidate older proposals. Payload ref/SHA/URL has zero effect on the selected source.
2. Break a referenced key or change a claim classification in a simulated upstream commit. A report identifies affected figures and newly uncovered files, the candidate cannot merge, and the live SHA stays unchanged. Demonstrate a missed ping caught by the schedule and a safe retry after a failed run.
3. Verify required CI applies to the exact candidate commit regardless of how the PR was opened. An old check on the workflow's default-branch SHA is insufficient. A same-repo sync PR gets a permitted preview. Fork code remains secret-free. Only mono merges site PRs. Retain two trigger traces, a failed run and the PR/preview evidence.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-013`. Apply [SYNC](../site-evals.md#sync), [STATIC](../site-evals.md#static), [RELEASE](../site-evals.md#release). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
