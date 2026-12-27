# Topt Studio Agent Playbook

The canonical, versioned operating guide and reusable tool collection for AI-assisted work across Topt Studio repositories.

**Current repository source and the user's latest scope are authoritative.** Chat history, memory and context files are navigation aids only.

## Start here

1. Read [AGENTS.md](AGENTS.md); ChatGPT users can also start at [CHATGPT.md](CHATGPT.md).
2. Resolve the target repository and branch, then fetch its current source and instructions.
3. Before changing another repository, complete the [mandatory central change gate](docs/mandatory-repository-change-gate.md).
4. Read only the relevant engineering, UI, deployment or workflow procedure.
5. Make focused changes, run applicable checks, fetch saved files back and record verified outcomes centrally.

A central URL does not automatically load into every agent. Each target needs an entry point that the agent actually reads.

## Canonical guides

- [Context lifecycle](docs/agent-context-and-learning.md): project memory, decisions, work logs and learning promotion.
- [GitHub execution](docs/github-command-patterns.md): safe reads/writes, SHAs, commits and reusable workflows.
- [UI and code standards](docs/ui-and-code-standards.md): practical design, responsive, accessibility and maintainability rules.
- [Automated UI audit](docs/automated-ui-audit-and-repair.md): screenshots, route/theme matrix and signal-gated repair.
- [Deployment verification](docs/deployment-and-live-verification.md): exact commit, workflow and cache-busted live checks.
- [Workflow monitoring](docs/workflow-run-monitoring-and-cleanup.md): failure triage and safe run-history cleanup.
- [Improvement log](docs/improvement-log.md): verified lessons reusable across projects.

## Shared resources

- `projects/<slug>/`: project-specific agent rules and verified context when central storage is requested.
- `tools/<project>/`: reusable audit, validation and workflow-support scripts.
- `templates/`: concise starter files for projects using local context.
- `scripts/verify_pages.py`: exact-byte Pages verifier for compatible static sites.

VF's full project context and audit/monitor tools live centrally under [its project directory](projects/video-frame-extractor/AI-CONTEXT.md) and [its tools](tools/video-frame-extractor/README.md). Its website repository retains only a small auto-discovery pointer and thin Actions callers.

## Validate

```bash
python scripts/validate_playbook.py
python -m py_compile scripts/*.py tools/video-frame-extractor/*.py
cd tools/video-frame-extractor
python -m unittest -v test_ui_audit.py test_workflow_monitor.py
```

This playbook guides authorized work; it does not grant repository permissions. Never force-push, overwrite concurrent work, create unrequested assets, expose secrets or claim unobserved tests/deployment/live verification.
