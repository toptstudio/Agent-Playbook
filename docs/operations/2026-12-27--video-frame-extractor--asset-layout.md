# Video Frame Extractor — asset architecture and optimization

- **Status:** PARTIALLY-COMPLETED
- **Prepared:** 2026-12-27 (Asia/Dhaka)
- **Target repository:** toptstudio/Video-Frame-Extractor
- **Target branch:** vf
- **Starting HEAD SHA:** 4da97bf488cbca1f510d5d08553570af7e044ea2
- **Target site/release:** https://vf.toptstudio.xyz/
- **User-requested scope:** Organize frontend CSS, JavaScript, translation scripts and icon assets under dedicated asset directories; make the homepage, privacy page and extractor app load those assets; derive favicon/PWA formats only from the existing SVG; improve the product UI and network states; move VF-only agent guidance, audit/monitor scripts, tests, dependencies and workflow implementations into the central Agent Playbook; keep only minimal discovery/caller files in VF; deduplicate overlapping central guidance without losing safety rules or verified history.
- **Explicit exclusions:** No new logo artwork when an existing vector logo is available; no audit ZIP delivery; no changes to extraction algorithms, page copy, language content, privacy behavior, third-party services or website UI during the documentation/tool relocation; no blind in-place minification, placeholder files, invented assets or unnecessary dependencies; do not remove failed/successful/active workflow history.

## Research and audit

- Sources reviewed: central AGENTS.md, AI-CONTEXT.md, docs/mandatory-repository-change-gate.md, docs/agent-context-and-learning.md, docs/github-command-patterns.md, docs/ui-and-code-standards.md, docs/automated-ui-audit-and-repair.md, docs/deployment-and-live-verification.md, docs/other-repository-editing.md, and the operation-record template.
- Verified current state at target HEAD: the guide/privacy pages use root-level site.css and site.js; app.html contains approximately 18.4 KB of inline CSS and 32.7 KB of inline application JavaScript; 57 language scripts live under root lang/; icon.svg is the existing VF brand source; manifest.json currently references only the SVG; sw.js is registered from the site root and owns the root-scope offline shell.
- Important preservation constraint: keep a root service-worker entry file so the registered worker retains site-wide scope on static Pages hosting; move its implementation into the dedicated JS folder and keep the root file as a minimal loader.
- Risks/assumptions to verify: all language requests and cached language paths must move together; app theme initialization order must not cause a flash or change saved preference; all three HTML pages must resolve the icon family and CSS/JS references; generated raster icons must visually reuse the exact existing SVG artwork.

## Ordered execution plan

1. Re-fetch the latest VF and playbook branch heads and confirm the active preflight record before any target write.
2. Centralize the verified VF project context and full agent instructions under `projects/video-frame-extractor/`; leave only a short root `AGENTS.md` pointer in VF.
3. Move the UI audit and workflow monitor implementations, their tests, requirements and command guide under `tools/video-frame-extractor/` in the playbook. Move the full Actions implementation into central reusable `workflow_call` definitions; retain only minimal VF caller workflows so checks still run against VF source.
4. Remove the duplicated VF-local `AI-CONTEXT.md`, full `AGENTS.md`, `docs/UI-AUDIT.md`, `scripts/` and `requirements-ui-audit.txt` after verifying exact copies are saved centrally. Keep product/source/documentation files and deployment configuration in VF.
5. Consolidate overlapping playbook docs and entry-point text; update README, AI-CONTEXT, validator requirements and links. Preserve the mandatory gate, source-of-truth rules, verified operation records, improvement history and safety constraints.
6. Complete the requested static asset layout and UI/network improvements only as a separate, scoped implementation after the agent/tool cleanup has been verified; do not mix these with the documentation/tool relocation commit.
7. Run central playbook validation and Python tool tests, verify reusable workflow paths and target callers, fetch back both repositories, then audit/deploy the target only when site source is changed. Report workflow and live-site status separately.

## Behavior to preserve

- Browser-local video processing and all extraction/download behavior; no unnecessary product interface or added network dependency.
- All 57 translation payloads, dynamic language loading, RTL behavior and the vtf-locale preference.
- The responsive UI audit, workflow-failure triage and gated cancellation cleanup behavior when their code is centralized.
- vtf-theme persistence, light/dark state, page copy, navigation, metadata, canonical URLs and accessibility semantics.
- Offline service-worker scope and cache behavior, with a version bump and updated asset shell.
- Existing SVG brand identity; raster files are derived formats of that exact artwork.

## Verification plan

- Source checks: VF no longer contains full agent-only docs, audit scripts, tests or audit dependency manifests; the root `AGENTS.md` points to the central project context; thin workflow callers resolve to central reusable workflows; website source/asset paths remain unchanged by this relocation.
- Central tests/build: playbook validator, Python compile checks, UI audit unit tests, workflow monitor unit tests, and reusable workflow YAML structure checks.
- Fetch-back: verify target branch HEAD, tree paths, all new/updated files and raster file signatures.
- Deployment: wait for a successful Pages deployment associated with the exact target commit; do not infer live status from a source push.
- Live verification: try the homepage, privacy/app routes and all new referenced static assets with cache-busting; record DNS/host failures honestly and do not treat them as deployment failures unless the deployment itself fails.

## Execution result

- **Target commit:** `973f1ce3f8b525dec35ae489574cbba005132a70` — https://github.com/toptstudio/Video-Frame-Extractor/commit/973f1ce3f8b525dec35ae489574cbba005132a70
- **Central playbook commits:** preflight `29a37e70e7f0df39d2ac40fef814efdfc3a14b8d`; centralized VF context/tools `7a5ca789f042f6aecd3160ceb985dd63d144b4d0`; consolidated playbook `a4bd52f10b331f800a75a38518a2a595398ba2f0`.
- **Changed VF paths:** root `AGENTS.md` reduced to a central discovery pointer; `README.md` updated with links to central project docs/tools; `.github/workflows/ui-audit.yml` and `.github/workflows/workflow-monitor.yml` now call central reusable workflows. Removed `AI-CONTEXT.md`, `docs/UI-AUDIT.md`, `scripts/ui_audit.py`, `scripts/workflow_monitor.py`, both test files and `requirements-ui-audit.txt` after central copies were committed.
- **Website preservation:** `index.html`, `privacy.html`, `app.html`, `site.css`, `site.js`, `sw.js`, `manifest.json` and `icon.svg` retain their exact prior blob SHAs. No website UI/runtime code, image, icon, or extraction behavior changed in this cleanup.
- **Central fetch-back:** all central VF context, tools, tests, requirement and workflow files were fetched back; the central tree contained each required path.
- **Target fetch-back:** the VF branch and tree were fetched after commit; all seven agent/tool-only paths are absent; all eight protected website files retained their original blob SHAs; both workflow callers point to central reusable workflows.
- **Central validation:** successful run [52093208586](https://github.com/toptstudio/ToptStudio-Agent-Playbook/actions/runs/52093208586) for central HEAD `a4bd52f10b331f800a75a38518a2a595398ba2f0`.
- **Target UI audit:** run [52093389538](https://github.com/toptstudio/Video-Frame-Extractor/actions/runs/52093389538) is in progress for target commit `973f1ce3f8b525dec35ae489574cbba005132a70`; target checkout and central tools checkout succeeded.
- **Target Pages deployment:** run [52093387417](https://github.com/toptstudio/Video-Frame-Extractor/actions/runs/52093387417) completed successfully for the same target commit.
- **Target UI audit:** run [52093389538](https://github.com/toptstudio/Video-Frame-Extractor/actions/runs/52093389538) completed successfully for the same target commit.
- **Target workflow monitor:** run [52093517361](https://github.com/toptstudio/Video-Frame-Extractor/actions/runs/52093517361) was in progress at the final check; it is the normal post-audit cleanup monitor, which is restricted to stale cancelled runs and does not touch failed/successful/active history.
- **Live verification:** three cache-busted requests to `/`, `/privacy.html` and `/app.html` were attempted through the web fetcher and direct curl. Both routes of access reported the custom domain unavailable; direct curl specifically returned DNS resolution failure (HTTP 000). Public CDN freshness therefore remains unverified.
- **Central validation:** run [52093493535](https://github.com/toptstudio/ToptStudio-Agent-Playbook/actions/runs/52093493535) was queued for central completion-record commit `05b45b0fbf37ce6a3b3c76f952d98d7a19d9e943` at final check; the immediately preceding full validation [52093208586](https://github.com/toptstudio/ToptStudio-Agent-Playbook/actions/runs/52093208586) passed, including the centralized VF unit tests.
- **Remaining:** public live-site freshness is not verified because DNS resolution failed from the available fetch environments.
- **Scope note:** this operation completed the agent/documentation/tool centralization and playbook deduplication. The planned website asset-folder relocation and UI/network-state redesign are separate implementation work and were not performed in this cleanup.

## Central record commits

- Preflight commit: `29a37e70e7f0df39d2ac40fef814efdfc3a14b8d`
- Completion update commit: `05b45b0fbf37ce6a3b3c76f952d98d7a19d9e943`
- Final verification update commit: pending
