# Topt Studio Agent Playbook

The canonical shared rules and reusable tools for AI-assisted work across Topt Studio repositories.

## Start here

1. Read AGENTS.md; ChatGPT can also use CHATGPT.md.
2. Fetch the target's current branch, project context and relevant source.
3. Before any external repository write, follow the mandatory repository change gate.
4. Follow the autonomous improvement authority for safe code and playbook improvements.
5. Read only the engineering, UI, deployment or workflow procedure relevant to the task.
6. Make focused changes, run applicable checks and fetch committed files back.
7. Delete the temporary preflight Markdown after verification; use Git history and Actions for completed-change evidence.

## Core procedures

- Autonomous agent authority and self-improvement: docs/agent-autonomy-and-self-improvement.md
- Design research and persistent knowledge: docs/design-research-and-knowledge.md
- Reusable human-centred design principles: docs/design-knowledge-base.md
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
