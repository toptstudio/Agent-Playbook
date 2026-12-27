# Browser UI Audit and Repair

Use a real browser engine for meaningful frontend changes. The central VF implementation is in tools/video-frame-extractor/; workflows are thin reusable callers.

## Audit contract

Cover affected routes, supported themes, relevant interaction states and responsive widths. Default viewport set: 320, 360, 390, 768, 1024 and 1440 CSS px.

Check page/console errors, failed requests, HTTP errors, overflow/clipping, interactive overlaps, links/fragments, unique IDs, accessible names, focus, theme state and representative contrast pairs. Capture screenshots after layout/font stability. The runner applies WCAG text-spacing override values and flags resulting horizontal overflow or clipped text as candidates. Inspect screenshots before calling geometry or text-spacing findings defects. Gradients, opacity, images and pseudo-elements require manual review.

## Repair loop

1. Run a baseline audit and preserve sanitized technical findings.
2. Give the configured agent only a minimized technical brief, affected paths and validated findings; never persist raw user prompts/media or private form values.
3. Require a new run/pass-matched success signal from templates/UI-AUDIT-AGENT-SIGNAL.md. Verify all required flags and that the reported central playbook commit is reachable from main.
4. Wait until the agent has stopped editing. Then rerun browser checks and inspect screenshots.
5. Use a small retry cap (default three); stop on timeout or unresolved failure.

A process exit is not success. A signal from another run/pass is invalid. Do not run post-repair verification against a worktree still being edited.

## Privacy and reporting

Redact URL userinfo, query/fragment data and credentials from diagnostics. Do not capture private media or personal values. Keep reports/screenshots as temporary CI artifacts. Report static checks, browser state, agent signal, build, deployment and live verification separately; mention unavailable tools as blockers.
