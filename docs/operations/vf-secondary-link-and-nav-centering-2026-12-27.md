# VF secondary link and menu alignment preflight

- Date: 2026-12-27
- Target: `toptstudio/Video-Frame-Extractor`, branch `vf`
- Verified base: `bed6d3942ba9309d6de8848fc4247cc9d62d6c4b`
- Scope: give the homepage `See how it works` link the same existing accent-button treatment as `View source code`; center the shared navigation dropdown horizontally so its left and right viewport spacing is balanced.
- Public guide parity: inspect both `index.html` and `privacy.html`; apply the shared navigation CSS to both pages through their shared stylesheet. Do not insert a `See how it works` control into the privacy page because that page does not contain this homepage-specific CTA. Do not edit `privacy.html` if the shared CSS fully covers the matching menu there.
- Required target files, only if needed: `index.html`, `assets/css/site.css`. Preserve all existing arrow SVG work and prior edits.
- Constraints: skip requested work already implemented or unnecessary; do not repeat completed changes. Avoid unrelated content or design modifications. One file at a time, fetch each changed blob back, verify the final commit and compare.
- Validation: verify the CTA class and shared nav CSS, test computed menu bounding-box centering at 390px and 1440px when browser access permits, inspect both pages' shared header markup, retain existing robots/canonical/sitemap state, and report any unavailable live browser check honestly.
