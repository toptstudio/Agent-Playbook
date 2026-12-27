# Temporary Repository Preflight

- Target repository: toptstudio/LanScanner
- Target branch: LanScanner
- Prepared: 2026-12-27
- Authorized scope: Move page CSS and executable JavaScript from the root HTML documents into assets/css/ and assets/js/; preserve the root routes index.html, privacy.html and app.html; update references and the service worker so app.html is the only cached HTML document while the scanner's required local assets remain available offline.
- Explicit exclusions: Do not rewrite general page copy, canonical URLs, SEO metadata, sitemap/robots policy, AdSense behavior, unrelated privacy disclosures, PWA identity or icon artwork. Permit only the service-worker caching paragraph in privacy.html to be corrected so it accurately describes the new app-only HTML cache. Do not change GitHub Pages hosting configuration or add a new build/deployment workflow.

## Verified constraints
- Target repository is toptstudio/LanScanner; default/working branch is LanScanner and push permission is available.
- Target branch and recursive tree were fetched. Current HEAD and source files were inspected.
- The root contains index.html, app.html, privacy.html and sw.js; the three HTML pages contain inline styles/scripts.
- The current service worker caches the root and index.html during install and can cache other same-origin navigations, including privacy.html.
- The manifest start_url points to ./app.html and its scope is ./.
- No target AGENTS.md or AI-CONTEXT.md exists. No existing .github workflow or package/build configuration is present.
- Preserve root route names, page-specific behavior, metadata/structured data, external-link confirmation, app scanner logic, service-worker scope and the PWA manifest contract.

## Plan
1. Extract page styles and executable scripts into dedicated, versioned assets while preserving their order and execution timing; retain structured-data scripts inline.
2. Update the three HTML pages to reference the new assets and keep app-only service-worker registration.
3. Rewrite the service worker to precache app.html plus required app CSS/JS, manifest and icons; bypass caching for /, index.html and privacy.html and do not runtime-cache other HTML.
4. Re-fetch all changed files, validate HTML/JSON/JS/CSS and references, and simulate service-worker cache/install/navigation behavior.

## Verification required
- Source-preservation checks for page titles, canonical URLs, structured data, visible content and scanner behavior.
- Syntax and format checks for extracted CSS/JS, valid HTML asset references and manifest validation.
- Deterministic service-worker test: only app.html appears in the cached HTML set; homepage and privacy navigations remain network-only; app.html and its required local assets work offline.
- Check branch commit/workflow state; verify public live routes and deployed assets only where the hosting environment exposes current evidence.
