# Temporary Repository Preflight

- Target repository: toptstudio/LanScanner
- Target branch: LanScanner
- Prepared: 2026-12-27
- Authorized scope: Repair `index.html` and `privacy.html` only after restoring the two page stylesheets from the pre-previous-change baseline, removing my unrequested appended CSS rules. Correct the page content to match the restored original scanner behavior and the existing styles. Apply and verify each changed file in its own separate commit before proceeding to the next file.
- Explicit exclusions: Do not modify scanner JavaScript, app.html layout/content, README/llms, manifest, service worker, image files, build/deployment workflows or unrelated files. Do not add new CSS rules or dependencies. No bundled multi-file commits and no force-push.

## Verified constraints
- Target repository/branch identity and current HEAD/tree verified from GitHub.
- The previous commit appended duplicate redesign rules to `assets/css/site.css` and `assets/css/privacy.css`; these two files have original baseline versions available.
- Current scanner `assets/js/app.js` was restored byte-for-byte to its original baseline. Its behavior is selected IPv4 /24 dual-pass host checks with a three-second pause, and separate automatic gateway diagnostics on port 80 with 1,200 ms per-request timeout.
- Existing homepage and privacy stylesheet sources already define the page layout and responsive styles; no new design-system rules are required.
- Target root AGENTS.md and AI-CONTEXT.md are absent. Project source has README.md and llms.txt, but these are out of scope.
- Repository has no project build script or workflow for automatic HTML/CSS/JS production minification. Do not introduce tooling outside the authorised file scope; report this standards blocker.

## Plan
1. Restore `assets/css/site.css` to exact original baseline in one commit; fetch back and verify hash before next write.
2. Restore `assets/css/privacy.css` to exact original baseline in a separate commit; fetch back and verify hash before next write.
3. Reinspect original styles and the page DOM. Repair/redesign `index.html` alone in its own commit. Fetch back, validate IDs, references, headings and links before next write.
4. Repair/redesign `privacy.html` alone in its own commit. Fetch back and repeat the validation independently.

## Verification required
- Each target write is exactly one file in one commit, never a bundled write.
- Restored stylesheet blob hashes match the baseline.
- Each HTML page parses; IDs are unique; all in-page anchors resolve; local assets and page navigation references are valid.
- Page claims match the restored scanner code, especially two passes with a three-second interval and the additional automatic gateway requests.
- No scanner/app behavior, other pages or out-of-scope files change.
- Report saved commits and static/browser/deployment checks separately; do not claim a live deployment without evidence.
