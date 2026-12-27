# Topt Studio Agent Playbook — AI Context

> Last verified: 2026-12-27 against central `main`. Re-fetch before relying on this index.

## Identity

- Repository: `toptstudio/ToptStudio-Agent-Playbook`
- Branch: `main`
- Purpose: canonical agent instructions, verified project context, safe GitHub editing patterns, reusable tools and release verification.

## Entry points

- Shared instructions: `AGENTS.md`
- ChatGPT/GitHub workflow: `CHATGPT.md`
- Claude: `CLAUDE.md`
- Gemini CLI: `GEMINI.md`
- GitHub Copilot: `.github/copilot-instructions.md`

These files are short adapters, not competing copies of the same manual.

## Core procedures

- `docs/mandatory-repository-change-gate.md`: central preflight and completion record for other repositories.
- `docs/github-command-patterns.md`: current-state reads, authorization, SHA-aware writes and reusable workflows.
- `docs/agent-context-and-learning.md`: project memory, decisions, work logs and learning promotion.
- `docs/ui-and-code-standards.md`: responsive, accessible, maintainable interface and code standards.
- `docs/automated-ui-audit-and-repair.md`: Playwright matrix and bounded agent-repair handshake.
- `docs/workflow-run-monitoring-and-cleanup.md`: failure triage and safe cancellation cleanup.
- `docs/deployment-and-live-verification.md`: exact-commit deployment and cache-busted live verification.
- `docs/improvement-log.md`: verified cross-project lessons.

## Project contexts and tools

- `projects/video-frame-extractor/`: centrally maintained VF project rules and verified architecture context.
- `tools/video-frame-extractor/`: Playwright UI audit and GitHub workflow monitor, tests, requirements and usage guide.
- `scripts/validate_playbook.py`: required-file and Markdown-link validation.
- `scripts/verify_pages.py`: exact-byte Pages verifier for compatible static sites.
- `.github/workflows/`: validation, reusable VF audit/monitor and reusable Pages verification.

## Validation

- `python scripts/validate_playbook.py`
- `python -m py_compile scripts/*.py tools/video-frame-extractor/*.py`
- `cd tools/video-frame-extractor && python -m unittest -v test_ui_audit.py test_workflow_monitor.py`

A central link is not automatically loaded by another agent. Read current central and target files explicitly; current GitHub source always wins over this index.
