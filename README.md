# Topt Studio Agent Playbook

The canonical shared rules and reusable tools for AI-assisted work across Topt Studio repositories.

## Start here

1. Read AGENTS.md; ChatGPT can also use CHATGPT.md.
2. Fetch the target's current branch, project context and relevant source.
3. Before any external repository write, follow the mandatory repository change gate.
4. Read only the engineering, UI, deployment or workflow procedure relevant to the task.
5. Make focused changes, run applicable checks and fetch committed files back.
6. Delete the temporary preflight Markdown after verification; use Git history and Actions for completed-change evidence.

## Core procedures

- Context lifecycle: docs/agent-context-and-learning.md
- GitHub execution: docs/github-command-patterns.md
- UI and code standards: docs/ui-and-code-standards.md
- Automated UI audit: docs/automated-ui-audit-and-repair.md
- Deployment verification: docs/deployment-and-live-verification.md
- Workflow monitoring: docs/workflow-run-monitoring-and-cleanup.md
- Reusable improvement lessons: docs/improvement-log.md

## Project resources

- projects/<slug>/: centrally hosted project context when explicitly requested.
- tools/<project>/: reusable scripts, tests, dependencies and command guides.
- templates/: starter files with distinct ongoing purposes.
- scripts/verify_pages.py: exact-byte Pages verification for compatible static sites.

VF's full context and development tools live in projects/video-frame-extractor/ and tools/video-frame-extractor/. Its website repository keeps only an auto-discovery pointer and thin Actions callers.

This playbook guides authorized work; it does not grant repository permissions. Never force-push, overwrite concurrent changes, create unrequested assets or claim unobserved verification.
