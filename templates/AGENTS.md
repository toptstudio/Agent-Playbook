# Project Agent Instructions

This is the local operating entry point. Fill in verified project facts; keep project-specific rules here and shared procedures in the central playbook.

## Required reading

Before substantial work:
1. Read this repository's `AI-CONTEXT.md`, README and relevant docs.
2. Read current source files, tests, configuration and workflows related to the task.
3. Read the shared Topt Studio playbook:
   - https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/AGENTS.md
   - https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/docs/agent-context-and-learning.md
   - https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/docs/other-repository-editing.md
   - https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/docs/github-command-patterns.md
   - https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/docs/deployment-and-live-verification.md

## Project facts

- Repository: `owner/name`
- Default branch:
- Working branch:
- Stack/build:
- Test/lint commands:
- Deployment:

## Local constraints

- [Verified architecture or behavior that must be preserved.]
- [Project-specific design, API, data or compatibility constraints.]
- [High-risk files or workflows that require extra inspection.]

## Editing and verification

- Fetch latest branch/file state and blob SHAs before editing.
- Make minimal scoped changes; do not overwrite concurrent changes.
- Run relevant checks and fetch changed files back after committing.
- Keep AI-CONTEXT.md up to date when durable facts change.
- Record meaningful completed work in docs/ai/WORK-LOG.md.
- Record durable decisions in docs/ai/DECISIONS.md.
- Use docs/ai/SESSION-HANDOFF.md only for unfinished work.
- Never commit secrets or claim unobserved test/deployment success.
