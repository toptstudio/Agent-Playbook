# Video Frame Extractor — AI Context

> Last reviewed against branch `vf` at commit `4da97bf488cbca1f510d5d08553570af7e044ea2` on 2026-12-27 (Asia/Dhaka). Re-fetch the branch before relying on this snapshot.

## Repository

- Repository: `toptstudio/Video-Frame-Extractor`
- Working branch: `vf`
- Live site: https://vf.toptstudio.xyz/
- Product: extract and download still frames from local video files in a browser.
- Stack: static HTML, CSS and JavaScript; no assumed bundler or framework.

## User-facing source

| Path | Responsibility |
|---|---|
| `index.html` | Homepage and tool guide |
| `privacy.html` | Privacy/storage/third-party disclosure |
| `app.html` | Browser frame-extraction application |
| `site.css`, `site.js` | Shared homepage/privacy design and behavior |
| `sw.js` | Root-scope service worker and offline shell |
| `lang/` | 57 dynamically loaded language modules |
| `manifest.json`, `icon.svg` | PWA metadata and existing brand artwork |
| `robots.txt`, `sitemap.txt`, `sitemap.xml` | Search discovery |
| `CNAME` | Custom domain |

## Runtime contracts

- Video decoding, canvas extraction and frame downloads are client-side.
- Theme preference: `vtf-theme`; locale preference: `vtf-locale`.
- Keep both light and dark theme states complete and accessible.
- Retain the root service-worker registration/scope; update precache paths and version together when assets move.
- Keep privacy copy aligned with actual browser storage, service-worker caching, advertising tags, third-party links and hosting.
- Do not store user-provided media or personal form values in audit output.

## Central agent resources

- Project rules: `projects/video-frame-extractor/AGENTS.md`
- Audit/monitor tools and commands: `tools/video-frame-extractor/README.md`
- Tool source/tests: `tools/video-frame-extractor/`
- Reusable workflows: `.github/workflows/reusable-vf-ui-audit.yml` and `.github/workflows/reusable-vf-workflow-monitor.yml`
- The VF repository contains a tiny root `AGENTS.md` pointer and thin workflow callers only; agent-only tools are not website runtime files.

## Verification

- UI audit: three routes (`/`, `/privacy.html`, `/app.html`) × six widths (320, 360, 390, 768, 1024, 1440) × light/dark, with screenshots and browser/network diagnostics.
- Unit tests: `test_ui_audit.py` and `test_workflow_monitor.py` in the central tools folder.
- Deployment and live CDN freshness are separate checks. Verify the matching Pages run and then request public URLs with cache-busting; a source commit is not proof of a fresh site.
- Latest previously observed audit/deployment runs belong to an earlier HEAD; re-fetch current workflow runs before reporting any current release status.
