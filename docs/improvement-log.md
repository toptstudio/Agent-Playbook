# Topt Studio Improvement Log

This is a curated record of verified, reusable lessons from work in Topt Studio repositories. It is not a raw chat transcript. New entries must include evidence or clearly say when evidence is unavailable.

## 2026-12-27 — CBI Unlimited Clipboard (`CBI`)

### Shared header and navigation

- Refined the homepage three-dot disclosure navigation with guide-section links, responsive panel behaviour, active-section indication, keyboard focus and closing behaviour.
- Kept the privacy page menu policy-specific; do not carry homepage guide-section links into that menu.
- Matched the privacy-page header's brand lockup, theme control, three-dot navigation and Open Clipboard action to the homepage, while retaining the privacy-specific menu entries.
- Lesson: when two pages should share a header, copy/compare the actual shared structure and responsive CSS rather than recreating an approximate version.

### Hero and workflow illustration

- Removed the outer frame around the homepage hero copy while preserving the dark illustrative workflow card.
- Changed the workflow label from `ONE FILE · ORDERED PARTS` to `ORDERED PARTS`.
- Improved the completed chunk's checkmark with a dedicated SVG and a green gradient badge.
- Moved the decorative rings farther into the lower-right background and gave waiting rows a solid dark surface so labels such as `04 / Waiting / About 1 MB` and `05 / Waiting / About 1 MB` remain unobstructed.
- Lesson: decorative circles and rings must never compete with text; place them behind content, lower their contrast and preserve an opaque text surface.

### Footer system

- Rebuilt the homepage footer around a product-title/copyright row, a supporting description and a separate links/back-to-top row.
- Explicitly right-aligned the copyright within a full-width grid so its right edge matches the footer content edge.
- Matched the privacy footer to the same homepage footer CSS and responsive positioning while preserving its link labels: `Home and guide`, `Open the tool`, `Contact`.
- Lesson: for precise left/right footer alignment, use a full-width grid with `minmax(0,1fr) auto` and `justify-self:end`; avoid relying only on inline flex content width.

### Icon family and PWA cache

- Created a consistent purple rounded-square layered-mark identity across SVG, ICO, 96px favicon, 180px Apple touch icon, 192px app icon, 512px app icon and a dedicated 512px maskable icon.
- Updated HTML icon references and the web app manifest together, added a maskable icon entry, versioned the asset URLs and bumped the service-worker cache to invalidate old assets.
- Lesson: changing a favicon is a family update, not a single-file swap. Update every reference and the PWA cache together.

### Robots and sitemap ordering

- The established Topt Studio robots pattern uses `Allow: /` and lists the TXT sitemap before the XML sitemap when both are provided.
- This ordering was applied to the known project branches: CBI, Online-Mode, LanScanner, vf and NORMAL.
- Lesson: preserve a consistent robots.txt pattern across projects, but confirm the actual canonical site URL for each project before editing.

### GitHub evidence commits

- Header/navigation and visual page refinements: `8397b28b9f5b77b073aee61bc67753b0fbf84022`, `726b4af81b97b5de33e10feef41142416f9c8222`, `cec432f110bec9fdc62166d6aa730b316b526d58`.
- Privacy navigation/footer and homepage footer/header work: `4c8c5af969371f3975005aff1243fe9583f3e188`, `32f665fb55672fd57da7b0b96cfc3d1e0f8dc122`, `c5b602e98c289ee60b532e1937d4c4e7a9e3ada1`, `cb321c755a82d2f6e0c6ef1346c60cb3dae5f16e`, `d74e7c85d7500c8c63d36550622a7a80df8923c3`.
- Icon family and PWA cache refresh: `8b183549ddec8293e2cc80c664b7c7cfcb965829`.
- Chunk map checkmark and waiting-row layering: `344d89f58319c0dd5ed97cd40d197a17c9e917df`.

## Entry template

For future improvements, add:

- Date:
- Repository / branch:
- Files or subsystem:
- User goal:
- Change actually committed:
- Verification performed:
- Commit or PR evidence:
- Reusable lesson:
- Project-specific limitations:

## 2026-12-27 — Assistant-compatible context and cross-repository editing

**Area:** ChatGPT/Codex workflow, project memory and multi-repository maintenance.

- Added a ChatGPT-specific operating entry point that requires the assistant to fetch and read target repository context and live source before editing.
- Added a Codex/AGENTS-compatible operating contract and short Claude, Gemini and Copilot adapters.
- Standardized the per-project memory layout: root `AI-CONTEXT.md`, local `AGENTS.md`, `docs/ai/DECISIONS.md`, `docs/ai/WORK-LOG.md` and temporary `docs/ai/SESSION-HANDOFF.md`.
- Added a context lifecycle defining what to load, what to save, when to update context and how to promote only verified reusable lessons.
- Added a safe editing procedure for repositories other than the central playbook, including permission checks, latest-branch reads, SHA-aware writes and fetch-back verification.
- Added a repository validation script and Actions workflow; GitHub Actions run [#1](https://github.com/toptstudio/ToptStudio-Agent-Playbook/actions/runs/52078800725) completed successfully.
- Evidence commits: `672de65f3ae0441fd35baf2437646dd99b7a6c10`, `cab716a994832170e727f5fc3d13329432304596`, `348eb5635ca7d26712fc0ee302bba8157c0f77a0`.

**Reusable rule:** Every adopting repository should carry a concise, locally available project context file. Agents must re-fetch current source; external central instructions are references that must be explicitly loaded, not automatically inherited.

**Limitation:** ChatGPT, Codex and other agents do not share a guaranteed global memory. The project files reduce context loss but do not replace current-source verification or guarantee that an agent has connector access.

## 2026-12-27 — Video Frame Extractor guide and privacy UI refinement

**Area:** Editorial landing-page UI, responsive layout and privacy-page consistency.

- Refined `toptstudio/Video-Frame-Extractor` on branch `vf`, changing only `index.html` and `privacy.html`.
- Research basis: Nielsen Norman Group homepage heuristics and usability heuristics; Apple Human Interface Guidelines on layout and design principles; WCAG 2.2; MDN responsive design and reduced-motion guidance; comparable video-to-image workflows from Clideo, EZGIF and VidShift.
- Applied a consistent neutral/amber/navy visual system, clearer eyebrow labels, stronger headline hierarchy, polished hero/illustration surfaces, cleaner navigation, improved reading widths and spacing, better policy introduction presentation, and a dark high-contrast footer.
- Preserved page copy, navigation destinations, section IDs, FAQ and table-of-contents scripts, existing tool entry points, metadata and service worker/app files.
- Evidence commit: [`db2ae0cd53f4c8c2cb72a4338d384cbcb14aefbd`](https://github.com/toptstudio/Video-Frame-Extractor/commit/db2ae0cd53f4c8c2cb72a4338d384cbcb14aefbd).
- Source fetch-back checks: no duplicate IDs; no broken in-page fragments; CSS block brace counts balanced; existing TOC functions retained. A live browser screenshot/interaction review and deployment confirmation were not available in this run.

**Reusable rule:** Use recognized usability/accessibility guidance to shape the hierarchy, but preserve the product's own identity and task flow. Apply shared tokens to related pages, retain page-specific navigation/content, and verify IDs/anchors/scripts after a CSS-first redesign.

**Limitation:** Static source checks are not a substitute for testing real responsive rendering, keyboard/touch interactions or the deployed CDN output. Do not describe this change as visually or live-site verified until those checks pass.

## 2026-12-27 — VF homepage and privacy redesign: consolidated architecture and evidence-based disclosure

**Area:** Video Frame Extractor guide and privacy frontend, branch vf.

- Replaced the earlier appended-CSS-overrides approach with one shared stylesheet, site.css, consumed by index.html and privacy.html.
- Extracted the duplicated navigation/TOC code into one shared site.js and added focus handoff to the selected section heading after TOC navigation.
- Rebuilt the first-screen hierarchy around one primary tool action, a frame-sequence visual, clear device-local processing facts, and a more readable guide layout. The privacy page now shares the same design system but keeps policy-only navigation.
- Rewrote privacy disclosures from direct code inspection: local video and generated frame handling, in-memory previews, localStorage preference keys vtf-theme and vtf-locale, service-worker Cache Storage, guide-page-only AdSense script, Google's advertising identifiers/cookies, external links/hosting and email contact.
- Preserved app.html, sw.js, manifest.json and the language directory unchanged by Git blob/tree SHA.
- Source commits: [1f08607](https://github.com/toptstudio/Video-Frame-Extractor/commit/1f08607c13fb7ab205165efc36c052cecc3c5f4c) and [8ae193d](https://github.com/toptstudio/Video-Frame-Extractor/commit/8ae193d9df710ecb9f1170e53ca482c00dc5df01).
- Static verification found no duplicate IDs or broken in-page links; the shared JavaScript parsed, CSS brace counts balanced, shared assets were present and all target files fetched back.
- GitHub Pages run [#52080704523](https://github.com/toptstudio/Video-Frame-Extractor/actions/runs/52080704523) completed successfully. The browser fetch service could not retrieve the custom domain in three cache-busted attempts, and real screenshot/mobile interaction QA was unavailable.

**Reusable rule:** Before redesign implementation, audit the existing cascade and scripts; replace stacked override layers with a shared source of truth when pages genuinely share a system. Privacy copy must be mapped to actual runtime code and third-party tags, not inferred from product marketing claims.

**Limitations:** A successful Pages workflow is not proof of fresh CDN content. Static source validation does not replace browser rendering, keyboard/touch testing or a live fetch.


## 2026-12-27 — UI audit orchestration and dual-theme enforcement

**Area:** Central playbook and Video Frame Extractor branch vf.

- Added a reusable UI audit/repair protocol with complete dark/light semantic theme requirements, WCAG AA contrast targets, screenshot matrix, responsive/layout/network checks, sanitized agent tasks and a run/pass-specific success handshake.
- The handshake requires both a central context update and a fetched-back central commit that is verifiably reachable from main before the orchestrator runs the post-repair audit.
- Reusable implementation is being introduced in VF as a Playwright Python runner, targeted helper tests, local context/rules, and a scheduled/on-change GitHub Actions screenshot audit.
- Raw user-message text is excluded from repository records, reports, agent tasks, commit messages and telemetry. Artifacts are limited to technical diagnostics and fixture/blank-state screenshots.

**Reusable rule:** A process exit is not an agent success signal. Wait for a run/pass-matched signal and verify its playbook commit on main before re-auditing. Keep visual heuristic findings distinct from confirmed defects, bound repair passes and preserve screenshots/reports as CI artifacts instead of source changes.

## 2026-12-27 — Workflow monitor and guarded stale-run cleanup completed

**Area:** Video Frame Extractor branch vf and central agent playbook.

- Added a Python Playwright audit for three routes, six widths and two themes. Final audit 52088489435 passed with 36 screenshots and zero hard errors.
- Pages deployment 52088488244 passed for the same final commit.
- Added a workflow monitor that compiles/tests its Python code, reviews failed job logs where available, preserves failure history, gates cleanup on current-head audit plus deployment success, rejects fork runs, and removes no more than three superseded cancellations per pass.
- Monitor 52088616254 passed 12 unit tests and deleted three old cancelled Pages runs: 51653349330, 51736642764 and 51736655244. Each deleted ID was verified absent. Failed workflow history was preserved.
- Three monitor implementation failures were diagnosed from real CI logs and repaired in focused commits. The final monitor run passed.
- Central entry-point duplication and escaped line breaks were corrected; central validator run 52086856702 passed.

**Reusable rule:** Keep workflow failure triage, release gates and deletion eligibility separate. Current-head UI audit plus Pages deployment are mandatory before cleanup. Failed and successful runs are never deletion candidates. Preserve logs and evidence, cap deletions, and distinguish system cancellations from code failures.

**Limitations:** The browser audit reports six false-positive CTA contrast warnings due to sampling the wrong background for a gradient hero. Screenshot pixel sampling showed approximately 10.5:1 actual white-on-dark contrast. Some historical job-log downloads were unavailable through the Python monitor API path but were inspected separately via the Actions log view. No external LLM coding-agent executable is configured; the monitor is deterministic automation.


## 2026-12-27 — Static asset architecture, source-derived icons and minimal network-aware UI

**Area:** Reusable frontend architecture and product-interface quality.

- Standardized a typed static asset layout: `assets/css/`, `assets/js/`, `assets/js/lang/` and `assets/icons/`, while preserving root route documents and the root service-worker scope contract.
- Added a requirement to keep the root service-worker entry as a minimal loader when implementation code is placed under the JS asset directory, and to update its precache list and cache version atomically with asset moves.
- Defined a no-duplicate-brand policy: when an SVG logo exists, derive required favicon, Apple touch and PWA raster/ICO formats from that exact artwork; validate file signatures and dimensions, update HTML/manifest/worker references together.
- Clarified that source files stay readable; only use generated minification when there is an existing or explicitly designed build pipeline, and base optimization on measured duplication/network cost rather than file-size aesthetics.
- Added a professional-minimal UI review: remove unsupported promo badges, duplicated FAQs/actions, misleading decorative empty states and redundant containers while preserving the primary workflow.
- Added resilient network-state guidance: accessible, non-blocking offline/error status, request/load feedback, cached fallback awareness and recovery actions; do not confuse offline processing with remote network requirements.
- Established Asia/Dhaka date rollover for ongoing operation Markdown files: rename the same active record when the user resumes on a new day, preserve its history, and do not duplicate completed records.

**Reusable rule:** Asset relocation is a compatibility change, not a file shuffle. Update consumers, dynamic loaders, manifest and service worker together; verify each route, every derived icon and offline cache before deployment. Interface polish should remove friction and unsupported noise before adding more visual elements.
