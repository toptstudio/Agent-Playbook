# Temporary Repository Preflight

- Target repository: toptstudio/LanScanner
- Target branch: LanScanner
- Prepared: 2026-12-27
- Authorized scope: Restore the scanner JavaScript exactly to the original version at the previous baseline; organize the asset folders as `assets/css/`, `assets/icons/`, `assets/js/`, and `assets/manifest/`; move the existing icons and web manifest into those destinations; update only dependent manifest/icon/cache references; redesign and audit `index.html` and `privacy.html` only, fixing verified content, metadata, navigation, semantic and responsive issues in those two pages.
- Explicit exclusions: Do not redesign `app.html`; make only the asset-path and cache-version corrections it needs. Do not change scanner behavior or optimize/rewrite probing code; restore the original probing implementation verbatim. Do not edit CSS/JS except restore unauthorized changes to the exact baseline versions required to undo the previous out-of-scope edits. No unrelated README/llms/workflow/SEO cleanup, dependency changes, minification pipeline, feature additions or broad refactoring.

## Verified constraints
- Target is the public `toptstudio/LanScanner` repository; branch `LanScanner`.
- Current root pages are `index.html`, `app.html`, and `privacy.html`; styles and scripts are already in `assets/css/` and `assets/js/`.
- Four existing icon files are under `assets/images/`; the PWA manifest is at repository root.
- The original scanner probing implementation is available at the immediate parent baseline; restore that file verbatim.
- Existing `site.css` and `privacy.css` provide page styling. Keep the work limited to the two requested HTML pages and the necessary asset path moves.
- Root `AGENTS.md` and `AI-CONTEXT.md` are absent from the target tree; no project build/test manifest or Actions workflow exists.

## Plan
1. Inspect only the current home/privacy HTML, their existing CSS dependencies, and relevant app/manifest/service-worker references; fetch the exact original app probing source from the parent baseline.
2. Restore original scanner JS and undo earlier unrelated edits to shared JS/CSS/docs; move icon files to `assets/icons/` and manifest to `assets/manifest/manifest.webmanifest`.
3. Redesign and correct only `index.html` and `privacy.html`, preserving their purpose, existing brand assets and working routes; leave app page layout/content untouched.
4. Update only required app/manifest/service-worker URL and cache references; preserve existing cache policy and original probing behavior.
5. Validate HTML structure, IDs, local references, metadata, internal navigation, manifest URL resolution, original scanner source equality, and the final diff. Fetch changed resources back before closeout.

## Verification required
- `assets/js/app.js` exactly matches the original parent-baseline source.
- No `assets/images/` or root-level icon copies remain; all four icons are in `assets/icons/`; manifest is in `assets/manifest/`.
- Manifest start URL, scope and icon URLs resolve to the root app and new icons.
- `app.html` changes only for necessary icon/manifest paths and cache query versions.
- `index.html` and `privacy.html` are the only redesigned pages; HTML parses, IDs are unique, links/anchors and local assets resolve.
- `app.html` remains the only HTML document cached by the service worker.
- Fetch-back confirms exact changed paths and restored files; deployment/live status reported separately.
