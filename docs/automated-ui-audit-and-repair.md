# Automated UI Audit, Repair and Verification

Prefer a project's existing audit runner when it meets this contract. Keep browser tooling and reusable implementation in the central playbook when the project repository should remain product-only.

## 1. Intake and privacy

- Convert the request to a short sanitized brief: target, intended behavior, constraints, exclusions and verification.
- Resolve known context from current source before asking for clarification.
- Never persist raw user messages, user media, personal form values, credentials, secrets or private URLs in task files, screenshots, reports or telemetry.
- Redact URL query strings and fragments from diagnostics.

## 2. Theme and visual contract

Follow [UI and Code Standards](ui-and-code-standards.md) for complete light/dark themes, state parity, accessibility and contrast. A theme must not reset page content, navigation, selection, progress or form values. Gradient, opacity, imagery and layered UI require screenshot/manual review.

## 3. Browser audit matrix

Use Playwright or an equivalent real browser engine. Cover every affected route, theme, viewport and relevant state. Recommended widths are 320, 360, 390, 768, 1024 and 1440 CSS px.

For each combination:
- wait for fonts/layout stability and capture a baseline or final screenshot;
- record page errors, console errors, failed requests and HTTP error responses;
- check document overflow and visible content clipping;
- flag suspicious interactive overlaps and sticky/fixed-layer collisions;
- validate links/fragments, unique IDs and accessible names;
- inspect semantic theme tokens and representative foreground/surface pairs;
- record useful navigation timing/performance signals where feasible.

Geometry heuristics identify candidates, not confirmed defects. Inspect screenshots before making visual claims.

## 4. Bounded agent-repair loop

1. **BASELINE:** run static/browser checks and save a technical report.
2. **PREPARE:** create a sanitized task from findings; include relevant paths but no raw user prompt.
3. **AGENT/WAIT:** launch only an explicitly configured coding agent or wait for an authorized external runner. Use bounded timeouts.
4. **SIGNAL VALIDATION:** require a fresh run/pass-matched signal with success status, central playbook commit SHA, `playbook_updated=true`, `playbook_fetched_back=true`, `target_context_updated=true` and `target_worktree_ready=true`.
5. **REVERIFY:** run post-repair checks only after the signal passes validation and the agent has stopped editing.
6. **REPAIR AGAIN:** use a new pass/signal for another pass; use a small retry cap (default three), then stop on timeout or blocker.
7. **REPORT:** report source checks, screenshots/browser state, agent signal, build, deployment and live verification separately.

See [the signal template](../templates/UI-AUDIT-AGENT-SIGNAL.md). A process exit is not success. Verify that the reported playbook commit is reachable from central main before accepting the signal.

## 5. Efficiency and safety

- Automatically fix only deterministic, unambiguous issues. Leave design judgement and layout decisions to the coding agent.
- Prefer targeted patches; do not rewrite unrelated pages, extraction algorithms, translations or generated assets.
- Avoid repeated full audits while an agent is editing. One baseline and one verification per successful signal are normally sufficient.
- Store screenshots/reports as temporary CI artifacts outside source control by default.
- If browser tools, a signal provider, deployment or live endpoint is unavailable, report that blocker and continue only with checks that actually ran.

## 6. Central VF runner

The VF implementation and usage guide are centralized in [tools/video-frame-extractor](../tools/video-frame-extractor/README.md). Its reusable workflows are in `.github/workflows/reusable-vf-ui-audit.yml` and `.github/workflows/reusable-vf-workflow-monitor.yml`. Project repositories should keep only thin caller workflows when required.
