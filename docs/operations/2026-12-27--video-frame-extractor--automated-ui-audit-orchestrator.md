# Automated UI Audit and Repair Orchestrator

- **Status:** COMPLETED-WITH-LIMITATIONS
- **Prepared:** 2026-12-27
- **Target repository:** `toptstudio/Video-Frame-Extractor`
- **Target branch:** `vf`
- **Starting HEAD SHA:** `8ae193d9df710ecb9f1170e53ca482c00dc5df01`
- **Final target HEAD SHA:** `4da97bf488cbca1f510d5d08553570af7e044ea2`
- **Target site/release:** `https://vf.toptstudio.xyz/`
- **User-requested scope:** Add a repeatable, screenshot-based UI audit and bounded AI-assisted repair loop; require complete dark/light theme parity; inspect responsive layout, contrast, colors, overlap, clipping, navigation, browser errors and performance signals; wait for explicit AI-agent/playbook success signals before rerunning verification; review workflow failures from actual logs; safely remove only superseded cancelled workflow runs after matching current-head audit and deployment success; improve central agent-playbook efficiency by consolidating duplicate instructions; preserve readable source and use production minification only where the build pipeline supports separate outputs; keep all technical artifacts free of raw user-message text.
- **Explicit exclusions:** No raw prompt text in repository files, issue/PR comments, reports, telemetry or commit messages; no secrets; no deletion of failed/successful/active workflow runs; no cancellation or deletion of the current/pending deployment; no in-place minification of readable source; no broad rewrite of the frame-extraction engine, language packs or service worker unless a verified regression requires it.

## Research and audit

### Current state verified at preflight
- `vf` is the repository default branch and is at the recorded SHA; comparison against the previous known head reports no intervening commit.
- The guide and policy pages share `site.css` and `site.js`. The guide CSS defines one light-oriented palette and no `data-theme`, `prefers-color-scheme` or explicit dark-theme token set.
- The extraction app already has dark and light variants, persists `vtf-theme`, and toggles `body.dark` / `body.light`; preserve its existing interaction and storage behavior.
- The pages' previous deployment workflow and live-CDN checks are separate gates; a successful build or workflow must not be represented as proof of visual/live verification.
- The project does not expose a local `AI-CONTEXT.md` or root `AGENTS.md`; this task will add a concise local automation contract/context only if useful.

### Sources reviewed
- Playwright Python screenshots: https://playwright.dev/python/docs/screenshots
- Playwright device/viewport and color-scheme emulation: https://playwright.dev/docs/emulation
- Playwright accessibility testing limits and axe integration: https://playwright.dev/docs/accessibility-testing
- Playwright screenshot comparisons and environment caveats: https://playwright.dev/docs/test-snapshots
- Deque axe-core contrast guidance: https://dequeuniversity.com/rules/axe/4.14/color-contrast
- W3C WCAG 2.2 Quick Reference: https://www.w3.org/WAI/WCAG22/quickref/
- Topt Studio central research baseline: `docs/research-based-ui-engineering.md`

### Research-derived rules
- Use a real browser (Playwright) for viewport emulation, screenshots, browser console/page errors, failed requests, computed layout and theme checks. Static regex is supplementary, not visual proof.
- Require at least two complete theme states (dark and light) with semantic token coverage and state parity. Validate actual computed colors/contrast for both modes; do not infer parity merely from a theme toggle or `color-scheme` declaration.
- Use WCAG AA text contrast thresholds (4.5:1 normal text; 3:1 large text) and manual review for gradients, images, pseudo-elements, overlays, transparency and ambiguous paint.
- Capture a baseline and post-repair screenshot matrix for desktop, tablet and compact/mobile widths; save screenshots/reports as local or CI artifacts, not source-controlled noise by default.
- Audit overflow, clipping, sticky/fixed overlays, interactive-control overlap, alignment/spacing proxies, missing anchors, inaccessible controls, console/page errors and failed/HTTP-error requests.
- A Python orchestrator may launch a configured external coding agent and then wait on a run-specific, validated JSON success signal before rerunning checks. If no agent runner is configured, it must report that blocker; it must not fabricate an agent run or signal.
- Bound retries, use timeouts and avoid thrashing. Re-audit after each signal; stop on success, a hard blocker, or configured pass limit. Keep technical summaries sanitized; never persist the raw incoming prompt.
- Auto-fix only deterministic, low-risk issues. For ambiguous color/layout findings, give the coding agent the sanitized findings and require a focused source-level correction plus evidence.

## Ordered execution plan
1. Commit this preflight record to central `main`, fetch it back and verify exact content.
2. Add central UI-audit/repair operating rules, agent-signal contract and reusable command patterns; update playbook context and validator.
3. Fetch the updated target branch head and inspect the relevant HTML/CSS/JS and workflow again before target writes.
4. Add a Python Playwright orchestrator with baseline/post-fix modes, responsive/theme screenshot matrix, layout/error/contrast checks, bounded retry/wait behavior, run-specific agent handshake, sanitized reports and explicit exit codes.
5. Add minimal dependency/CI wiring for reproducible headless Chromium audits without adding a full frontend framework.
6. Complete the missing guide/privacy dark mode and theme control using semantic shared tokens; preserve the app's existing two-theme implementation and verify both variants across all pages.
7. Run Python syntax/unit checks and the real browser workflow when available; fetch every changed path back; inspect the diff and preserve the extractor, service-worker, language and manifest behavior.
8. Wait for the matching GitHub Actions run to succeed, then perform cache-busted live checks and browser screenshots where the environment allows.
9. Update this central record, improvement log and AI context with factual commit, screenshots/artifacts, tests, deployment and live-verification evidence; fetch the record back.

## Behavior to preserve
- Existing app theme state in `vtf-theme` (dark/light), language preference `vtf-locale`, file processing in-browser, keyboard/native controls, page navigation, metadata, language files, offline caching and extraction/download behavior.
- Existing guide and privacy content, anchors, navigation destinations, shared TOC behavior and privacy accuracy.
- No unnecessary dependencies, heavy full-repository rewrites, or source-controlled screenshots unless they are deliberately selected baselines.

## Verification plan
- Source checks: Python compile; HTML structure/duplicate IDs/local links; CSS tokens and dark/light selector completeness; JavaScript syntax; safe diff review.
- Browser: Playwright Chromium at 320, 360, 390, 768 and 1440 CSS px; dark/light modes; guide, privacy and app routes; screenshots before/after; viewport overflow, element clipping, interactive overlap, computed contrast, missing targets, console/page errors, request failures and timing metrics.
- Agent gate: require matching run/pass ID, explicit success status, target workspace ready, playbook/context update confirmed and a non-empty context commit reference before post-repair verification.
- Tests/build: project Pages workflow and any dedicated UI audit workflow.
- Fetch-back: verify all modified target files and central records from their remote branches.
- Deployment: match workflow head SHA to final target commit; wait for all required jobs.
- Live verification: cache-busted HTTP fetch of `/`, `/privacy.html` and `/app.html`, followed by browser screenshot checks; retry transient stale content at most three times.
- Reporting: distinguish static checks, browser audits, agent signals, build/deployment and public live verification. Never claim an unavailable check succeeded.

## Final execution result — 2026-12-27

### Target implementation and commits
- Final branch vf HEAD: 4da97bf488cbca1f510d5d08553570af7e044ea2.
- Focused target commits: b00bfd9fdbad3f6ef1f11afa324291f93135a915 (monitor integration and hero sampling); 0b8848905916f3c1df21d4218a86faa31d576016 (monitor log request syntax and compile gate); cc954a0b409c5cae0106ac7c4a2e937b90a9e92b (Step Summary syntax/format); 4da97bf488cbca1f510d5d08553570af7e044ea2 (failure collector branch parameter and sanitized exception output).
- Added target files: scripts/ui_audit.py, scripts/test_ui_audit.py, requirements-ui-audit.txt, scripts/workflow_monitor.py, scripts/test_workflow_monitor.py, .github/workflows/ui-audit.yml, .github/workflows/workflow-monitor.yml, docs/UI-AUDIT.md, AI-CONTEXT.md and AGENTS.md.
- Generated screenshots and reports remain CI artifacts, not committed source files.

### Final automated verification
- Responsive UI Audit run 52088489435 completed successfully on the final SHA. It covered three routes, six widths (320, 360, 390, 768, 1024, 1440), and both themes: 36 browser combinations and 36 screenshots; zero hard errors.
- The audit report recorded six repeated contrast warnings for the homepage secondary CTA because the sampler used the pale page canvas rather than the dark hero gradient. Screenshot pixel samples from the actual dark CTA surface yielded approximately 10.5:1 white-text contrast. These remain documented scanner false positives/manual-review findings, not silently suppressed claims.
- Pages build and deployment run 52088488244 completed successfully on the same final SHA; build, report and deploy jobs passed.
- Workflow Monitor run 52088616254 completed successfully. Python compilation and all 12 monitor unit tests passed.
- The monitor deleted exactly three old completed cancelled Pages runs, capped at three per pass: 51653349330, 51736642764 and 51736655244. Each ID was queried afterward and returned 404. No failed, successful, current-head or active run was deleted.
- More old cancelled UI/Pages runs remain; the 15-minute schedule can continue in further capped batches once current-head release gates pass and no monitored workflow is active.
- The monitor summarized two older UI-audit failures but its API job-log download reported unavailable-log errors for those old records. Their actual failed job logs were inspected directly during this task; the underlying records were retained.

### Failure diagnosis and repairs
- UI Audit 52084531124: Python event-listener callback syntax error; fixed in a later runner commit.
- UI Audit 52085488329: malformed contrast function declaration; fixed before later successful browser audits.
- Monitor 52088032117: missing closing parenthesis in the job-log request; fixed in 0b884890.
- Monitor 52088240559: malformed Step Summary URL guard and format placeholder; fixed in cc954a0b.
- Monitor 52088412390: undefined branch variable in the failure collector; fixed in 4da97bf.
- Failed workflow records remain available for review; system-cancelled runs were distinguished from test failures.

### Central playbook and maintainability
- Central main now has canonical cross-repository, automated UI audit, agent signal and workflow monitoring rules. AGENTS.md and CHATGPT.md entry points were shortened to canonical references instead of repeating long policies.
- Fixed literal escaped newline markers in central README and AI-CONTEXT indexes. Added monitor policy to central context.
- Central playbook validation run 52086856702 passed.
- Raw user-message text was not stored in source, reports, agent tasks, workflow summaries or commit messages.
- No dead or demonstrably redundant AI-generated code comments were found for safe removal. Readable HTML/CSS/JS/Python source was preserved. No separate production minification pipeline exists in this static Jekyll project, so no destructive in-place minification was performed.
- No external LLM coding-agent executable/provider is configured in GitHub. The monitor is deterministic automation; the UI runner supports an external agent command and explicit signal gate, but no autonomous external agent handoff was invoked.
- Pages deployment succeeded, but a separate cache-busted public-CDN/browser confirmation was not performed in this final run.

### Remaining limitations
- The color sampler still reports six false-positive CTA contrast warnings for the dark hero gradient; screenshot sampling supports approximately 10.5:1 actual contrast. Gradient-backed text remains flagged for manual review.
- The monitor reported unavailable API downloads for some historical failed job logs; those actual logs were separately inspected via GitHub Actions during this task.
- ChatGPT client connection-interruption messages are outside this website/repository and cannot be repaired by changing Video Frame Extractor source.

## Central record commits
- Preflight and scope expansion: cf380edd0a379a71fe39d8d931637a0bdc3bab96; later playbook rule/index updates are on current main.
- Completion update commit: 8f3f94c3af2cd6cf1c394b89cf27c2dc980600ba.




## Scope expansion — workflow history monitoring and safe cleanup

- This extension was made only after the earlier Pages deployment and 36-case browser audit completed successfully on the then-current HEAD.
- Monitor only the project's own `vf` branch and the allowlisted `Responsive UI Audit` / `pages build and deployment` workflows.
- Fetch and summarize actual logs from failed jobs; preserve failed run records so root causes remain inspectable.
- Never delete queued, in-progress, pending-deployment, failed or successful runs. Never delete a run for the current deployed commit.
- A cancellation becomes cleanup-eligible only when the current branch HEAD has both a successful Pages deployment and a successful responsive UI audit, and a later successful run of the same workflow supersedes it.
- Cleanup is capped at three cancelled runs per monitor execution. If either current-head workflow is pending, in progress, missing or unsuccessful, cleanup must be a no-op.
- Use the GitHub Actions token with Actions: write only in a trusted workflow on the repository's own default branch; do not execute untrusted pull-request code under `workflow_run`.
- Preserve readable HTML/CSS/JS/Python source. There is no existing custom production minification build in this project; do not replace maintained source with minified text or add a duplicate build system solely to save whitespace.
- No raw user instruction or prompt is to be sent to a monitor task or persisted in a report.

## Scope-expansion preflight
1. Add central workflow-monitoring guidance and shorten duplicate entry-point instructions to point to the canonical documents.
2. Fix literal escaped newline sequences in central README and AI-CONTEXT indexes.
3. Add a tested Python run monitor and least-privilege workflow on `vf`; keep cleanup guarded and capped.
4. Correct the one known false-positive hero-gradient contrast sample in the audit runner without changing page appearance.
5. Run dependency-free unit tests, current-head audit and Pages deployment; inspect the run report and screenshots.
6. Fetch back all target and central files; update this same record, improvement log and context index with evidence and remaining limitations.
