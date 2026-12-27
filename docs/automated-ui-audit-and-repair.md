# Automated UI Audit, Repair and Verification

This is the standard workflow for browser-facing Topt Studio projects. Prefer an existing project audit runner when it satisfies this contract; do not add a second framework unnecessarily.

## 1. Intake and privacy

- Convert the incoming request into a short internal task brief: target, expected behavior, constraints, exclusions and verification.
- Resolve obvious ambiguity from the repository and conversation context before asking a question. Ask only when an essential target or permission cannot be established.
- Never copy raw incoming user messages into source files, context notes, commits, workflow logs, telemetry, audit reports, agent prompts or screenshots.
- Persist only sanitized task scope, technical findings, changed paths, commit identifiers and test evidence. Redact URL query strings and fragments from diagnostics. Never capture user-selected media or personal form values.
- Do not turn the task brief into a raw chat transcript.

## 2. Theme contract

Every user-facing site or app must offer at least two complete modes: **dark** and **light**.

A complete theme includes all semantic roles, not just page and body colors:

- page/canvas background;
- primary and elevated surfaces;
- primary, secondary and muted text;
- divider/border;
- primary/secondary accent and text on accent;
- interactive hover/pressed/disabled states;
- input, selection, overlay and focus colors;
- status colors (success, warning, error, information);
- icons, charts and non-text controls.

Rules:
1. Define semantic custom-property tokens in one authoritative theme layer.
2. Both modes must supply every required token and all interactive states.
3. Switch modes without changing content, navigation, selection, progress, form values or tool behavior.
4. Persist the user's explicit choice where appropriate; otherwise follow system preference and allow an override.
5. Keep `color-scheme`, native controls and browser chrome aligned with the selected mode.
6. Avoid literal color values in components when a semantic token is appropriate. Keep intentional brand/illustration colors documented and scoped.
7. Check actual foreground/background pairs in both modes. Target WCAG 2.2 AA: 4.5:1 for normal text and 3:1 for large text; review non-text contrast and focus separately.
8. Gradients, images, opacity, pseudo-elements and overlays require visual/manual review; computed-color scripts alone are not proof.

Do not auto-replace colors globally based only on text search. A dark illustration, brand mark or status badge may intentionally use a separate palette.

## 3. Browser audit matrix

Use Playwright or an equivalent real browser automation engine. Cover all affected routes and relevant user states.

Recommended default widths:
- 320, 360, 390 CSS px (compact and standard mobile);
- 768 CSS px (tablet);
- 1024 CSS px (small desktop);
- 1440 CSS px (desktop).

For each route, viewport and theme:
- load the page and wait for fonts and layout stability;
- capture a baseline or after-fix screenshot;
- record page errors, console errors, failed requests and HTTP error responses;
- check document-level horizontal overflow;
- inspect key content and interactive elements for off-viewport/clipped geometry;
- detect suspicious overlaps among independent interactive controls and sticky/fixed UI;
- validate links/fragments, unique IDs and accessible names;
- inspect theme tokens and representative computed foreground/background contrast;
- record navigation timing and supported Web Vitals signals where feasible.

Do not report precise visual defects from geometry heuristics alone. Flag candidate overlaps for screenshot/manual review, and distinguish automated findings from human-confirmed defects.

## 4. AI-assisted repair loop

The Python orchestrator should implement a bounded state machine:

1. **BASELINE** — run source/browser checks and capture baseline screenshots/report.
2. **PREPARE** — generate a sanitized agent task with the technical findings and relevant paths. It must not include the user's raw message.
3. **AGENT** — launch a configured AI coding agent or wait for an external agent.
4. **WAIT** — pause with a timeout and poll for a run-specific signal. Do not run post-fix checks while the agent is still editing or while the playbook/context update is pending.
5. **SIGNAL VALIDATION** — accept only a schema-valid signal with the exact run ID/pass ID, explicit success status, `playbook_updated=true`, a verified central playbook commit SHA, `target_context_updated=true` and `target_worktree_ready=true`.
6. **REVERIFY** — repeat source, browser, theme, responsive, error and screenshot checks.
7. **REPAIR AGAIN** — if actionable issues remain, prepare a new pass and wait for a new matching signal. Keep a small default limit (for example, three passes) and stop on timeout or a hard blocker.
8. **REPORT** — give separate status for source checks, screenshots/browser checks, AI signal, build, deployment and public live verification.

Never accept an old signal, a signal from another run, a nonzero agent exit, or a signal that claims success without a central commit reference. A process ending is not itself a success signal.

### Signal contract

Use the schema described in `templates/UI-AUDIT-AGENT-SIGNAL.md`. The playbook commit must be a full Git SHA fetched back from central `main`; the orchestrator must verify it exists or receive a trusted verification result before accepting the signal. The target may be a ready worktree or a target commit, but it must be explicit.

The run-specific signal must explicitly contain `playbook_fetched_back: true` in addition to `playbook_updated: true`; the runner verifies that the reported commit is an ancestor of central `main` before it begins post-repair checks.

The agent must:
- read central and target context;
- make the smallest coherent fix, preserving working behavior;
- update target project context when the change establishes durable conventions;
- update the central playbook operation record/improvement log when reusable rules or completed evidence change;
- fetch back central updates before signaling success;
- not write raw user instructions to any file or commit;
- report only actual changed paths and tests.

## 5. Repair safety and efficiency

- Automatically fix only deterministic issues with a clear one-to-one correction (for example, a missing local asset path or a broken selector whose intended target is unambiguous).
- Let the coding agent handle design judgement, color choices, spacing, component structure and regressions.
- Prefer targeted patches; do not rewrite unrelated pages, application algorithms, language files or generated assets.
- Deduplicate repeated fixes and inspect cascade/specificity before changing CSS.
- Use a per-run temporary output directory by default. Screenshots and reports are build artifacts, not committed files, unless explicitly chosen as stable visual baselines.
- Do not retain screenshots containing private/user-provided content. Use blank/fixture states.
- Avoid repeated full audits while an agent is editing. One baseline, one verification per successful signal and a strict retry cap are enough.
- If browser tooling, agent runner, signal, deployment or live endpoint is unavailable, report the precise blocker and continue only with checks that genuinely ran.

## 6. Command convention

A project should document its simplest invocation, for example:

```bash
python -m pip install -r requirements-ui-audit.txt
python -m playwright install chromium
python scripts/ui_audit.py --base-url http://127.0.0.1:4173 --paths / /privacy.html /app.html
```

For AI-assisted mode, configure a supported coding-agent executable and signal directory explicitly. The runner must use argument arrays (not shell interpolation), bounded timeouts and a unique run ID. See the project script's `--help` for exact options.

## 7. Completion criteria

A UI audit is **verified** only when:
- both dark and light mode pass required token/state checks;
- all configured route/viewport combinations were exercised;
- screenshots were produced for baseline and final runs;
- no unaccepted high-severity browser errors, broken local assets or horizontal overflow remain;
- contrast and layout candidate findings are resolved or explicitly waived with rationale;
- source checks and the relevant build pass;
- the matching agent signal is validated when repair mode was requested;
- deployment/live checks are reported separately and are not inferred from source/build success.

Automated scans are not formal WCAG certification. Always label anything requiring human visual inspection as pending review.
