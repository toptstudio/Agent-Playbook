# Video Frame Extractor — asset architecture and optimization

- **Status:** PREFLIGHT-SAVED
- **Prepared:** 2026-12-27 (Asia/Dhaka)
- **Target repository:** toptstudio/Video-Frame-Extractor
- **Target branch:** vf
- **Starting HEAD SHA:** 4da97bf488cbca1f510d5d08553570af7e044ea2
- **Target site/release:** https://vf.toptstudio.xyz/
- **User-requested scope:** Organize frontend CSS, JavaScript, translation scripts and icon assets under dedicated asset directories; make the homepage, privacy page and extractor app load those assets; export raster favicon/PWA sizes only from the existing SVG logo; improve the product UI by removing redundant/nonessential interface elements and making network, offline, loading and failure states understandable; add reusable asset verification/optimization, evidence-based UI minimization and date-rollover guidance to the central playbook.
- **Explicit exclusions:** No new logo artwork when an existing vector logo is available; no audit ZIP delivery; no changes to extraction algorithms, page copy, language content, privacy behavior, third-party services, or unrelated workflows; no blind in-place minification or unnecessary dependencies.

## Research and audit

- Sources reviewed: central AGENTS.md, AI-CONTEXT.md, docs/mandatory-repository-change-gate.md, docs/agent-context-and-learning.md, docs/github-command-patterns.md, docs/ui-and-code-standards.md, docs/automated-ui-audit-and-repair.md, docs/deployment-and-live-verification.md, docs/other-repository-editing.md, and the operation-record template.
- Verified current state at target HEAD: the guide/privacy pages use root-level site.css and site.js; app.html contains approximately 18.4 KB of inline CSS and 32.7 KB of inline application JavaScript; 57 language scripts live under root lang/; icon.svg is the existing VF brand source; manifest.json currently references only the SVG; sw.js is registered from the site root and owns the root-scope offline shell.
- Important preservation constraint: keep a root service-worker entry file so the registered worker retains site-wide scope on static Pages hosting; move its implementation into the dedicated JS folder and keep the root file as a minimal loader.
- Risks/assumptions to verify: all language requests and cached language paths must move together; app theme initialization order must not cause a flash or change saved preference; all three HTML pages must resolve the icon family and CSS/JS references; generated raster icons must visually reuse the exact existing SVG artwork.

## Ordered execution plan

1. Recheck the latest vf branch and file/tree SHAs before target writes.
2. Create assets/css/, assets/js/, assets/js/lang/ and assets/icons/; move shared CSS/JS, app inline CSS/JS, the small synchronous theme initializer, language resources and the existing SVG without changing language contents.
3. Update all three HTML entry pages, app language lookup, manifest paths and service-worker shell/cache references; keep only the root service-worker scope loader at sw.js.
4. Export favicon/Apple/PWA PNG sizes and an ICO from icon.svg only; do not draw a replacement logo.
5. Add a dependency-free asset-structure verifier and run it in the existing responsive UI workflow. Preserve readable source and avoid adding a production minification toolchain that the project does not currently have.
6. Review UI at the actual three routes, remove redundant decorative or duplicate interface elements only where they obstruct the primary extraction workflow, improve empty/loading/offline/network-error/retry messages and avoid claiming successful local processing until it is complete; preserve existing controls, output and accessibility. Update local README, AI context and agent instructions; update central guidance with reusable asset-layout, icon-conversion, validation/optimization, professional-minimal UI, network-resilience and daily filename rollover rules.
7. Run asset verification, existing Python tests, JS syntax checks where available, the dual-theme 36-case Playwright audit plus deterministic offline/network-failure UI checks and Pages deployment; fetch committed source and assets back. Report deployment and live-domain checks separately.

## Behavior to preserve

- Browser-local video processing and all extraction/download behavior; no unnecessary product interface or added network dependency.
- All 57 translation payloads, dynamic language loading, RTL behavior and the vtf-locale preference.
- vtf-theme persistence, light/dark state, page copy, navigation, metadata, canonical URLs and accessibility semantics.
- Offline service-worker scope and cache behavior, with a version bump and updated asset shell.
- Existing SVG brand identity; raster files are derived formats of that exact artwork.

## Verification plan

- Source checks: no stale root-level CSS/JS/language/icon references; all local asset references resolve; network errors are handled visibly without adding an upload service or telemetry; no app CSS or executable application JS remains inline; manifest icon sizes/signatures are valid; root service-worker loader resolves; cached shell covers required local assets.
- Tests/build: asset verifier; scripts/test_ui_audit.py; scripts/test_workflow_monitor.py; Python compile checks; JavaScript syntax checks with Node if available; Playwright over /, /privacy.html and /app.html at 320, 360, 390, 768, 1024 and 1440 px in light and dark themes.
- Fetch-back: verify target branch HEAD, tree paths, all new/updated files and raster file signatures.
- Deployment: wait for a successful Pages deployment associated with the exact target commit; do not infer live status from a source push.
- Live verification: try the homepage, privacy/app routes and all new referenced static assets with cache-busting; record DNS/host failures honestly and do not treat them as deployment failures unless the deployment itself fails.

## Execution result

- Target commit:
- Changed paths:
- Checks actually run:
- Fetch-back result:
- Deployment status/run:
- Live verification attempts:
- Remaining/unverified issues:

## Central record commits

- Preflight commit:
- Completion update commit:
