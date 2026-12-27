# Temporary Repository Preflight

- Target repository: toptstudio/CBI-Unlimited-Clipboard
- Target branch: CBI
- Prepared: 2026-12-27
- Authorized scope: Move CBI page CSS, JavaScript, icons and web manifest into an assets/ folder organised as css/, icons/, js/ and manifest/; update page references, service-worker cache/precache paths and repository documentation.
- Explicit exclusions: No changes to app functionality, data processing, privacy disclosures, external navigation confirmation behavior, SEO metadata beyond relocated asset URLs, hosting provider, Pages branch/root, or unrelated workflows.

## Verified constraints
- Target repository default/deployment branch: CBI; public repository with push permission.
- Target is plain HTML/CSS/JavaScript with no package.json or bundler.
- The three HTML pages currently contain embedded CSS and page scripts.
- Icons and manifest are currently root-level; the manifest's relative scope/start/icon URLs and service-worker cache paths must be adjusted after relocation.
- sw.js is root-level and currently excludes all assets/ resources from caching; this must be changed when the new structure is introduced.
- Existing shared external-link confirmation JS is already committed and must retain identical behavior.
- Preserve the existing theme implementation, page routes, manifest start URL/scope, privacy route, and offline app shell.

## Plan
1. Extract homepage, app and privacy CSS to dedicated assets/css files; extract shared theme initialization, shared page behavior, app logic and outbound-link confirmation to assets/js files.
2. Move existing icons to assets/icons and the web manifest to assets/manifest; rewrite HTML metadata, manifest URLs, internal icon references and README structure.
3. Update the service-worker cache version, precache paths, ignored-resource logic and app navigation coverage for the relocated resources.
4. Create one atomic commit from a freshly verified branch head, then fetch back all changed sources/assets and verify references, binary blobs, JSON, JavaScript syntax, and service-worker contracts.

## Verification required
- No references remain to the old root-level asset paths.
- All CSS and JS references resolve from index.html, app.html and privacy.html.
- Manifest start_url/id/scope resolve to app.html and icon URLs resolve under assets/icons.
- Service-worker shell cache includes the relocated assets and continues to serve app navigation offline.
- Existing page CSS, scripts, external-link prompts, theme selection, app file/clipboard behavior and route metadata are preserved.
- Distinguish source fetch-back from automated tests, browser rendering, deployment and live verification.
