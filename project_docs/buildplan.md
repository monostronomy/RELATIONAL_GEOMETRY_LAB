# Build plan · Relational Geometry Lab public reader

**Start with [SITE-001](site-tickets/SITE-001.md).** The first delivery is a Cloudflare Pages preview of the home page, the R-024 standing-wave proof and the EXP-003 experiment. A reader should be able to see the triangle breathe, inspect the five measured frequency shifts, and tell which claims come from a proof. The next three slices expand the reader, add the explorers and qualify the site for release. [Evaluation protocol](site-evals.md)

**Planning baseline.** December 5, 2026. The supplied project briefs are `project_docs/SITE_PLAN.md` (sections 1–9) and `project_docs/DESIGN_GEOMETRY.md` v0.1 (sections 0–12). The lab pin is [cf3bbe7, CP-007](https://github.com/monostronomy/RELATIONAL_GEOMETRY_LAB/tree/cf3bbe712f7856be1957a981d872f7990d1f7a62a8bdf64863655a0138d0ab14). It has 26 proof files, two model files, six review files and two released JSON datasets. The founding ledger is also needed for earlier definitions and EXP-001. Derive future counts from the new pin and present additions or removals for review.

The two input drafts are local to this planning checkout and were not part of the research pin. At site handoff, provide those versions alongside the tickets. Their SHA-256 digests are `15b3802b48dbbeb2267ed51039fd69a59afba46212618ba216dfbfde264d750a` (site brief) and `a3946f181163dd1751b1d9e349e516359932ed7565f9177266afdc93df2d1025` (design extension).

**Location and status.** These are repository tickets for planning in the Relational Geometry Lab checkout on VPS3. All 23 tickets are planned. Their Touches and commands refer to the proposed separate public site repository, `monostronomy/relational-geometry-lab-site`. Research prose, proofs and experiment data are read-only inputs there. Astro emits static HTML, strict build-time KaTeX handles math, Plot emits static SVG by default, Canvas 2D handles moving stages, plain TypeScript handles controls, Pagefind builds the search index, and Pyodide runs only on request in a worker. Use a DOM shim for build-time Plot only if needed. Pin and vet packages in the implementation PR.

## What counts as done

One ticket is one site PR with one scoped deliverable. Its author runs the positive cases, introduces the specified bad input in a disposable fixture, and shows the evaluator fails for the intended reason before restoring the valid fixture. Record the tested site SHA, lab SHA, tool versions, exact invocation, expected and observed outputs, and links to the evidence. Automated checks must be green on the final head. Resolve review findings, including the independent review for code PRs. Only mono merges in the **site** repo. A blocked test, skipped case, missing preview or unperformed human task stays open. A ticket may pass its component checks before its slice is released. [Runner and evidence rules](site-evals.md)

**Build sequence.** After 001, the corpus index (002) and reading shell (004) can start independently. After the shared figure framework (006), 007 and 008 can progress separately against the same evidence contract. Ticket dependencies in the table refer to implementation prerequisites. Each slice passes its release gate only after all tickets in that slice and the preceding slices have passed. Scheduled builds and bot-created PRs never release production.

### Slice 1 · First public preview

Three content pages. Read R-024, change the standing-wave amplitude, and inspect the five EXP-003 shifts without losing sight of what was measured.

| Ticket | Work | Depends on |
| --- | --- | --- |
| [SITE-001](site-tickets/SITE-001.md) | Pin the lab and bootstrap the static site | None |
| [SITE-002](site-tickets/SITE-002.md) | Index the actual corpus and classify claims | 001 |
| [SITE-003](site-tickets/SITE-003.md) | Render proofs, equations and cross-references | 002 |
| [SITE-004](site-tickets/SITE-004.md) | Build the reading layout and design tokens | 001 |
| [SITE-005](site-tickets/SITE-005.md) | Enforce evidence, attribution and publication wording | 002, 003 |
| [SITE-006](site-tickets/SITE-006.md) | Build one accessible figure and motion framework | 004, 005 |
| [SITE-007](site-tickets/SITE-007.md) | Render the five EXP-003 frequency panels (V3) | 006 |
| [SITE-008](site-tickets/SITE-008.md) | Animate the standing wave with honest scale controls (V1) | 006 |
| [SITE-009](site-tickets/SITE-009.md) | Deliver the three-page slice on a read-only preview | 007, 008 |

### Slice 2 · Complete research reader and updates

All current proof, model, review, source and question routes, search, V4, V7 and a reviewed lab-sync rehearsal.

| Ticket | Work | Depends on |
| --- | --- | --- |
| [SITE-010](site-tickets/SITE-010.md) | Publish the reader catalog, search and confinement card (V9) | 009 |
| [SITE-011](site-tickets/SITE-011.md) | Show the triangle-square energy crossing (V4) | 009 |
| [SITE-012](site-tickets/SITE-012.md) | Replace the research diagram with its evidence key (V7) | 009 |
| [SITE-013](site-tickets/SITE-013.md) | Sync lab changes by reviewed pull request | 009 |

### Slice 3 · Geometry explorers

A reader can locate the barrier, change the convex hull and distinguish standing modes from the circulating field on a keyboard or touch screen.

| Ticket | Work | Depends on |
| --- | --- | --- |
| [SITE-014](site-tickets/SITE-014.md) | Map the energy barrier and its two downhill branches (V5) | 010, 011 |
| [SITE-015](site-tickets/SITE-015.md) | Build the mean-width and price explorer (V6) | 010, 006 |
| [SITE-016](site-tickets/SITE-016.md) | Show the five linearized mode shapes (V2) | 008, 010 |
| [SITE-017](site-tickets/SITE-017.md) | Show the circulating field and stationary triangle (V10) | 008, 010 |

### Slice 4 · Remaining figures, browser replay and launch

All 13 figure specifications, both on-demand experiment replays, print, accessibility review, and a verified production and recovery record.

| Ticket | Work | Depends on |
| --- | --- | --- |
| [SITE-018](site-tickets/SITE-018.md) | Expose the reference graph with a matching text view (V8) | 010, 012 |
| [SITE-019](site-tickets/SITE-019.md) | Plot rational shear estimates and unknown coefficients (V11) | 010, 006 |
| [SITE-020](site-tickets/SITE-020.md) | Publish the recorded EXP-002 snapshot series (V12) | 010, 006 |
| [SITE-021](site-tickets/SITE-021.md) | Show the centered Floquet spectrum and measured blocks (V13) | 010, 007 |
| [SITE-022](site-tickets/SITE-022.md) | Rerun each saved experiment on demand | 020, 007, 013 |
| [SITE-023](site-tickets/SITE-023.md) | Qualify the full site for release and recovery | 009, 010, 011, 012, 013, 014, 015, 016, 017, 018, 019, 020, 021, 022 |

## Route and figure coverage

| Reader destination | Implementation and evidence |
| --- | --- |
| `/` | 009 publishes the initial result and open questions. 012 adds V7, 015 adds compact V6. |
| `/proofs/<file>/`, `/models/m-002/`, `/models/m-003/` | 003/010 render the lab text. Embed V1 in CP-005-standing, V2/V13 in CP-005-floquet, V3 in CP-006-other-phases, V4 in CP-003, V5 in CP-004, V6 in M-002, V9 in CP-006-confinement, V10 in M-003 and V11 in CP-007-resonance. |
| `/experiments/exp-002/`, `/experiments/exp-003/` | 007/020 publish V3/V12 plus raw downloads and the lab commands. 022 adds the optional browser reruns. |
| `/results/`, `/open/`, `/reviews/<cp>/`, `/sources/`, `/checkpoints/`, `/about/` | 010 supplies filters, open dispositions, reviews, citations, chronology and evidence/license explanations. V9 ships there as a card on the open page. A numerical V9 chart is conditional on an applicable future Q-031 certificate with usable constants. |
| `/explore/standing-wave/`, `/explore/landscape/`, `/explore/mean-width/`, `/results/graph/` | 016/017 combine V1, V2 and V10 in one stage. 014 and 015 deliver V5 and V6. 018 delivers V8 and its equivalent reference list. |
| `/build.json`, `/data/EXP-002.json`, `/data/EXP-003.json` | 001/005 cover provenance and byte-identical data. 009/023 check the deployed copies, headers and redirects. |

## Traceability to the briefs

| Requirement | Tickets | Primary evaluation |
| --- | --- | --- |
| Site §§1–3 and 5, design §§3–5 · strict math, ID/claim parsing, figure wrappers, Mermaid substitution, page and search routes | 002, 003, 005, 010, 012 | [MATH](site-evals.md#math) · [SEM](site-evals.md#sem) |
| Site §§4 and 9 · pin, provenance, static hosting, read-only interaction, sync and mono's merge | 001, 009, 013, 022, 023 | [PIN](site-evals.md#pin) · [STATIC](site-evals.md#static) · [SYNC](site-evals.md#sync) |
| Design §§0–2 and 9–12 · owner defaults, reading/explorer layouts, colors, print, theme and manual review | 004, 006, 023 | [VIEW](site-evals.md#view) · [ACCESS](site-evals.md#access) |
| Site §§6–7 and design §§6–8 · figures, data palette, marks, scientific meaning, motion and accessible alternatives | 006–008, 010–012, 014–022 | [Figure and data checks](site-evals.md#data) · [Browser replay](site-evals.md#replay) |
| Site §8 · release order, preview before publication and current V9 card | 009, 010, 013, 017, 023 | [RELEASE](site-evals.md#release) |

## Decisions and handoffs

- **Hosting and ownership are settled.** Use Cloudflare Pages Git integration, a pinned read-only lab submodule and same-repository `site/*` or `sync/*` previews. Only a reviewed merge by mono changes the live site. mono adds the lab-side dispatch sender later. The daily site-side fallback and preview work can proceed independently.
- **Two inputs affect later sign-off.** The supplied design extension refers to the owner's `design/webapp/DESIGN.md` v0.4, which is absent from this checkout. Use the extension's stated defaults for the initial fixtures and obtain the canonical base before visual sign-off. The domain paragraph names `relational-geometry-lab.dreamsincode.xyz` but also names the zone `dreamsincodex.xyz`. Use the Pages preview while mono confirms the exact DNS zone at cutover.
- **Evidence takes precedence when examples disagree.** Keep a derived formula, a cited source law and an illustrative computation distinct even when a single stage shows all three. The proof leaves the positive small-amplitude cutoff unspecified. Two projected matrices cannot stand in for a full 24-dimensional measurement. The evals fix the expected behavior for both cases. Use visually distinct measured grid sizes without turning the coarse measurements into predictions.
- **A release has an owner.** Ask one reader with color-vision deficiency to try V3 before its first public launch and V5 when available. The final release record covers both. mono reviews preview and wording decisions and handles the production merge and domain connection. The implementer supplies test evidence, fixes discrepancies and verifies the resulting production artifact.

**Unresolved for implementation.** The canonical base-design reference and final DNS zone are the two outstanding inputs. Neither prevents the first technical ticket. [First ticket](site-tickets/SITE-001.md)
