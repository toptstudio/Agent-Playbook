# Agent Context and Learning Lifecycle

Keep durable project knowledge useful, brief, verified and easy to refresh. Do not turn context files into chat transcripts or duplicate full operating manuals.

## Project memory

| Resource | Keep | Update |
|---|---|---|
| `AI-CONTEXT.md` | Verified purpose, stack, key paths, commands, deployment and fragile behavior | When durable facts change; verify against source first |
| `AGENTS.md` | Project-specific constraints and a pointer to central rules | When local workflow or preservation requirements change |
| `docs/ai/DECISIONS.md` | Decisions intended to remain in force and their rationale | Only when a durable decision is accepted or superseded |
| `docs/ai/WORK-LOG.md` | Meaningful completed work with commit and test evidence | After significant verified changes |
| `docs/ai/SESSION-HANDOFF.md` | Open task state and the next safe action | Only while work is unfinished or crosses sessions |

Templates are in `templates/`. Prefer local `AI-CONTEXT.md` and root `AGENTS.md` for automatic discovery. When the user explicitly chooses central storage, put full project context under `projects/<slug>/` here and leave only a minimal local `AGENTS.md` pointer. Do not maintain full duplicate copies.

## Load context efficiently

1. Identify the exact target repository and branch.
2. Read its agent entry point, context map and README.
3. Fetch current branch head and relevant source; context does not prove freshness.
4. Read only decisions, work-log entries and central guides relevant to the task.
5. Use the latest user scope; do not revive unrelated unfinished work.

## What to retain

Project context should contain only verified repository identity, working branches, purpose, actual stack, key paths, build/test commands, deployment source, non-obvious behavior and compatibility constraints. Include the last-verified commit/date and a short list of facts that must be refreshed.

Use decisions for durable rationale, work logs for meaningful finished tasks and handoffs for temporary open work. Do not duplicate these roles.

## Learning promotion

1. Observe a repeat issue or useful technique.
2. Verify it with source, tests, workflow or reproducible behavior.
3. Generalize it without copying private project implementation details.
4. Record project-specific evidence in its context/work log.
5. Promote only broadly reusable lessons to `docs/improvement-log.md`.
6. Validate links, commands and affected workflows.

Never promote guesses, raw conversations, private data, credentials, unverified claims or one-off details without broader value. Refresh the last-verified commit/date whenever context changes.
