# Video Frame Extractor — Project Context

## Repository

- Repository: toptstudio/Video-Frame-Extractor
- Working branch: vf
- Site: https://vf.toptstudio.xyz/
- Product: extract still frames from local video files in the browser.
- Stack: static HTML, CSS and JavaScript; no assumed bundler/framework.

## User-facing files

| Path | Purpose |
|---|---|
| index.html | Homepage and tool guide |
| privacy.html | Privacy/storage/third-party disclosure |
| app.html | Browser frame-extraction application |
| site.css, site.js | Shared homepage/privacy styles and behavior |
| sw.js | Root-scope service worker and offline shell |
| lang/ | Dynamically loaded translations |
| manifest.json, icon.svg | PWA metadata and existing brand artwork |
| robots.txt, sitemap.txt, sitemap.xml, CNAME | Search discovery and custom domain |

## Runtime contracts

- Video decoding, canvas extraction and downloads are client-side.
- Theme and locale preferences use vtf-theme and vtf-locale.
- Keep light/dark modes complete and accessible.
- Retain root service-worker registration and scope; update precache paths and cache version atomically with asset moves.
- Keep privacy copy aligned with browser storage, service-worker caching, advertising tags, external links and hosting.
- Do not save user media or personal form values in audit output.

## Central tools

- Project rules: this directory's AGENTS.md.
- Audit/monitor commands and requirements: tools/video-frame-extractor/README.md.
- Script source and tests: tools/video-frame-extractor/.
- Reusable workflows: .github/workflows/reusable-vf-ui-audit.yml and .github/workflows/reusable-vf-workflow-monitor.yml.

The VF website repository retains only a short root AGENTS.md pointer and thin Actions callers. Re-fetch the target repository and current workflows before relying on any path or deployment detail in this context.
