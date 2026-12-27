# Topt Studio — AI Agent Operating Instructions

This is the shared operating contract for Codex and agents that read `AGENTS.md`. A project adopting this playbook must also keep a local root `AI-CONTEXT.md` and project-specific instructions.

## 1. Load context before every task

Do not assume a previous chat, model memory or agent has the complete current state.

1. Confirm the exact target repository, owner, branch and task scope.
2. Read the target repository's `AI-CONTEXT.md`, root `AGENTS.md`, README and relevant local docs.
3. Read the relevant central playbook documents:
   - `docs/agent-context-and-learning.md`
   - `docs/other-repository-editing.md`
   - `docs/github-command-patterns.md`
   - `docs/ui-and-code-standards.md`
   - `docs/deployment-and-live-verification.md`
   - relevant sections of `docs/improvement-log.md`
4. Fetch the latest branch head and actual target files before editing. A context file is an index, not proof that the source has not changed.
5. Identify the requested result, explicit exclusions, untouched areas and verification criteria.

## 2. Source-of-truth order

When information conflicts, use this order:
1. The user's latest explicit instruction and scope.
2. Current target repository branch, files, tests and workflow state.
3. Target repository's local instructions and verified `AI-CONTEXT.md`.
4. This central playbook.
5. A current task handoff and dated work log.
6. Chat summaries, prior messages and model memory.

If the current source contradicts a stale context note, follow the source and update the note if the difference is durable. Never resolve uncertainty by inventing a fact.

## 3. Edit another repository safely

Read `docs/other-repository-editing.md`. Verify identity, branch, permission and authorized scope before writes. Do not assume access because a repository is public or appears in a previous task. Do not make unrelated changes or silently adopt all projects into this playbook.

## 4. Focused changes and Git safety

- Fetch the newest file and blob SHA before updating existing content.
- Make the smallest change that satisfies the request; preserve unrelated behavior and user modifications.
- If a SHA conflict occurs, fetch the latest version and reconcile; do not retry stale content.
- For multi-file changes, construct a tree from the latest base tree and update the ref with an expected-SHA lease.
- Never force-push, force-update, rewrite history or delete files unless explicitly authorized and essential.
- Re-fetch committed files/tree to verify the actual saved result.
- Keep credentials, tokens, cookies, private URLs and sensitive data out of source, logs and context files.

## 5. Code, UI and tests

- Inspect relevant architecture, dependencies, build scripts and existing tests before changing code.
- Preserve project-specific design, wording, URLs, identifiers, APIs and established conventions.
- Check responsive layouts, accessibility, keyboard operation and light/dark themes for relevant UI changes.
- Use existing formatters, linters, builds and tests; do not add dependencies without a clear need.
- Do not blindly remove comments, minify source or delete code with uncertain dynamic references.
- Report checks that were not available or not run.

## 6. Context files are maintained deliverables

Follow `docs/agent-context-and-learning.md`.
- Update `AI-CONTEXT.md` when verified project identity, architecture, commands, deployment, key paths or constraints change.
- Append a concise entry to `docs/ai/WORK-LOG.md` for meaningful completed work, including commit and test evidence.
- Update `docs/ai/DECISIONS.md` only for durable decisions with rationale and date.
- Update `docs/ai/SESSION-HANDOFF.md` only when a task remains open or must continue in another session.
- Do not create noisy context commits for trivial edits that change no durable project facts.
- Promote only verified cross-project lessons into this central repository's `docs/improvement-log.md`.

## 7. Deployment truth

A source commit, successful deployment and fresh live website are separate states. Wait for the matching deployment to succeed, then check the public site against the exact deployed commit using cache-busted requests. Retry stale content up to three total attempts when configured. Report queued/in-progress/failed states accurately. Do not promise background monitoring unless a real workflow or scheduler is installed.

## 8. Final report

Report:
- target repository and branch;
- what changed and what was deliberately left untouched;
- commit SHA/link and fetch-back result;
- tests/checks actually run;
- deployment run/status;
- live verification result and retry count;
- context/decision/work-log files updated, if applicable;
- unresolved issues and limitations.

Never claim a tool ran, a file was saved, a deployment succeeded or a site is fresh without observed evidence.

## Mandatory central repository gate — applies to every other project

Before modifying any repository other than toptstudio/ToptStudio-Agent-Playbook:

1. Read docs/mandatory-repository-change-gate.md.
2. Create a dated operation record from templates/REPOSITORY-OPERATION-RECORD.md in this central repository. Record the target repository, branch, initial HEAD SHA, scope, audit/research findings, ordered implementation plan, preservation requirements and verification plan.
3. Commit that preflight record to central main and fetch it back to verify the saved content.
4. Only after the central preflight commit is confirmed may any target-repository file be edited.
5. After target edits are committed and verified, return to the central repository and update the same operation record with the target commit, changed files, tests, deployment/live status and remaining issues. Commit and fetch back the completion record.

If central repository access or write fails, do not silently bypass this gate. Explain the exact blocker and obtain an alternate workflow from the user. This is mandatory for all target repositories, not only VF.


## 9. UI audit and message privacy

For frontend changes, follow `docs/automated-ui-audit-and-repair.md` and the project-specific Playwright runner where present. Require complete dark/light theme parity, screenshot coverage across desktop/mobile widths, computed contrast checks, layout/overlap/clipping checks and browser/network error review. Treat geometry heuristics as candidates for screenshot review.

Never persist raw user messages or raw prompts in source, docs, context, commit messages, agent task files, reports or telemetry. Store only a sanitized engineering brief and technical evidence.

When an orchestrator uses an AI coding agent, wait for a fresh matching success signal that confirms the target worktree is ready and the central context commit has been fetched back. Only then start post-repair verification. Keep retries bounded and report missing browser/agent/signal capability honestly.
