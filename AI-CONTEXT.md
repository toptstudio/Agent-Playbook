# Playbook Context Map

Purpose: locate canonical rules, procedures, tools and project facts. On first adoption or when no valid onboarding record exists, follow docs/first-session-onboarding-and-repository-adoption.md and read the complete rule set; after that, load only what the task needs.

## First-session onboarding
- docs/first-session-onboarding-and-repository-adoption.md: complete initial read-through, understanding check, destination-project selection, GitHub connection and context backup/adoption rules.

## Entry points
- AGENTS.md: shared authority, precedence, safety and quality contract.
- CHATGPT.md: ChatGPT/GitHub execution adapter.
- CLAUDE.md, GEMINI.md, .github/copilot-instructions.md: short agent pointers.

## Core procedures
- docs/agent-autonomy-and-self-improvement.md: delegated scope and playbook learning.
- docs/command-understanding-and-clarification.md: interpret imperfect wording, preserve intent and decide whether clarification is material.
- docs/command-execution-and-verification.md: authority, capability discovery, execution, failure recovery, independent verification and closeout.
- docs/agent-context-and-learning.md: project context and durable decisions.
- docs/mandatory-repository-change-gate.md: preflight before external Topt Studio repository writes.
- docs/github-command-patterns.md: GitHub reads, SHA-safe writes, commits and fetch-back.
- docs/ui-and-code-standards.md: implementation, accessibility and performance.
- docs/design-research-and-knowledge.md and docs/design-knowledge-base.md: research and durable UX learning.
- docs/automated-ui-audit-and-repair.md: browser audit and repair contract.
- docs/workflow-run-monitoring-and-cleanup.md: Actions state and cancellation safety.
- docs/deployment-and-live-verification.md: exact-commit Pages checks.
- docs/improvement-log.md: concise, reusable engineering lessons.

## Resources
- projects/video-frame-extractor/: VF constraints and project facts.
- tools/video-frame-extractor/: UI audit, workflow monitor, dependencies and tests.
- scripts/validate_playbook.py: required-file, Markdown-link and workflow pin checks.
- scripts/verify_pages.py: exact-byte static-site verifier.
- .github/workflows/: playbook validation and reusable workflows.

## Validation commands
    python scripts/validate_playbook.py
    python -m py_compile scripts/*.py tools/video-frame-extractor/*.py
    python -m unittest discover -s scripts -p 'test_*.py' -v
    python -m unittest discover -s tools/video-frame-extractor -p 'test_*.py' -v

A remote playbook URL is not automatically loaded by an agent. Fetch current target instructions and the relevant central procedures explicitly.
