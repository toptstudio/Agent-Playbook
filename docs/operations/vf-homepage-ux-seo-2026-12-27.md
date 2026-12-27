# VF homepage UX and indexability preflight

- Date: 2026-12-27
- Target: `toptstudio/Video-Frame-Extractor`, branch `vf`
- Verified target base: `d07d32285f71dc78dd9d1367cf8fb04f8b2f5f85`
- Scope: replace text glyph arrows across the public guide pages with inline decorative SVG icons; align the three workflow step numbers and headings; replace typographic dot separators in format labels with words; improve the source-code link styling; verify and preserve indexability of `/` and `/privacy.html` while keeping `/app.html` excluded from indexing and the sitemap.
- Expected target files: `index.html`, `privacy.html`, and `assets/css/site.css` only unless crawl evidence proves a required robots/sitemap correction.
- Constraints: preserve existing content, product behavior, AdSense and privacy behavior; no unrelated refactors; one target file at a time; fetch each changed file back and validate; run a post-change SEO/Lighthouse audit if available; remove this temporary preflight record after target verification.
- Validation: check all intended arrow glyphs are gone from homepage links, SVGs are decorative and scalable, no dot separators remain in the format labels, workflow numbers visually align with headings in CSS, HTML and CSS syntax checks pass, and Google indexing directives/canonicals/sitemap remain correct.
