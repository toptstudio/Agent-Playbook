# Topt Studio Agent Playbook — Context Map

Purpose: canonical agent rules, project-specific context, reusable tools and release verification for Topt Studio repositories.

## Entry points

- AGENTS.md: shared operating contract and standing autonomous-improvement authority.
- CHATGPT.md: ChatGPT/GitHub workflow.
- CLAUDE.md, GEMINI.md, .github/copilot-instructions.md: short agent adapters.

## Core procedures

- docs/mandatory-repository-change-gate.md: temporary preflight before external repository writes.
- docs/agent-autonomy-and-self-improvement.md: delegated autonomy, safe repository optimization and AI-led playbook updates.
- docs/design-research-and-knowledge.md: trusted UI/UX research, learning from user feedback, validation and persistence rules.
- docs/design-knowledge-base.md: reusable human-centred design and visual-craft principles.
- docs/github-command-patterns.md: safe GitHub reads/writes, SHA-aware commits and fetch-back.
- docs/agent-context-and-learning.md: concise context and durable decisions.
- docs/ui-and-code-standards.md: frontend, accessibility, deduplication and production optimization.
- docs/automated-ui-audit-and-repair.md: browser screenshots and bounded agent repair.
- docs/workflow-run-monitoring-and-cleanup.md: failure triage and safe cancellation cleanup.
- docs/deployment-and-live-verification.md: exact-commit deployment and live-site checks.
- docs/improvement-log.md: short reusable engineering lessons.

## Central project resources

- projects/video-frame-extractor/: VF-specific constraints and context.
- tools/video-frame-extractor/: UI audit, workflow monitor, tests, requirements and commands.
- scripts/validate_playbook.py: playbook structure and Markdown-link check.
- scripts/verify_pages.py: reusable exact-byte verifier for compatible static sites.
- .github/workflows/: playbook validation, reusable VF tools and Pages verification.

## Commands

    python scripts/validate_playbook.py
    python -m py_compile scripts/*.py tools/video-frame-extractor/*.py
    cd tools/video-frame-extractor
    python -m unittest -v test_ui_audit.py test_workflow_monitor.py

A central URL is not automatically loaded into an agent. Fetch current target source and the relevant playbook files explicitly.
