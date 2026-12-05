# SITE-004 · Build the reading layout and design tokens

**Status** Planned. **Slice** 1. **Depends on** [SITE-001](SITE-001.md).

**Deliverable.** Implement the two page layouts and the design extension using the referenced owner base. Record where the canonical v0.4 tokens and authorized font assets came from. Work on fixtures and semantic CSS can start with the supplied extension. Resolve missing base values before claiming owner-design parity. Provide themes, font settings, drawer, sidenotes, ID previews, code-copy and print foundation.

**Touches in the site repository.** `src/styles/{tokens,reading,print}.css`, `src/layouts/`, `src/components/{Toc,Settings,Notes}*`, `tests/browser/reader*`. These are proposed implementation boundaries.

## Acceptance

1. At the breakpoint pairs 800/801, 1099/1100 and 1279/1280 px, verify the layout transitions in the eval protocol. At 1280 px the full-line body measure falls in the target band. At 375 px and enlarged text only wide tables/equations scroll horizontally. Explorer rails remain reachable by keyboard.
2. Hover and keyboard focus open the same ID preview after 300 ms. Esc dismisses it and preserves focus. Expand the mobile TOC, follow a heading and return. Test system light/dark, tinted/neutral, three text scales and blocked storage. The same reading task must work in all cases.
3. Check UI/reading font ownership, 11 px floor, ID/title typography, no texture under prose, controls with visible focus and local font URLs. Save screenshots, measured contrast and keyboard results. Record any approved change to an added token.

**Evaluation.** From the site repository run `node scripts/evaluate.mjs SITE-004`. Apply [VIEW](../site-evals.md#view), [ACCESS](../site-evals.md#access). Attach the named evidence to the ticket PR at the tested site and lab SHAs. [Delivery plan](../buildplan.md)
