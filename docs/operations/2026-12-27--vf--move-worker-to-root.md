# Temporary Repository Preflight

- Target repository: toptstudio/Video-Frame-Extractor
- Target branch: vf
- Prepared: 2026-12-27
- Authorized scope: Move the complete app-only service-worker implementation from assets/js/sw.js back into the root sw.js and delete assets/js/sw.js.
- Explicit exclusions: Do not redesign pages, change extractor processing, modify translations, alter manifests/icons, or expand caching to homepage/privacy routes.

## Verified constraints
- app.html alone registers ./sw.js with scope ./app.html.
- The root worker URL is required for app.html scope under static hosting.
- The full implementation currently resides in assets/js/sw.js; root sw.js is only a loader importing it.
- The worker uses the vtf-v5 cache and an app-only shell; retain this behavior and the exact app-only scope.
- README documents the worker's current split location and needs a focused path update.

## Plan
1. Copy the verified full worker implementation into root sw.js without changing app-only behavior.
2. Delete assets/js/sw.js.
3. Update the README inventory to identify root sw.js as the complete app-only worker.
4. Fetch back all affected files and validate JavaScript syntax, cache shell, page registration, and final paths.

## Verification required
- Root sw.js contains the full service-worker implementation.
- assets/js/sw.js is absent.
- app.html remains the only page registering ./sw.js, scoped to ./app.html.
- Worker cache/fallback remain app-only; homepage/privacy assets are not precached.
- Only README.md, sw.js and assets/js/sw.js are changed.
