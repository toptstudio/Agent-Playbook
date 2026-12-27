# Temporary Repository Preflight

- Target repository: toptstudio/Video-Frame-Extractor
- Target branch: vf
- Prepared: 2026-12-27
- Authorized scope: Reuse the existing header navigation toggle on index.html and privacy.html for all page-section links; replace the four old header links with page-specific section links, retain the existing "Open the extractor ↗" CTA, remove the recently added in-article section-menu controls, and adjust shared header navigation styling/logic.
- Explicit exclusions: app.html (must remain unchanged and excluded from browser audit); no new menu button, base64 payloads, binary assets, dependencies, unrelated content redesign, locale changes, or permanent audit files.

## Verified constraints
- Current target branch vf and shared CSS/JS were freshly fetched. The existing header menu button is data-nav-toggle controlling #site-navigation; it currently appears at narrow viewports and the existing nav contains four text links plus the "Open the extractor ↗" CTA.
- A separate section-menu control was added inside each article in the prior task. The latest instruction clarifies that this is not desired: remove it and put the page section links into the existing header nav controlled by data-nav-toggle.
- Homepage sections: what-it-does, how-to, formats, troubleshooting, privacy, faq, about.
- Privacy sections: information, advertising, storage, contact-data, external-sites, children, changes, contact.
- Keep the existing mobile menu click/outside-click/Escape/focus behavior, active-section tracking, anchor/history behavior, theme toggle, and "Open the extractor ↗" link intact.
- The prior hero preview light/dark styling is part of the current source and was browser-checked; avoid changing it in this task.
- app.html is excluded and its current blob must remain unchanged.

## Plan
1. Replace the four current nav links independently on each page with the correct local section links; keep the CTA exactly once at the end.
2. Remove the additional in-article menu markup, its CSS, and its JS. Use the existing header navigation toggle at all screen widths with an anchored dropdown panel that accommodates the longer page-specific lists.
3. Run targeted browser checks for both pages, nav open/close, focus, page-only anchors, CTA retention and viewport overflow; run the responsive light/dark audit. Remove temporary audit workflow and this preflight once verified.

## Verification required
- Ensure index nav has seven homepage anchors and no policy-section anchors; privacy nav has eight policy anchors and no homepage anchors.
- Ensure both navs retain one CTA linking to app.html with exact text "Open the extractor ↗".
- Confirm only one nav button exists per page, and no extra section-menu button or panel remains.
- Test 320, 360, 390, 768, 1024, 1440px light/dark; test menu pointer, Enter/Space, Escape, outside click, section navigation, back/forward, active state and CTA href.
- Check page overflow, JavaScript errors, HTML fragments, shared JS syntax, app.html unchanged and final temporary-file cleanup.
