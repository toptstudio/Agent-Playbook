# Temporary Repository Preflight

- Target repository: toptstudio/Video-Frame-Extractor
- Target branch: vf
- Prepared: 2026-12-27
- Authorized scope: Repair and redesign the homepage and privacy page; inspect and fix related shared site CSS/JS, service-worker/privacy disclosures, and existing code/Markdown only where a concrete defect is verified.
- Explicit exclusions: app.html (do not read for editing, modify, or include in browser audit); no new permanent agent/playbook/report files, no unrelated product logic or translation rewrites.

## Verified constraints
- The current target branch is vf at the fetched HEAD; the connected GitHub account has push permission.
- Static site architecture: HTML, shared assets/css/site.css and assets/js/site.js; no project build manifest was present in the recursive tree.
- Keep the existing Video Frame Extractor purpose, Topt Studio brand mark, app.html route, canonical URLs, sitemap order, theme preference, local processing claims and app-only service-worker registration/cache boundary.
- Existing CSS uses light/dark custom properties. Current source has a mobile header rule that hides all primary nav links and light-theme accent/focus colors with measured contrast below WCAG AA expectations.
- The privacy page describes a wider offline cache than the current app-only worker actually preloads.

## Plan
1. Finish source, asset-reference, Markdown and JavaScript syntax inspection; use current design/accessibility guidance as evidence.
2. Redesign index.html and privacy.html together with shared CSS/JS, restore accessible mobile navigation, correct contrast and privacy/cache disclosures, and make only narrowly justified supporting-file repairs.
3. Validate paths, anchors, syntax, color ratios, locale scripts, and responsive UI in the central browser audit where the runner can be invoked; fetch all committed files back and verify app.html is unchanged.

## Verification required
- Confirm all links, local asset paths, heading/landmark structure and fragment IDs.
- Run JavaScript syntax checks for site/service-worker and all locale files; validate JSON/XML and Markdown links where feasible.
- Test light/dark pages at 320, 360, 390, 768, 1024 and 1440 CSS px, inspect browser errors and screenshots if the central runner can be invoked.
- Verify the final branch head and file hashes; compare app.html to the preflight blob SHA.
