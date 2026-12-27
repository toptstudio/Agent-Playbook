# Topt Studio Agent Playbook

Shared operating rules, reusable engineering procedures and tools for authorized Topt Studio repository work.

## Start here

1. Read AGENTS.md and the target repository's own agent instructions/context.
2. Interpret the request with docs/command-understanding-and-clarification.md.
3. Fetch current metadata and source for the exact target; identify the scope and preserve constraints.
4. For external Topt Studio repository writes, complete the mandatory change gate before the first target write.
5. Load only the relevant procedure from AI-CONTEXT.md.
6. Execute and verify authorized work with docs/command-execution-and-verification.md.
7. Make focused changes, validate, commit safely and fetch saved files back.

## Canonical procedures

- Autonomous authority and self-improvement: docs/agent-autonomy-and-self-improvement.md
- Command understanding and clarification: docs/command-understanding-and-clarification.md
- Command execution and verification: docs/command-execution-and-verification.md
- Project context and durable decisions: docs/agent-context-and-learning.md
- Repository change gate: docs/mandatory-repository-change-gate.md
- GitHub execution: docs/github-command-patterns.md
- UI/code standards: docs/ui-and-code-standards.md
- Design research and persistent knowledge: docs/design-research-and-knowledge.md
- Design knowledge library: docs/design-knowledge-base.md
- Browser audit and repair: docs/automated-ui-audit-and-repair.md
- Workflow monitoring and cleanup: docs/workflow-run-monitoring-and-cleanup.md
- Deployment and live verification: docs/deployment-and-live-verification.md
- Reusable lessons: docs/improvement-log.md

## Shared resources

- projects/video-frame-extractor/: verified VF constraints and context.
- tools/video-frame-extractor/: browser audit, workflow monitor and tests.
- templates/: concise project context and handoff formats.
- scripts/: playbook validation and exact-deployment verification.
- .github/workflows/: validation and reusable workflows.

This playbook guides authorized work; it does not grant access or permissions. Never force-push, overwrite concurrent changes, or claim verification that did not run.
