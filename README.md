# Topt Studio Agent Playbook

Reusable operating rules, engineering procedures and context templates for GitHub-connected AI agents.

## Start here

- For a first-time adoption or a fresh agent environment without a verified onboarding record, complete the [First-Session Onboarding and Repository Adoption](docs/first-session-onboarding-and-repository-adoption.md) procedure in full before project work.
- After onboarding, read the target repository's own instructions and verified context, interpret the request with docs/command-understanding-and-clarification.md, and load only the task-relevant procedures from AI-CONTEXT.md.
- Fetch current metadata and source for the exact target; identify the scope and preserve constraints.
- For external Topt Studio repository writes, complete the mandatory change gate before the first target write.
- Execute and verify authorized work with docs/command-execution-and-verification.md.
- Make focused changes, validate, commit safely and fetch saved files back.

## Use it in your own AI workspace

**Short description:** A portable operating playbook for GitHub-connected AI agents, with safe repository workflows, project-context continuity, engineering standards and independent verification.

1. Fork this repository into your GitHub account, or copy/adapt its entry points into an existing project repository.
2. Connect the GitHub app/plugin available in your AI workspace and authorize the intended repository. Check whether it is read-only or supports writes: ChatGPT's standard GitHub app is read-only, while pushing edits requires Codex or another explicitly write-enabled integration.
3. Ask the agent to complete the first-session onboarding procedure. It reads the full rule set before asking which project repository and project name should receive isolated context.

The playbook does not install the GitHub integration, create a fork automatically, guarantee support on every free-tier model/account, or unlock paid features. Connector access and write capabilities vary by plan, model, workspace, product surface and granted permissions.

## Canonical procedures

- First-session onboarding and repository adoption: docs/first-session-onboarding-and-repository-adoption.md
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
