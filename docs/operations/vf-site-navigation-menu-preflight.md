# Temporary Repository Preflight

- Target repository: toptstudio/Video-Frame-Extractor
- Target branch: vf
- Prepared: 2026-12-27
- Authorized scope: Replace the homepage and privacy-page “On this page” section index with distinct page-local three-dot menus; fix the homepage hero preview light-theme palette and layout/spacing.
- Explicit exclusions: app.html (do not inspect for edits, modify, or browser audit); no base64 payloads, binary assets, new dependencies, unrelated page redesign, locale changes, or permanent audit/agent/report files.

## Verified constraints
- Target branch vf is at the freshly fetched head and the connected account has push permission.
- The public guide and privacy pages share assets/css/site.css and assets/js/site.js. Each has its own page-specific TOC links and section IDs.
- The existing TOC is a semantic link list rendered as a visible block above the page text on mobile and sticky rail on desktop; it is not currently controlled by a three-dot menu.
- The hero preview is a static illustration in index.html, styled by shared CSS and has visible labels for the workspace and sample frames. Its light-theme component colors and spacing need a focused visual review.
- Preserve canonical metadata, routes, theme preference, brand artwork, local processing behavior, privacy disclosures and app navigation. Keep the privacy-page menu distinct and never show homepage section links there.
- app.html blob SHA is recorded from the current tree and must remain unchanged.

## Plan
1. Inspect exact hero markup/tokens and shared page script; establish menu semantics, focus/outside-click/Escape behavior, and breakpoint rules.
2. Build a reusable three-dot dropdown component with a unique page-local link set on each page, ensuring the privacy page only lists privacy sections. Repair hero preview layout and light palette using scoped tokens and responsive grid/flex alignment.
3. Validate browser interactions and both pages across mobile/tablet/desktop in light/dark. Remove temporary audit tooling and this note after tests pass.

## Verification required
- Check unique IDs, local section targets and correct page-only menu labels on both pages.
- Test menu open/close by pointer and keyboard, Escape, outside click, link activation, aria-expanded, accessible name, focus and no cross-page links.
- Inspect hero preview alignment and colors at 320, 390, 768 and 1440 CSS px in both themes; check overflow and browser errors.
- Run static syntax and responsive browser checks; fetch committed paths back and verify app.html blob SHA is unchanged.
