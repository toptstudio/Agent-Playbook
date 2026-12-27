# AI Context — Topt Studio Agent Playbook

> Last verified: 2026-12-27 against branch main after central repository gate and UI research additions. Re-fetch before relying on this snapshot.

## Identity

- Repository: `toptstudio/ToptStudio-Agent-Playbook`
- Default branch: `main`
- Purpose: shared operating rules, durable context conventions, GitHub editing patterns and deployment verification for Topt Studio repositories.
- Public repository: yes.
- This file is a project map; current GitHub source always wins over this snapshot.

## Entry points

- ChatGPT: `CHATGPT.md`
- Codex / AGENTS-compatible agents: `AGENTS.md`
- Claude Code: `CLAUDE.md`
- Gemini CLI: `GEMINI.md`
- GitHub Copilot: `.github/copilot-instructions.md`

## Structure

- `docs/`: operating procedures, ChatGPT/Codex compatibility, mandatory cross-repository gate, research-based frontend engineering, UI audit/repair, workflow-run monitoring, context lifecycle, safe editing and improvement log.
- `docs/operations/`: dated preflight and completion records for work in other Topt Studio repositories.
- `templates/`: per-project context, local agent rules, session handoff, decisions, work-log, adoption and central operation-record templates.
- `scripts/verify_pages.py`: reusable exact-byte static Pages verifier; not suitable unchanged for build systems that transform output.
- `docs/automated-ui-audit-and-repair.md`: two-theme, Playwright screenshot, signal-gated AI repair and verification contract.
- `templates/UI-AUDIT-AGENT-SIGNAL.md`: run-specific JSON success-signal requirements.
- `docs/workflow-run-monitoring-and-cleanup.md`: failure-log triage and safe, deployment-gated cleanup of superseded cancellations.
- `docs/workflow-run-monitoring-and-cleanup.md`: failure-log review, workflow state guards and capped stale-cancellation cleanup.
- `scripts/validate_playbook.py`: dependency-free check for required files and local Markdown links.
- `.github/workflows/verify-pages-live.yml`: reusable `workflow_call` verifier.
- `.github/workflows/playbook-validation.yml`: playbook structure and link checks.

## Working conventions

- Load the target project's own AI-CONTEXT.md and local AGENTS.md first.
- Verify current branch/HEAD and source files on every task.
- Use current blob SHAs, protect concurrent changes and fetch committed files back.
- Keep project-specific memory in that project's repository.
- Promote only validated reusable lessons into docs/improvement-log.md.
- Distinguish commits, deployments and live verification.

## Validation

- `python scripts/validate_playbook.py`
- `python -m py_compile scripts/validate_playbook.py scripts/verify_pages.py`

## Known limitation

A link to this repository does not automatically load its contents into another AI agent. Each project must adopt a local instruction pointer/snapshot, and the assistant must fetch/read the documents during the task.
