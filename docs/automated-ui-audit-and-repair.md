# Browser UI Audit and Repair

Use a real browser engine for meaningful frontend changes. The central VF implementation is preserved as a public archive in backups/tools/video-frame-extractor/; reusable workflows invoke it from that location.

## Audit contract

Cover affected routes, supported themes, relevant interaction states and responsive widths. Default viewport set: 320, 360, 390, 768, 1024 and 1440 CSS px.

Check page/console errors, failed requests, HTTP errors, overflow/clipping, interactive overlaps, links/fragments, unique IDs, accessible names, focus, theme state and representative contrast pairs. Capture screenshots after layout/font stability. The runner applies WCAG text-spacing override values and flags resulting horizontal overflow or clipped text as candidates. Inspect screenshots before calling geometry or text-spacing findings defects. Gradients, opacity, images and pseudo-elements require manual review.

## Finding confidence and disposition

Track confidence separately from severity: a potentially severe issue can still be unverified, and a low-severity issue can be certain. Do not turn a scanner warning, aesthetic preference or unexplained visual difference directly into a code change.

Use these evidence states:

- **Confirmed defect — high confidence:** directly reproducible in the current product, demonstrably violates an applicable standard or intended product contract, or is proven by source plus a deterministic failing test. Fix automatically when the repair is scoped, reversible and within authority.
- **Corroborated — medium/high confidence:** supported by more than one independent signal, such as a browser observation plus source inspection, or a reproducible finding plus an authoritative standard. Reproduce the exact state and check the proposed fix for regressions before changing it.
- **Tentative — low confidence:** a single heuristic warning, unclear screenshot, one device observation, subjective visual discomfort or incomplete context. Do not label it a defect or alter the product yet. Inspect the actual DOM/computed style and source, reproduce at the same route/viewport/theme/input state, then consult current authoritative standards and independent technical or usability research. If evidence remains inconclusive, keep it as an open hypothesis or omit it.
- **Intentional / accepted:** the behavior is supported by current product requirements, architecture, privacy, SEO or operational policy. Record why it is intentional; do not “fix” it to satisfy a generic heuristic.
- **Blocked / requires authorization:** a proposed change would affect privacy, security, monetization, user data, production behavior, external services or another permission boundary. Do not make that change autonomously.
- **Fixed / verified:** the correction is implemented and the same reproduction plus relevant regression checks now pass. A commit or tool success alone is not verification.

Keep severity (impact/urgency), confidence (strength of evidence) and disposition (what to do) as separate fields. A single aggregate accessibility or Lighthouse score must not hide a detailed failing audit; inspect the issue-level evidence and affected node.

For every actionable finding, keep a concise technical record with:
- route and affected state (theme, viewport, input method and interaction state);
- observed behavior and a repeatable reproduction;
- source/code evidence and the applicable standard or research reference;
- confidence and severity, assigned independently;
- disposition: fix, investigate, accept as intentional or block pending authorization;
- exact repair and the post-fix check that passed.

Use current first-party standards and maintained technical documentation for technical claims. Use independent usability research for interaction hypotheses. Visual galleries and competitor interfaces are inspiration, not proof. Never infer a universal rule from a single product or screenshot. When a low-confidence concern materially affects the user, keep investigating with safe checks rather than guessing or silently dismissing it.

## Automated repair eligibility

The runner sends only a fixed allowlist of deterministic checks to the coding agent: route HTTP failure, theme-state/native colour-scheme mismatch, missing required theme tokens, page-level horizontal overflow, duplicate IDs, broken in-page anchors, deterministic theme-switch/persistence/parity failures and a completely identical core light/dark palette. These findings are marked `confidence: high` and `disposition: eligible_for_scoped_repair`.

All other findings remain `confidence: unverified` and `disposition: manual_review`, even when their severity is warning or error. This includes contrast estimates, overlap/clipping candidates, text-spacing override findings, missing accessible-name heuristics, landmark-count warnings, console/page exceptions, third-party failures and browser instrumentation errors. They must be reproduced and inspected before being turned into a repair task. A non-actionable error may still fail the audit; excluding it from automatic repair does not mean accepting it.

## Repair loop

1. Run a baseline audit and preserve sanitized technical findings.
2. Give the configured agent only a minimized technical brief, affected paths and validated findings; never persist raw user prompts/media or private form values.
3. Require a schema-v2, run/pass-matched signal from templates/UI-AUDIT-AGENT-SIGNAL.md. It must confirm that the shared playbook and target context were reviewed, the external-repository change gate was completed, and the target worktree is ready. The playbook may remain unchanged when no generalizable lesson passes its promotion gate.
4. Verify that the reported central playbook commit is reachable from the current default branch (currently AI). Wait until the agent has stopped editing, then rerun browser checks and inspect screenshots.
5. Use a small retry cap (default three). Stop when no actionable finding changes, a previous finding state repeats, the agent times out or the remaining work is unresolved.

A process exit is not success. A signal from another run/pass or an older schema is invalid. Do not run post-repair verification against a worktree still being edited. Resolved findings are matched by identity, not by subtracting aggregate counts.

## Privacy and reporting

Redact URL userinfo, query/fragment data and credentials from diagnostics. Do not capture private media or personal values. Keep reports/screenshots as temporary CI artifacts. Report static checks, browser state, agent signal, build, deployment and live verification separately; mention unavailable tools as blockers.
