# BRANCH TO AI — Shared Context Map

This file is an index, not a second policy manual. On first adoption follow docs/first-session-onboarding-and-repository-adoption.md. On later tasks, read the root AGENTS.md, the target project's instructions/context and only the relevant procedure.

## Canonical operating procedures

- First adoption: docs/first-session-onboarding-and-repository-adoption.md
- Command intent and clarification: docs/command-understanding-and-clarification.md
- Authority, execution and verification: docs/command-execution-and-verification.md
- Context, memory, provenance, backups and shared-learning promotion: docs/agent-context-and-learning.md
- Scoped autonomy: docs/agent-autonomy-and-self-improvement.md
- GitHub reads/writes and safe commits: docs/github-command-patterns.md
- External repository change gate: docs/mandatory-repository-change-gate.md
- UI/code engineering: docs/ui-and-code-standards.md
- Design research and reusable design principles: docs/design-research-and-knowledge.md and docs/design-knowledge-base.md
- Browser audit and repair: docs/automated-ui-audit-and-repair.md
- GitHub Actions monitoring/cleanup: docs/workflow-run-monitoring-and-cleanup.md
- Deployment and fresh live verification: docs/deployment-and-live-verification.md

## Provider adapters

- ChatGPT/GitHub: CHATGPT.md
- Claude Code: CLAUDE.md
- Gemini CLI: GEMINI.md
- GitHub Copilot: .github/copilot-instructions.md

Adapters are short entry pointers, not competing rule copies. Actual file discovery and instruction loading vary by harness.

## Resources

- projects/: index for project-context boundaries; project facts belong in the verified target repository.
- backups/: public backup policy/templates and explicitly archived VF tool/context trees; never store private user backup payloads.
- templates/: project context, durable decisions, temporary handoffs, repository preflight and UI audit signals.
- backups/tools/video-frame-extractor/: public archived VF browser audit, diagnostics, workflow monitor and tests.
- scripts/: playbook validation and exact Pages verifier.
- .github/workflows/: validation, reusable VF audit/monitor and live Pages verifier.

## Validation

- python scripts/validate_playbook.py
- python -m py_compile scripts/*.py backups/tools/video-frame-extractor/*.py
- python -m unittest discover -s scripts -p 'test_*.py' -v
- python -m unittest discover -s backups/tools/video-frame-extractor -p 'test_*.py' -v

Repository: toptstudio/Agent-Playbook. Default branch: AI. Re-fetch metadata and source before relying on this map.
