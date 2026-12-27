# Agent Playbook

Agent Playbook is the shared operating core for GitHub-connected AI agents. It provides reusable rules for understanding requests, authorized execution, isolated project context, evidence-based engineering, independent verification and scoped improvement.

## Start here

- First adoption or no valid onboarding record: complete [First-Session Onboarding](docs/first-session-onboarding-and-repository-adoption.md).
- Every task: follow [AGENTS.md](AGENTS.md), the target repository's own instructions and its verified project context.
- Use [AI-CONTEXT.md](AI-CONTEXT.md) as the procedure index. The linked policy documents are canonical; do not copy their full rules into adapters or project repositories.
- Verify saved changes, tests, browser behavior, deployment and live state as separate outcomes.

## Shared core and project repositories

This repository is the central, public policy and procedure source. Other repositories that use it should contain only the small entry points and project-specific context needed by that project, with links back to the shared procedures. Keep the distinction clear:

| Layer | Purpose | Canonical home |
|---|---|---|
| Shared agent core | General rules, reusable procedures and verified non-sensitive techniques | This repository |
| Project sidecars | Product identity, architecture, constraints and decisions | The exact target repository |
| User preferences | Private cross-project preferences | The selected platform's private memory/instructions |
| Private backups | Approved project-context recovery copies | A separately verified private repository or secure storage |
| Temporary session | Unfinished task state | Active conversation or temporary handoff |

Updating this playbook does not automatically update or authorize changes to consuming repositories. Apply shared guidance to a target only within that task's explicit scope and the target's own authorization checks.

## Public/private boundary

This repository and its public forks are public. The `backups/` directory contains policy/templates and an explicitly public historical Video Frame Extractor archive; it is not private storage. Never commit personal preferences, private project context, credentials, memory exports or private backup payloads here. [Context and Knowledge Governance](docs/agent-context-and-learning.md) is the single source for identity, provenance, privacy, backup and shared-learning rules.

## Repository layout

- `AGENTS.md` and provider adapters: concise agent entry points.
- `AI-CONTEXT.md`: procedure and resource index.
- `docs/`: canonical policies, procedures and reusable engineering knowledge.
- `templates/`: concise sidecars, decisions and temporary handoff/preflight formats.
- `scripts/` and `.github/workflows/`: validation and verification automation.
- `backups/`: public historical archive and backup-policy references only.

The GitHub repository is `toptstudio/Agent-Playbook`; its default branch is `AI`. Never force-push, overwrite unseen work or claim verification that did not run.
