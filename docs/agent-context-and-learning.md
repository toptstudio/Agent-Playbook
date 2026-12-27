# Project Context and Durable Learning

Keep context verified, concise and refreshable. It is a project map, not an operating manual, transcript or task history.

## File responsibilities

| File | Store |
|---|---|
| AGENTS.md | Project-specific instructions, exclusions and preservation rules. |
| AI-CONTEXT.md | Verified purpose, stack, paths, data flow, commands, deployment and fragile behavior. |
| docs/ai/DECISIONS.md | Durable decisions and rationale. |
| docs/ai/SESSION-HANDOFF.md | Unfinished task state only; delete when complete. |
| Central design knowledge base | Reusable, evidence-backed UX principles. |

## Workflow

1. Read target agent instructions, context and README.
2. Fetch current source; context is an index, not proof that facts remain current.
3. Keep project facts in project files and reusable cross-project lessons in the central playbook.
4. Record only durable decisions or unresolved handoffs.
5. After material changes, update affected context, validate it, inspect the diff and fetch committed files back.

Do not store routine commit/test/deploy recaps, raw prompts, private user data, secrets or copied manuals. Git history and Actions preserve completed-work evidence.

For UI/UX research, feedback and persistent design lessons, use docs/design-research-and-knowledge.md; do not reproduce its rules here.
