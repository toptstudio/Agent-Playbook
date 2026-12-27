# BRANCH TO AI

A portable operating core for GitHub-connected AI agents: safe execution, context governance, project isolation, reusable engineering workflows and evidence-based improvement.

## Start here

- First adoption or no verified onboarding record: complete the full [First-Session Onboarding](docs/first-session-onboarding-and-repository-adoption.md) before project work.
- Every task: follow [AGENTS.md](AGENTS.md), the target repository's own instructions and verified project context.
- For the task, load only the relevant canonical procedures from [AI-CONTEXT.md](AI-CONTEXT.md).
- Make focused, authorized changes; verify saved files, tests, browser output and deployment separately.

## Knowledge architecture

| Layer | What belongs there | Location |
|---|---|---|
| Shared core | Generic, evidence-backed rules and reusable tools | This repository |
| Project context | Verified constraints and decisions for one identified product | That project's repository |
| User preferences | Private cross-project preferences | User-level memory/instructions supported by the selected AI platform |
| Private backup | User-approved project context snapshots | A separate verified private repository or secure storage |
| Temporary session | Unfinished task state only | Active conversation or temporary handoff |

The public backups/ folder contains backup policy/templates and the intentionally preserved public Video Frame Extractor archive. It is not private backup storage; never commit personal or private backup payloads here. Never commit actual personal context or private backups here. Read [Context, Memory, Backups and Shared Knowledge Governance](docs/agent-context-and-learning.md) before importing or backing up project context.

## Adoption

1. Fork this repository or adapt its short entry points to a project repository.
2. Connect the GitHub integration supported by the chosen AI workspace and verify its actual read/write capabilities.
3. Complete first-session onboarding, identify the exact project repository and project name, verify authorization, and create project-specific context only in the correct scope.

The upstream playbook is public, and GitHub public forks remain public. Never put personal preferences, private project context or backup payloads into a fork of this repository; use a separate private destination for user-specific information. The playbook is portable guidance. It does not install connectors, create forks, grant repository access, unlock plan features or retrain model weights. Each agent must explicitly load/adopt the public core; personal memory is never distributed through it.

## Canonical procedures

- [First-session onboarding](docs/first-session-onboarding-and-repository-adoption.md)
- [Command understanding](docs/command-understanding-and-clarification.md)
- [Command execution and verification](docs/command-execution-and-verification.md)
- [Context, memory and backup governance](docs/agent-context-and-learning.md)
- [Autonomy and shared improvement](docs/agent-autonomy-and-self-improvement.md)
- [GitHub execution patterns](docs/github-command-patterns.md)
- [Repository change gate](docs/mandatory-repository-change-gate.md)
- [UI and code standards](docs/ui-and-code-standards.md)
- [Design research and knowledge](docs/design-research-and-knowledge.md) and [design principles](docs/design-knowledge-base.md)
- [Browser UI audit](docs/automated-ui-audit-and-repair.md)
- [Workflow monitoring](docs/workflow-run-monitoring-and-cleanup.md)
- [Deployment verification](docs/deployment-and-live-verification.md)

## Repository resources

- projects/: index for project-context boundaries; project facts belong in the verified target repository.
- backups/: public backup policy/templates and explicitly archived Video Frame Extractor assets; never private storage.
- templates/: minimal project, decision, handoff and audit-signal templates.
- VF tools archive: backups/tools/video-frame-extractor/ preserves the browser diagnostics, workflow monitor and tests.
- scripts/ and .github/workflows/: validation and verification automation.

The GitHub repository slug remains Agent-Playbook; its default branch is AI. Never force-push, overwrite unseen work, or claim verification that did not run.
