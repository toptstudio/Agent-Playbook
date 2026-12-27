# Adopting the Playbook in Other Repositories

A central playbook is not automatically injected into other repositories or AI sessions. Each project must provide an instruction entry point and a concise project context snapshot, and agents must read the files.

## 1. Recommended project files

Adopt these files in each target repository:

```text
/
├── AI-CONTEXT.md             # Verified project map for every agent
├── AGENTS.md                 # Local rules + pointer to central playbook
├── CLAUDE.md                 # Optional short Claude adapter
├── GEMINI.md                 # Optional short Gemini adapter
└── docs/
    └── ai/
        ├── DECISIONS.md      # Durable decisions and rationale
        ├── WORK-LOG.md      # Meaningful completed work with evidence
        └── SESSION-HANDOFF.md # Temporary unfinished task snapshot
```

Copy templates from this repository:
- `templates/AI-CONTEXT.md` → `AI-CONTEXT.md`
- `templates/AGENTS.md` → `AGENTS.md`
- `templates/DECISIONS.md` → `docs/ai/DECISIONS.md`
- `templates/WORK-LOG.md` → `docs/ai/WORK-LOG.md`
- `templates/SESSION-HANDOFF.md` → `docs/ai/SESSION-HANDOFF.md`

Do not copy placeholder values unchanged. Fill the context file only after inspecting the real repository.

## 2. Minimal AGENTS.md pointer

Use a short project-specific instruction file:

```md
# Project Agent Instructions

Before any substantial task, read:
1. This repository's AI-CONTEXT.md, README and relevant local docs.
2. This repository's current source, workflows and tests relevant to the requested change.
3. The current shared Topt Studio playbook:
   - https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/AGENTS.md
   - https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/docs/agent-context-and-learning.md
   - https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/docs/other-repository-editing.md
   - https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/docs/github-command-patterns.md
   - https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/docs/deployment-and-live-verification.md

The local project's current source is authoritative. Preserve its architecture and design. Re-fetch branches and SHAs before writing. Record durable context and meaningful completed work using docs/ai/ templates.
```

## 3. Agent adapters

- ChatGPT with GitHub access: use the central `CHATGPT.md` procedure and fetch the local AI-CONTEXT.md/AGENTS.md before editing.
- Codex: reads applicable AGENTS.md instructions when operating in the project workspace; a remote link alone is not guaranteed to be loaded.
- Copilot: use `.github/copilot-instructions.md` as a short pointer.
- Claude Code: use `CLAUDE.md` as a short pointer.
- Gemini CLI: use `GEMINI.md` as a short pointer.
- Other agents: use their supported instruction format, but make it point to the same canonical local files.

Keep adapters short to avoid divergence.

## 4. Adoption order

1. Verify repository owner/name, permissions, current default branch and working branch.
2. Inspect README, tree, local rules, stack, tests and deployment workflow.
3. Add AI-CONTEXT.md using the template and populate verified facts.
4. Add local AGENTS.md and any adapters actually used by the project.
5. Add docs/ai/ decisions, work-log and handoff templates.
6. Check that no secrets, tokens, personal data or private endpoints were copied.
7. Commit and fetch all files back for verification.
8. Add the reusable Pages verifier only if the project publishes stable static files compatible with exact-byte checks.
9. Update the AI-CONTEXT last-verified commit after the adoption commit is confirmed.

## 5. GitHub Pages verifier

For suitable static projects, add a caller workflow listening to `deployment_status` and call the reusable workflow at:
`toptstudio/ToptStudio-Agent-Playbook/.github/workflows/verify-pages-live.yml@main`.

Configure the actual site URL, exact deployment SHA, pages and asset paths. Do not use byte-for-byte comparison unchanged on sites whose build process transforms the checked-in files.

## 6. Topt Studio project portfolio

The central playbook is designed for all authorized Topt Studio repositories. The project name or a previous branch name is not proof of current remote state. Fetch fresh metadata and branch information for every adoption or edit. Do not automatically modify all repositories just because one project adopts the playbook.
