# Temporary Repository Preflight

- Target repository: toptstudio/Video-Frame-Extractor
- Target branch: vf
- Prepared: 2026-12-27
- Authorized scope: Limit service-worker registration and offline caching to app.html and its required same-origin resources; retain a minimal root service-worker loader because the worker implementation is stored under assets/.
- Explicit exclusions: Do not redesign pages, edit translations, change app extraction logic, alter the root loader path, or modify unrelated metadata/assets.

## Verified constraints
- app.html is the only page that registers the service worker.
- The browser's maximum allowed service-worker scope defaults to the script's directory. The implementation under assets/js/ cannot control /app.html without the server's Service-Worker-Allowed response header.
- The root sw.js is a 35-byte importScripts loader; it can remain the root-scoped registration URL while app.html requests the narrower ./app.html scope.
- The current worker precaches homepage/privacy resources and falls back to index.html; that must be narrowed to app.html, its manifest/icon and language scripts.
- Preserve the root loader and full implementation separation.

## Plan
1. Change only app.html registration options to scope the worker to ./app.html.
2. Narrow assets/js/sw.js precache/fallback to the application shell/resources and bump cache version.
3. Correct README's loader-scope description.
4. Validate worker JavaScript syntax, cache list, scope registration, app metadata and saved target paths.

## Verification required
- No homepage or privacy page falls within the worker registration scope.
- App shell and all required translation scripts remain cached.
- Previous vtf caches are deleted by the existing activation cleanup.
- app.html, worker implementation and README are the only target files changed.
