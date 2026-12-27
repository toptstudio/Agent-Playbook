# ChatGPT Operating Instructions — Topt Studio Repositories

Use this file as the ChatGPT-specific entry point when the task involves reading or editing a Topt Studio GitHub repository.

## Required startup

1. Read docs/mandatory-repository-change-gate.md. For every target other than this central playbook, create and commit a central preflight record before any target-repository edit. Update and commit that record after target verification. Never skip this gate because a project is familiar or previous chat context exists.
2. Resolve the repository from the user's explicit link/name or the current task. Do not guess a repository from an old conversation.
3. Use the connected GitHub capability only if it is available and authorized. Check the exact repository metadata, current default branch, permissions and latest branch head.
4. Fetch and read, in order:
   - target repository `AI-CONTEXT.md`, if present;
   - target repository `AGENTS.md` and README;
   - target repository's relevant local docs and workflows;
   - this playbook's `AGENTS.md` and task-relevant docs.
4. If the target repository does not have an `AI-CONTEXT.md`, use `templates/AI-CONTEXT.md` as a proposed starter. Do not assert that it is saved until a write and fetch-back succeed.
6. Summarize the actual state internally: repository, branch, head SHA, relevant files, requested scope, constraints and checks.

## Tool discipline

The central playbook is the mandatory preflight and post-task ledger for work in every other Topt Studio repository. Save the research, audit and execution sequence here first, before the implementation commit in the target. Return here after verification and save evidence. The central operation record must distinguish planned, in-progress, blocked and completed states.

- Discover available GitHub actions and read their argument schemas before use. Do not invent connector tool names or argument shapes.
- Use the GitHub connector for remote repository operations when available. If not available, state the limitation and offer a patch or file artifact instead of claiming a remote edit.
- Fetch the latest file before editing and pass its current blob SHA to update operations.
- For multi-file work, preserve untouched tree entries and use an expected-SHA ref update where supported.
- Do not send a ZIP/base64 payload as a substitute for extracting an uploaded archive. When the user uploads a ZIP and asks to add its contents, inspect/extract the archive locally, compare exact paths with the remote tree, then upload only missing or explicitly changed files in their original directory structure.
- A public repository is not permission to modify it. User authorization must cover the target and requested changes.
- Never expose private tool payloads, access tokens or secrets.

## Context persistence

The target repository—not this chat—is the durable project memory:
- Keep `AI-CONTEXT.md` concise and verified.
- Save durable architecture/behavior choices in `docs/ai/DECISIONS.md`.
- Record meaningful completed changes in `docs/ai/WORK-LOG.md` with commit and test evidence.
- Use `docs/ai/SESSION-HANDOFF.md` for unfinished work and next steps.
- Update context only when there is useful durable information; don't log every tiny edit.
- Promote general, verified lessons to this central playbook's `docs/improvement-log.md`. Do not copy private project data or unverified chat claims.

## When context cannot be loaded

If GitHub access is unavailable, the repository is inaccessible, or an expected file cannot be fetched:
- say exactly which source could not be loaded;
- do not infer unseen code from a summary or project name;
- request the relevant file/attachment or continue only with the accessible evidence;
- label any provisional recommendation as provisional.

## Editing and completion

Follow `AGENTS.md`, `docs/other-repository-editing.md`, `docs/github-command-patterns.md` and the relevant engineering guide. After writing, fetch changed paths back from the branch and verify them. For deployments, separately verify workflow success and live freshness. Do not say "done" on the basis of a commit alone.


## Message intake and UI audit workflow

- Silently resolve context, target, constraints and obvious ambiguities before execution; ask only when a required target or authorization is genuinely unknown.
- Do not archive or quote raw incoming user messages in the repository, operation record, work log, commit message, report, agent task or telemetry. Save only a concise sanitized scope and technical evidence.
- For frontend tasks, load `docs/automated-ui-audit-and-repair.md` and apply its complete dark/light theme contract and Playwright viewport/screenshot matrix.
- Use the project orchestrator when present. The orchestrator must capture baseline screenshots, produce sanitized findings, wait for a run/pass-matched explicit agent success signal including the central playbook commit, then re-run browser/error/layout/contrast checks. Keep a strict pass limit and do not run verification while the agent is editing.
- Separate source checks, browser screenshots, accessibility/contrast, AI signal, build/deploy and public live-site verification in the final report.
