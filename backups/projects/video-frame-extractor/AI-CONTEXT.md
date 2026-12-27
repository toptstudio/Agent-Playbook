# Video Frame Extractor — Verified Project Context

This context belongs only to toptstudio/Video-Frame-Extractor. It is a public project reference, not personal memory for every adopter. Load it only when the active target is verified as this exact repository or the user explicitly requests an adaptation.

## Identity
- Repository: toptstudio/Video-Frame-Extractor
- Working branch: vf
- Site: https://vf.toptstudio.xyz/
- Product: extract still frames from local video in the browser.
- Stack: static HTML, CSS and JavaScript; no assumed bundler/framework.

## User-facing paths
- index.html: homepage and guide.
- privacy.html: privacy/storage/third-party disclosure.
- app.html: browser frame-extraction application.
- assets/css/site.css and assets/js/site.js: shared guide/privacy presentation.
- sw.js: root-scope service worker/offline shell.
- lang/: dynamically loaded translations.
- manifest.json and icon.svg: PWA metadata and existing brand artwork.
- robots.txt, sitemap.txt, sitemap.xml and CNAME: discovery and custom domain.

## Runtime contracts
- Decoding, canvas extraction and downloads are client-side.
- Theme/locale preferences use vtf-theme and vtf-locale.
- Keep service-worker root scope; update precache paths/cache version atomically with asset moves.
- Privacy copy must match browser storage, service worker, advertising, external links and hosting.
- Never place user media or personal form values in audit output.

## Central tools
Audit and monitor scripts, tests and requirements live in the central playbook under backups/tools/video-frame-extractor/. Reusable workflows live in .github/workflows/reusable-vf-*.yml. Re-fetch the target repository and current workflows before relying on this context.
