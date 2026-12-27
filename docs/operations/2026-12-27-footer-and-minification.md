# Temporary Repository Preflight

- Target repositories: toptstudio/Video-Frame-Extractor (vf) and toptstudio/Agent-Playbook (AI)
- Prepared: 2026-12-27
- Authorized scope: Correct the custom footer arrangement on the Video Frame Extractor public pages so the product title/tagline stay left, copyright stays on the same top row at the far right at desktop and mobile widths, and footer links read Home, Open tool, Contact. Add a reusable mandatory automatic production HTML/CSS/JavaScript minification rule to Agent Playbook with regression validation.
- Explicit exclusions: Do not adopt another website's footer design; do not alter unrelated branding, application functionality, media handling, SEO metadata, privacy disclosures, translations, service-worker behavior, other repositories or external services.

## Verified constraints
- User explicitly authorized changes to the separate Video Frame Extractor repository and requests the shared Agent Playbook minification rule.
- Agent Playbook default branch is AI; target product default branch is vf.
- Target is a static HTML/CSS/JavaScript GitHub Pages site with no root package/build manifest or workflow under .github/workflows.
- Public footer appears in index.html and privacy.html and uses assets/css/site.css.
- Existing mobile media rule changed the footer to one column and left-aligned copyright; this contradicted the user's explicit same-row right-side requirement.
- Archived project constraints require browser-local video handling, unchanged locale/theme/navigation and asset/service-worker contracts. Do not change those areas.
- Central canonical UI policy is docs/ui-and-code-standards.md. Agent Playbook validation is implemented in scripts/validate_playbook.py and scripts/test_validate_playbook.py.
- Use minifier-specific tools for production outputs: Terser for JavaScript, cssnano/PostCSS for CSS and html-minifier-terser for HTML. Keep maintained source readable and preserve legally/operationally significant comments and source maps.
- Do not create or activate a new build/deployment pipeline in the target repository as part of this narrowly scoped UI correction.

## Plan
1. Fetch back this preflight record from the central AI branch before target writes.
2. Recheck target HEAD and current file SHAs; use a two-column desktop footer layout and retain a two-column title/copyright top row at mobile widths, with navigation beneath. Use the exact requested Home, Open tool, Contact links on both public pages.
3. Create a local isolated footer fixture from the exact committed markup/style rules and run Chromium layout assertions at 320, 360, 390, 700, 768, 1024 and 1440 CSS px. Fetch target files back and verify source-level contracts.
4. Add the canonical production minification rule and validator regression test to Agent Playbook; run validator, compilation and unit suites.
5. Remove this temporary preflight record and fetch back its deletion.

## Verification required
- Product title remains left; copyright right-aligns on the same first line even at narrow mobile widths.
- Tagline appears below the title; Home, Open tool and Contact remain visible and usable beneath the top row without overlap or horizontal overflow.
- The brand's existing icon and all unrelated page behavior remain unchanged.
- Production HTML, CSS and JavaScript outputs are automatically minified by the target repository's build/release path; readable sources remain authoritative.
- Tests, browser fixture results, target fetch-back, central validation and CI/deployment/live state are separately identified.
