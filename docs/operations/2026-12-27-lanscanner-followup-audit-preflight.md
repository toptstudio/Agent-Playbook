# Temporary Repository Preflight

- Target repository: toptstudio/LanScanner
- Target branch: LanScanner
- Prepared: 2026-12-27
- Authorized scope: Move all root-level image/icon assets into the appropriate `assets/images/` folder; update only the HTML, manifest, stylesheet, JavaScript, README and service-worker references required by that relocation; audit and repair confirmed related defects in scanner JavaScript, CSS, cache policy and inaccurate README feature claims; improve directly affected accessibility/responsive behavior.
- Explicit exclusions: Do not rewrite page content or redesign unrelated sections. HTML changes are limited to asset-reference corrections needed for the image move and any other directly proven broken asset references. Keep `index.html`, `app.html` and `privacy.html` at the root. Keep the homepage and privacy HTML network-only; `app.html` must remain the sole cached HTML document. Do not change hosting/DNS or add an unrelated build/deployment system.

## Verified constraints
- Target repository identity, default branch `LanScanner`, branch HEAD and complete recursive tree were fetched.
- Root images currently present: `icon-192.png`, `icon-512.png`, `icon-maskable-512.png`, and `icon.svg`.
- Existing HTML, manifest and service-worker references must be inspected and synchronized when the files move.
- Existing page CSS and JavaScript are already split under `assets/css/` and `assets/js/`.
- No project `AGENTS.md` or `AI-CONTEXT.md`, package/build/test manifest, or GitHub Actions workflow is present in the fetched target tree.
- Previous asset-split commit is the verified baseline; preserve its route and cache behavior except as required to fix confirmed defects.

## Plan
1. Read the target HTML, manifest, service worker, README, all CSS/JS assets and icon files; inventory every direct and indirect image reference.
2. Move image/icon binaries into `assets/images/` with their bytes and names preserved; update only the required references in HTML, manifest, scripts, docs and precache logic.
3. Audit related JavaScript, CSS, service-worker/cache and SEO/documentation issues; repair only confirmed, scoped defects while preserving scanner behavior.
4. Check all asset URLs, MIME/manifest references, accessibility, responsive UI, JS/CSS syntax and app-only HTML caching.
5. Fetch changed source and moved binary blobs back, compare image hashes, inspect the final diff, and report deployment/live verification separately.

## Verification required
- All four image files exist only under `assets/images/` and their blob bytes match the original files.
- No stale root image references remain; HTML/manifest/service-worker references resolve to the new destination.
- `app.html` is the only cached HTML document; homepage and privacy routes remain network-only.
- JavaScript syntax and targeted scanner behavior checks; CSS structure, focus and reduced-motion checks.
- Root HTML changed only where required for the asset path migration; page content/layout otherwise remains unchanged.
- Commit fetch-back and public deployment/live checks reported separately.
