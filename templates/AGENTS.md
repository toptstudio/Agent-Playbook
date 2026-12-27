# Project Agent Instructions

This is the local auto-discovery entry point. Keep it short and project-specific; shared rules live in the central playbook.

Before substantial work:
1. Read this repository's verified project context and README. If context is centrally stored, follow this pointer to `projects/<slug>/AI-CONTEXT.md`.
2. Inspect the current source, configuration, workflows and tests relevant to the request.
3. Read central `AGENTS.md` and the relevant procedures, especially the [mandatory change gate](../docs/mandatory-repository-change-gate.md).

Record only durable project constraints here. Fetch current branch/file SHAs before writes, preserve unrelated behavior, run applicable checks and fetch changed files back. Keep decisions, work logs and unfinished handoffs in their dedicated files only when useful. Never store raw prompts, secrets or private data, and never claim unobserved verification.
