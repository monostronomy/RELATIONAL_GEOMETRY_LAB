# Acceptance evaluations for the public research reader

Use this as the test specification for the [delivery plan](buildplan.md). The commands below are interfaces to implement in the **site repository**. The lab checkout already supplies the independent Python tests, source text and numerical records. A check listed here is planned until its report exists for the candidate release.

## Running and recording a decision

| Invocation in the site repo | Expected evidence |
| --- | --- |
| `pnpm install --frozen-lockfile`, then `pnpm build` | A static `dist/` built from the recorded Node/pnpm versions and the pinned submodule. Build reaches a nonzero exit for invalid content. |
| `node scripts/evaluate.mjs SITE-007` (substitute a ticket ID) | Run the ticket's declared Vitest, browser, output checks and fixture mutations. Emit a case report with pass/fail, expected/actual values and artifacts. Unknown ID, zero discovered cases or a missing required artifact fails. Ticket 001 supplies the runner interface. |
| `node scripts/evaluate.mjs --slice 1` (also 2, 3, 4) | Run the cumulative release gates. Enumerate all required routes and figures for that stage and reconcile discovered counts. A pending human or hosted check is reported as pending, never green. |
| `python3 -m unittest discover -s tests -v` from `content/lab/` | The baseline suite has 23 tests. Run the current pin's own suite without patching it. Use `python3 -m experiments.cp006` and `python3 -m experiments.cp002` for native replay evidence. |

Every report identifies site and lab SHAs, input file/key/row, environment, expected result, actual result, tolerance and units where numerical. Keep report JSON, screenshots, traces, release headers and reviewer decisions on the PR or CI artifact store. Use small source fixtures for mutation tests, a scratch copy for whole-pin changes, deterministic initial state, frozen browser/fonts and repeatable viewports. Compare computational results against an independent expression, saved bytes or the native lab evaluator. Two renderings using the same erroneous chart transform are insufficient. An expected failure passes only when the relevant diagnostic names the intended source or figure. Never refresh a golden image or change a tolerance simply to make it pass.

## PIN

Test a fresh checkout, absent submodule, detached historical pin, changed site SHA with unchanged lab SHA, and an offline rebuild with dependencies already cached. Match the **full** object ID and commit date from the submodule to the footer, figure sources, manifest, source links and `/build.json`. Hash the source and served bytes for both EXP files, e.g. with `sha256sum`. Formatting, rounding or silent field removal changes the digest and fails. The sources for license expectations are the pinned LICENSE, file notices and THIRD_PARTY_NOTICES. Each page attributes the lab writing under CC BY 4.0, code under MIT and released data under CC0. Retain separate notices for third-party fonts and software. Never treat a linked third-party paper as a redistributable asset.

## SEM

Maintain positive and negative fixtures cut from the actual pin, with expected canonical ID, route/anchor, source span, classification, disposition, review and verifier status.

| Fixture | Required interpretation |
| --- | --- |
| Ledger R-001 with `Status: SOURCE + direct application`, CP-004's `DEF-007 · DEFINITION`, and R-024's leading DERIVED | Source, Definition, Derived respectively. Repeated references resolve to one definition. Preserve original wording, including qualifiers. |
| CP-006 R-030 and Q-018, Q-027/Q-031, FAIL-003 and historically settled Q-016 | A Derived partial answer links to the open question. Failure and open disposition can coexist. The current checkpoint/ledger supplies disposition. The Q prefix alone cannot mark every historical question open. |
| Nine lab classifications, including CONJECTURE, COUNTEREXAMPLE and SPECULATION | The badge words/glyphs and neutral ink follow Design §4. A conjecture is Open. EXPERIMENT maps to Measured. Show formal status separately. Use "none recorded" when the lab has no recorded successful toolchain and theorem. No added QED or collapsed proof on a reading page. |
| Unknown substantive classification, altered source fingerprint, dangling ID and duplicate canonical target | Each fails with path and source location. Quoted examples, ordinary bold headings and fenced code are not new claims. A reviewed legacy mapping must cite a source entry and expire on conflicting changes. |
| Site-authored title, caption, alternative text, popover or search summary containing `proved`, `proven`, `theorem`, `confirms` or `verified` | Case-insensitive, whole-word check over all site-written output. Approvals specify exact text, surface, reason, source and human sign-off. Original lab quotations attributed to their source remain verbatim. A changed approved sentence fails again. |

Split claim provenance from the figure's rendering evidence. The frame has one of Derived, Measured, Illustration or Schematic and can declare per-layer evidence. For example V6 credits the price law as **Source** and labels the draggable demonstration as an illustration. A slider evaluating a cited closed form may identify the formula as Derived. A browser integration or fresh prediction from data retains its illustrative label. Never promote review agreement or a successful numerical rerun to proof.

## MATH

Parse the real corpus and fixtures for dollar and backslash delimiters, single-line and multiline displays, escaped literal currency, code spans/fences, matrices, aligned rows, boxed terms and manual tags. Emit HTML plus MathML at build time and require `throwOnError: true` and `strict: "error"`. Test a bad control sequence and a doubled tag in one section. Both fail with source path. Check links against actual emitted IDs, alias redirects and GitHub-compatible duplicate slugs. Exercise two different sections each with (1), heading punctuation, a relative link with fragment and a source-only target. A bare numeric parenthesis links only if it refers to an equation. Include an explicitly resolved ambiguous prose reference in the fixtures.

With scripts blocked, read the proof, inspect MathML, visit a local anchor and navigate back. At 375 px, only the named, keyboard-focusable equation/table wrapper may overflow. With scripts available, Copy LaTeX and Copy code return the original source exactly. Preserve linked first-sentence previews, the 300 ms hover/focus delay, Esc dismissal, authored order of citations, same-tab external links, and footnote backlinks in both margin and end-of-section layouts.

## VIEW

Drive computed CSS, DOM geometry, screenshots and print with the design's actual tokens. Compare the reading page and full-screen explorer separately.

- At 1280 px the reader has a 56 px top bar, 220 px TOC, 64ch column and 280 px margin. At 1100–1279 the TOC is 200 px and notes move inline at section end. At 801–1099 use the TOC drawer. At 800 and below the document scrolls with the compact gutters. Below 800 the top bar does not stick. Verify both sides of each boundary.
- At default scale sample ten **full** visual lines in ordinary proof prose at 1280 px. Exclude headings, final lines, code and displays. Target a median of 66–75 characters with a 17/28 px body. Use the long-reading system face, display type only for short IDs, monospace for paths/commands, square structural corners and 11 px minimum controls. At 375 px all tested pages satisfy document scroll width ≤ viewport width + 1 CSS px at text scales 0.9, 1 and 1.12.
- Check every route and figure in dark/light, tinted/neutral. Per-figure screenshot matrix is 375 and 1280 px in each of those four appearances. Record layout-specific extra widths separately. Compare against approved screenshots. Give every unexplained visual difference a disposition. Changing the accent never changes data swatches. First visit follows OS preference, dark fallback. Settings survive blocked storage and can reset. No dot texture behind prose/plot, blur only over a stage.
- Use the exact design tables (§§2.3, 7.2–7.4, 9.1) as color fixtures and compute WCAG contrast on the actual adjacent surface. Body text ≥4.5:1, chart marks/focus ≥3:1 and reading links ≥5:1 in every preset. Check stated reference ratios to rounding. Dark plum/red can drop below 4.5 on surface-3. Use primary text wherever actual colored text falls short. Light direct labels use primary ink with a colored marker. Verify Indigo default and the listed cyan focus fallback.
- Five mode colors/markers remain blue circle, amber square, teal triangle-up, plum diamond, red triangle-down. Gray is labeled reference only. Compare full-severity Machado simulations in linear RGB and CIEDE2000 to the §7.2 tables (pair minima >15). Check grayscale by labels, shapes and line styles. Sequential lightness increases in either theme. Diverging colors center on a labeled numerical zero. Heatmaps have a labeled scale, accessible values and contours for important levels.

## ACCESS

Crawl every shipped page with axe on initial and changed interactive states. Require zero WCAG A/AA violations in scope, and manually adjudicate incomplete checks. Qualify WCAG 2.2 AA with real keyboard, touch, screen-reader and contrast checks in addition to automation. [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

- Tab into each chart, use arrow keys to visit distinct points, and announce series, value, unit and evidence. Match these to the same source rows in Show data table. Schematic diagrams supply relationships as an equivalent list. Targets are ≥24 by 24 CSS px. Test visible focus, table overflow, dismissible previews and usable keyboard alternatives for canvas and dragging.
- Observe two seconds after load and after Pause. No frame or phase advance. Play advances, Step advances exactly one declared increment, Reset returns to the recorded initial state. Leaving the viewport pauses without surprise restart. With reduced motion the figure is a still plus a scrubber, even after an attempted play. A magnified stage visibly identifies its factor and switches to True scale. Reports and tables retain physical values at both settings.
- With JS off, every figure has a meaningful static SVG, caption, sources and access to its text/table equivalent. Print from a dark screen and check for light tokens, SVG and caption together, equation tags, provenance, evidence badges and external URLs. A static interactive figure prints its live page address. Toolbars, TOC, popovers and copy controls disappear.
- In a preview, give a keyboard/screen-reader tester the task of finding Q-018's unresolved scope and downloading EXP-003. Ask a reader with color-vision deficiency to identify the five V3 modes and which marks are measured. On V5, locate the edge and kite, read their heights and identify the illustrative paths. Pass when the reader can complete the relevant tasks using labels, shapes or texture without hints. Record task outcomes and fixes without personally identifying the tester.

## DATA

For each figure manifest, validate required files, keys, data types, dimensions, units, paired samples, finite numbers, source labels and route placement before rendering. Save the manifest and named diagnostics when a fixture drops a field, introduces an unexpected category or changes a label. Verify source SHA matches displayed provenance and chart points, table rows, tooltips and downloaded file agree. Use a known fixture with deliberately shuffled object keys and row order to catch positional joins. Format exact values as fractions or closed forms before approximations, show supported precision, full numbers in readouts, log scales in words, and dimensionless model time wherever relevant.

Check evidence per layer. Derived is solid/hollow, Measured uses markers, Open dashed/hatched and Speculative dotted. Choose a secondary identifiable glyph or inset for coarse measurements and keep their measured status explicit. Any guide line through measurements must be labeled and subordinate. Label extrapolations, resolution differences and enclosures separately. The research-direction caption must match the README byte for byte. V9 at this pin gives a symbolic statement, source and visible open strip. A log plot with invented constants, an uncited numeric positive amplitude cutoff, an open coefficient drawn as zero or a numerical path classified as Derived fails. Distinguish all-amplitude polynomial, almost-everywhere finite-time and all-time equilateral claims using the current checkpoint.

## V3

Use the pinned `data/EXP-003.json`, CP-006-other-phases, CP-006-detuning and REV-005. Parse data independently of the figure code. Key rows by (amplitude, steps_per_quarter) and series by name. Compare internal chart values with the independent expression to 1e-12 absolute for algebraic transforms on these saved data. Test formatted display separately.

| Check | Expected at the baseline |
| --- | --- |
| Input grid | A in {0.08, 0.04, 0.02, 0.01}, 128/256 steps each. Five panels, eight measured values per panel. X is A². |
| Half-return predictions in the saved order | Shear 0.018333804942463686, breathing 0.08648752296770945, centroid 0.6303949280048272, parallel field -0.4284898596695109, perpendicular field -0.09804723560588825. The exact shear half prediction is 1555/84816. |
| Extrapolated half-return coefficients | For each mode, take the 256-step records at A=0.01 and 0.02. Compute (4 c(0.01) - c(0.02))/3. Every absolute discrepancy against its own prediction is below 5e-5 at this pin. Do not compare coefficient errors to a phase tolerance in turns. |
| Full-return shear cross-check | Full prediction 1555/42408, full extrapolation 0.03666769804210509. Maximum full shear phase difference between resolutions is about 3.2705e-11 **turns**, below 3.3e-11. These full-return numbers cannot be labels for half-return coefficients. |
| Shared half-phase limits | Draw 1/8 once, sqrt(2)/8 once with two names, and sqrt(7)/4 - 1/2 once with two names. All five series remain in the table. Log error uses magnitude and a defined zero treatment. |

Read actual rows on each new pin. A changed experiment triggers a source-diff review of any old literal benchmark, not an automatic golden refresh. [Native regression checks](../tests/test_cp006.py) · [Saved data](../data/EXP-003.json)

## V1

Use independent cases for the integrator and the drawing transform. For the oscillator y''=-y integrate one period with N=32, 64 and 128 uniform steps. Global errors at successive resolutions should fall by a factor between 12 and 20 before roundoff. For the M-003 comparison, start at the *saved shot radius* for each amplitude with f(0)=A and zero velocities. Integrate using the corresponding saved period and grid. Returning after one cycle should match the native normalized closure bound from the same record within numerical roundoff (accept ≤2e-10 in max normalized state for these sample grids). A sign error in field-to-radius coupling must fail. A=0 is tested without dividing by A.

Independently evaluate the R-024 overlay, including the stated O(A⁴) radius, O(A⁵) field and O(A⁴) relative frequency remainders. Test the displayed leading peak-to-peak swing (4/93)A² = 0.0002752688172043011 at A=0.08 to 1e-12 in model units. This is an asymptotic formula, so do not impose that tolerance on the integrated swing. At the saved shooting points measure two radial cycles per field cycle and half-cycle sign change. Test the asymptotic error decreases on halving small A. Sampled integrator settings, accuracy and theoretical scope are separate controls. Without a cited numerical cutoff, treat the whole positive slider as numerically explorable and explicitly unquantified, including the measured amplitudes. [Wave construction](../proofs/CP-005-standing.md)

## LAND

From the four actual coordinates calculate all six distances, D=sum of squared distances, hull half-perimeter W, and S=sum of distances. Evaluate the optimized rise 3/2 - 2[2(a-b)W+bS]²/D independently of the grid/color code, with a,b as defined in CP-004. Unit tests evaluate exact coordinates or the quoted rounded kite near the stationary point and allow absolute error 1e-9. Validate any interpolated pixel against its declared grid cell separately.

| Horizontal sites always (±1,0) | Two axial heights | Rise above minimum |
| --- | --- | ---: |
| Triangle plus center | sqrt(3), 1/sqrt(3) | 0 |
| Edge contact | 4/3, 0 | 0.0137095387122 |
| Convex kite | 1.23381804, -0.19727835 | 0.0177474839317 |
| Square | 1, -1 | 0 |

For the two stored path illustrations record initial perturbation, parameters, solver and half-step repeat. Starting exactly at the stationary kite is the zero-motion control. Use endpoints within 0.01 in normalized pair-distance coordinates of their stated shapes and the same destination after step halving as an illustrative acceptance tolerance. Compare energy monotonicity with a documented numerical tolerance and report maximum increase. The proof of the minimum barrier and the destinations remains in the lab. The chart cannot certify a minimax value by reading its brightest pixel. [Barrier coordinates](../proofs/CP-004.md) · [Physical branches](../proofs/CP-005-destinations.md)

## WIDTH

Translation, rotation, relabeling and adding a strictly interior point preserve the exact W. For a coincident point use 0, for the segment (0,0) to (3,0) use 3, and for a unit square use 2. The unit square at q=4 has price 4. Compare the exact planar hull result with a separately sampled directional-width mean multiplied by pi/2. A 4096-direction midpoint average over [0,pi) should agree within 1e-5 on these examples. Report q, W and the source-law hypothesis in every interaction. Allow 2–6 labels including repeated locations. The all-coincident case still produces zero.

For the weights panel, four equal positive weights have minimum Euclidean dimension 3. They cannot be embedded isometrically in the plane. The normalized four-site star with one zero and three positive equal weights fails the Euclidean test. Handle coincident zero labels using the pinned zero-weight rule before taking any reciprocal. The zero table is available only as a geometric degeneracy outside normalized probability weights. Compare PSD and rank outcomes to the lab cases. [R-018 and zero weights](../proofs/CP-005-realization.md) · [R-014 star](../proofs/CP-005-prices.md)

## REPLAY

Use a fresh browser profile. Load an experiment page, inspect the request log, click Run, observe progress while moving focus, then compare its json to the served, hash-verified dataset. Bundle or fetch only the exact pinned Python sources into an experiments package and execute the native module entry point. No arbitrary user program or package installation is part of the reader. The worker has its own enforced headers/policy, with only the pinned runtime assets needed during bootstrap. After initialization shut off the network and require the rerun to complete. Verify timeout/cancel terminates the worker, retry creates one fresh worker and the parent page still works. [Pyodide worker guidance](https://pyodide.org/en/stable/usage/webworker.html)

- Compare schema, keys, dimensions, sample counts, labels, parameters and deterministic inputs exactly. Show runtime `python` version truthfully alongside the recorded version. Use the original keys, even for metadata. Report changed metadata separately, never silently drop a differing numerical field.
- EXP-003 uses the native tests' absolute tolerances, e.g. period/radius 2e-12, matrix entries 2e-10, half-phase turns 3e-12 and half-detuning coefficients 3e-8. Apply the upstream closure, neutral-pair and defect checks. Assign explicit reviewed tolerances to remaining floating-point fields and test a value just inside and outside each. Nonfinite, missing or extra entries fail.
- EXP-002 follows the native point-distance bound of 1e-11, cubic-ratio 2e-6, and 2e-12 for the other sampled scalars. A lattice winner tied under symmetry is accepted only after independently verifying grid membership, inertia and optimized score as the native test does. Show such an equivalent witness separately from byte identity.
- Run a valid case, alter one matrix value past tolerance, remove a snapshot, change a discrete parameter and interrupt a CDN request. Only a valid scientific comparison may display a match, qualified by the stated tolerance/metadata. A mismatch prints its JSON path, old/new values, delta and allowed delta. A download error offers retry and the static recorded result. [EXP-002 native tests](../tests/test_cp002.py) · [EXP-003 native tests](../tests/test_cp006.py)

## STATIC

Run build-time inspection and a browser inspection of the site's own emitted assets and preview responses. Inspect their behavior using a fresh profile and a second independent tab. Capture redacted method, destination, response policy and initiating action without storing personal information.

| Probe | Pass condition |
| --- | --- |
| Add a conventional server route, Pages Functions directory, worker entry or unapproved storage binding to a disposable fixture | The static deployment check fails before publishing. Scan repository inputs and built dist. Inspect Pages bindings separately. Ordinary browser workers for local computation remain valid. |
| Inspect HTML, scripts, response headers and same-origin/third-party requests after browsing, searching, dragging, changing settings and replaying | Zero visitor writes to a service, accounts, uploads, telemetry, cookies or third-party embeds. Search runs locally. Interactions and URL parameters affect only this view. Only documented preferences (theme/text size) persist locally. Denied storage leaves a usable page. No mutable backend or database bindings. |
| Fetch the built proof, a font, hashed JS/CSS, raw data, /build.json and a redirect from a real preview | Enforced CSP denies forms and framing, scripts are external and approved. Source connections are restricted to self plus the pinned replay assets when needed. Inspect worker and page policies independently. Exercise strict CSP during hydration and WASM startup. Inline bootstrap or a broad fallback fails. Font and script cache headers are long-lived on hashed assets. HTML, stable data URLs and build.json revalidate so the displayed pin and download stay consistent. |
| Request a known renamed URL and its incoming anchor. Check the final destination | One canonical page, retained content/anchor where applicable, no redirect loop. Check direct links to source PDFs go to the original site, never a local mirror. |

On a cold proof page without an interactive figure, the network trace must show zero requests for KaTeX JavaScript, Plot runtime, simulation, Mermaid or Pyodide. Inspect one static chart before hydration to confirm the initial HTML includes its SVG. Record initial transferred bytes by asset, separately from an explicitly initiated replay. Review the deployed headers even when the same test passed locally. [Cloudflare static headers](https://developers.cloudflare.com/pages/configuration/headers/)

## SYNC

Run the first cases in a disposable test repository or mocked upstream with two known SHAs. Keep production credentials out of tests. Exercise the same-repo candidate/preview and enforced check end to end before accepting the sync ticket.

| Starting condition and event | Expected observable result |
| --- | --- |
| Pin A with canonical lab main A, then dispatch with arbitrary payload fields | Source is still the configured lab remote and main. Success/no change. Zero PRs or production deployments. |
| Pin A with lab main B, followed by simultaneous scheduled check and duplicate pings | One candidate branch/PR for B, a diff A→B, named checks on that candidate head and one current preview link. Production stays on A until mono merges. |
| Old job for B finishes after main moved to C | Old job cannot commit B over C, overwrite the newer PR or offer a stale merge as current. Re-fetch the target and site base before publishing. Visibly supersede stale proposals. |
| Ping absent or lab-side sender's credential expired | Daily check independently discovers B and opens/reuses the same proposal. Record observed trigger history accurately. Absence of a ping alone cannot diagnose why. Pin A remains live if the backup's checks fail. |
| New or renamed lab proof, unexpected Mermaid, missing figure JSON key or changed claim label | Report exact upstream file/old and new IDs or labels in the candidate summary. New known-format content is inventoried. Uncovered wrappers, undeclared diagrams and mismatched evidence block promotion. Failed build still produces a diagnostic report and leaves production untouched. |
| PR from approved same-repo branch, unrelated branch and external fork | Only the allowed site/* and sync/* branches get preview builds. Fork verification needs mono's approval and has no secrets or deployment rights. Confirm review/check linkage to the PR's exact head, no bot merge, no force-push/deletion of main. |

The lab-side sender is mono-owned, emits `lab-updated` and uses a fine-grained credential limited to Contents write on the intended site repo, kept out of builds and logs. Site-side write permission is confined to proposing the sync PR. As of this plan, GitHub documents that some pull-request events created using GITHUB_TOKEN can start **approval-required** runs. Do not count an unstarted or wrong-SHA run as a required check. Test the configured flow, including approving that run or using mono's scoped GitHub App if chosen. Pages documents that fork PRs currently receive no automatic preview. Also set the branch controls and verify actual behavior. [GitHub workflow triggers](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow) · [Pages known issues](https://developers.cloudflare.com/pages/platform/known-issues/) · [Pages branch controls](https://developers.cloudflare.com/pages/configuration/branch-build-controls/)

## RELEASE

| Gate | Pass evidence |
| --- | --- |
| Slice 1 preview | Three planned content routes, V1 and V3, strict math and provenance pass PIN/SEM/MATH/DATA/VIEW/ACCESS/STATIC plus V1/V3 oracles. Fallbacks resolve against the pinned lab. Record working same-repo preview URL, noindex header, screenshots and mono's preview disposition. |
| Slice 2 reader | All current wrappers and index destinations resolve. Search and filters work. V4 ties at the actual crossing. V7 has the original caption. V9 shows unknown constants. A sync dry run and real same-repo candidate demonstrate the guarded update path. |
| Slice 3 explorers | V2, V5, V6 and V10 pass their ticket oracles. Keyboard users can reproduce hover/drag readouts. Exact scale, mode labels and evidence remain visible. Store reader feedback on V5 with the earlier V3 feedback. |
| Slice 4 and full release | All 13 figures have a route, required fallback, applicable table/list, verified evidence mapping, reviewed visual snapshots, accessibility and print evidence. Both Pyodide cases pass on the enforced preview policy. All release checks refer to one head/pin pair. |

Verify Pages uses the intended Git integration, Node pin, populated public submodule, `pnpm build`, `dist/` and production branch main. Check fork approvals, preview branch filtering and privacy/noindex as configured. Capture the artifact file count and largest asset and compare to the hosting plan's current limits before deploying. After mono merges, fetch the production home, proof and experiment pages, their headers, the exact lab SHA/date in build.json, and both raw JSON hashes. Rehearse rollback with a previous known-good artifact and explicitly check its provenance, data and routes. A preview, an approved PR and a verified production release are separate recorded states. [Cloudflare Pages Git integration](https://developers.cloudflare.com/pages/configuration/git-integration/github-integration/) · [Preview deployments](https://developers.cloudflare.com/pages/configuration/preview-deployments/)
