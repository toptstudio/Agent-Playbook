# Agent Playbook — Shared Context Map

This is an index, not a second policy manual. On first adoption follow [First-Session Onboarding](docs/first-session-onboarding-and-repository-adoption.md). On later tasks, read root `AGENTS.md`, the target project's own instructions/context and only the relevant procedure.

## Canonical operating procedures

- First adoption: docs/first-session-onboarding-and-repository-adoption.md
- User intent and clarification: docs/command-understanding-and-clarification.md
- Authority, execution and verification: docs/command-execution-and-verification.md
- Context, identity, provenance, backups and shared-learning promotion: docs/agent-context-and-learning.md
- Delegated autonomy: docs/agent-autonomy-and-self-improvement.md
- GitHub reads/writes and safe commits: docs/github-command-patterns.md
- External repository change gate: docs/mandatory-repository-change-gate.md
- UI/code standards: docs/ui-and-code-standards.md
- Design research and reusable principles: docs/design-research-and-knowledge.md and docs/design-knowledge-base.md
- Browser audit and repair: docs/automated-ui-audit-and-repair.md
- Actions monitoring/cleanup: docs/workflow-run-monitoring-and-cleanup.md
- Deployment/live verification: docs/deployment-and-live-verification.md

## Provider adapters

- ChatGPT/GitHub: CHATGPT.md
- Claude Code: CLAUDE.md
- Gemini CLI: GEMINI.md
- GitHub Copilot: .github/copilot-instructions.md

Adapters are short entry pointers, not competing rule copies. Actual discovery and instruction loading vary by harness.

## Resources and validation

- `projects/`: project-sidecar boundary index; project facts belong in the verified target repository.
- `backups/`: public archive/policy area; never private storage.
- `templates/`: target-repository sidecars, durable decisions, temporary handoffs/preflight records and UI-audit signals.
- `backups/tools/video-frame-extractor/`: historical VF browser audit, diagnostics, workflow monitor and tests.
- `scripts/` and `.github/workflows/`: validation and deployment/workflow checks.

Run from the repository root:

- `python scripts/validate_playbook.py`
- `python -m py_compile scripts/*.py backups/tools/video-frame-extractor/*.py`
- `python -m unittest discover -s scripts -p 'test_*.py' -v`
- `python -m unittest discover -s backups/tools/video-frame-extractor -p 'test_*.py' -v`

Repository: `toptstudio/Agent-Playbook`. Default branch: `AI`. Re-fetch metadata and source before relying on this map.
