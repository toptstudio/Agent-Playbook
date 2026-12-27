# GitHub Copilot — Topt Studio instructions

Before editing, read the target repository's root `AI-CONTEXT.md`, `AGENTS.md` and README, then read the relevant central playbook guides linked from the local AGENTS.md.

- Treat current source and latest Git branch state as authoritative, not old chat context.
- Inspect relevant call sites, assets, workflows, tests and configuration before editing.
- Make focused changes and preserve unrelated content/behavior.
- Use current blob SHAs and protect concurrent edits.
- Run project checks and fetch changed files back after committing.
- Keep durable project context in AI-CONTEXT.md, decisions in docs/ai/DECISIONS.md, meaningful completed work in docs/ai/WORK-LOG.md, and unfinished task state in docs/ai/SESSION-HANDOFF.md.
- Do not store secrets or claim deployment/live-site success without observed verification.
