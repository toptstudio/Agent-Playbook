# Topt Studio AI Agent Playbook

Canonical shared operating rules for authorized work across Topt Studio repositories. Keep reusable guidance here and project-specific facts in the relevant project context.

## Start every task

1. Resolve the exact repository, branch, requested result and exclusions from the latest user instruction.
2. Fetch the current remote branch head and inspect relevant files, callers, workflows and tests. Context is an index, not proof of freshness.
3. Read the target's agent entry point and project context. Context may be local or, when explicitly centralized, under `projects/<slug>/`.
4. Read only the central procedures relevant to the task: mandatory change gate, GitHub execution, context lifecycle, UI/code standards, and the relevant audit, deployment or workflow guide.
5. Follow current user scope and source over stale notes or memory.

## Source of truth

Latest user instruction → current target branch/source → verified project context and local instructions → this playbook → active operation record/handoff → chat summaries and memory.

## Editing other repositories

Before any write outside this central repository, complete [the mandatory change gate](docs/mandatory-repository-change-gate.md). Confirm identity, exact branch, permission and authorization. Make the smallest coherent change, protect concurrent updates with current SHAs, run relevant checks, commit and fetch the saved paths back.

## Code and interface quality

Preserve product behavior, architecture, accessibility and working flows. Inspect references and dependencies before editing. Use existing project tools; avoid unnecessary dependencies, placeholder assets, broad rewrites and in-place source minification. For frontend work, follow [UI and code standards](docs/ui-and-code-standards.md) and the [browser audit protocol](docs/automated-ui-audit-and-repair.md).

## Durable context

Keep project context concise and verified. Record durable decisions only when they should persist, meaningful completed work with commit/test evidence, and handoffs only while work remains open. Promote only verified reusable lessons to `docs/improvement-log.md`. Do not duplicate full central manuals into each product repository.

## Privacy and reporting

Never persist raw user messages, prompts, secrets, tokens, cookies, private URLs or personal data in source, commits, context, logs, reports or artifacts. Keep only sanitized technical scope and evidence. Report commits, fetch-back, tests, workflow/deployment and live-site verification separately. Never claim an unobserved result.
