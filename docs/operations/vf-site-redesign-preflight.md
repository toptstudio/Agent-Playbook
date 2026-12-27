# Temporary Repository Preflight

- Target repository: toptstudio/Video-Frame-Extractor
- Target branch: vf
- Prepared: 2026-12-27
- Authorized scope: Find and repair issues in the homepage/privacy “On this page” section navigation, its shared CSS/JavaScript, and any directly related temporary audit tooling/Markdown disclosures.
- Explicit exclusions: app.html (do not edit or include in browser audit); no media uploads, no base64 payloads, no permanent audit workflow/report or unnecessary repository documentation; preserve translations, app behavior, routes and service-worker constraints.

## Verified constraints
- Target branch vf is currently at the fetched head; connected account has push permission.
- Both index.html and privacy.html use a shared navigation with horizontal overflow at mobile breakpoints and a shared script to track the active section, update history, scroll to headings and move keyboard focus.
- Existing mobile TOC links are small; the active item is horizontally auto-scrolled, but there is no clear cue that the strip can be swiped. Current section detection initially marks the first section active even before it reaches the reading position.
- The current temporary audit workflow is diagnostic-only and must be removed when verified. The prior audit showed browser page snapshots without errors on the tested route/theme/viewport matrix, but did not exercise TOC overflow, anchor navigation/back-forward behavior or menu pointer-event propagation.
- Keep theme persistence (vtf-theme), normal anchor URLs, sticky header offsets, reduced-motion preferences, page-specific TOC labels and privacy copy unchanged unless a tested correction requires otherwise.

## Plan
1. Inspect latest markup, computed style and script behavior on both pages; verify 320–1440 px and keyboard/touch interactions against WCAG/WAI/MDN guidance.
2. Improve the entire TOC component: semantic section-link list, responsive discoverability, readable sizing, sticky/focus offsets, and reliable active-section/history/focus behavior. Correct any proven shared mobile-nav event defect if needed for the TOC to be reachable.
3. Run targeted real-browser interaction tests and the full public-pages dual-theme responsive audit, then remove the temporary workflow and fetch all final files back.

## Verification required
- Validate IDs/anchors, duplicate IDs, local assets, site.js and sw.js syntax, all 57 locale scripts, manifest JSON, sitemap XML/SVG and README links.
- Test both public pages at 320, 360, 390, 768, 1024 and 1440 px in light and dark themes; inspect screenshots and errors.
- Explicitly test TOC touch/rail overflow, keyboard access, focus visibility under sticky header/TOC, section active state, direct hashes, browser back/forward, and mobile primary-menu clicks.
- Confirm final branch head, intended paths, removal of temporary workflow and unchanged app.html blob SHA.
