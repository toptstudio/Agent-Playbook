# Agent Context and Learning Lifecycle

## Purpose

Preserve useful context between sessions and agents without turning chat transcripts into noisy, stale or sensitive project memory. Every note must have an owner, a purpose and a freshness rule.

## The five-file project memory pattern

| File | Role | Update rule |
|---|---|---|
| `AI-CONTEXT.md` | Verified project map and entry-point summary | Update when durable project facts change; re-check source first |
| `AGENTS.md` | Local operating rules and central-playbook pointer | Update when workflow, safety or project conventions change |
| `docs/ai/DECISIONS.md` | Durable technical/product decisions and rationale | Add only decisions intended to remain in force |
| `docs/ai/WORK-LOG.md` | Concise record of meaningful completed work | Append after meaningful commits, with evidence |
| `docs/ai/SESSION-HANDOFF.md` | Temporary current task state and next actions | Update when work is unfinished or crosses sessions; clear/archive when resolved |

Templates for these files are under `templates/`.

## Session loading sequence

1. Read the local AI-CONTEXT.md and root AGENTS.md.
2. Read README and the docs/files named by the context index.
3. Fetch current branch head and relevant source; the context file may be stale.
4. Compare noted branches, paths, scripts and deployment settings with actual repository state.
5. Read relevant decisions and recent work-log entries.
6. Read the central playbook docs needed for the task.
7. Use the user's latest request to set the active scope; do not revive an old unfinished task unless it is relevant.

## What belongs in AI-CONTEXT.md

Keep it short enough to load quickly. Include:
- verified repository URL/name, default and working branches;
- project purpose and user-facing entry points;
- languages/frameworks and build/test commands;
- key folders/files and what they do;
- deployment workflow, deployment source branch and live URL (public only);
- important compatibility constraints and non-obvious behavior;
- links to detailed architecture, decisions and work logs;
- last verified commit/date and what must be refreshed.

Do not put passwords, access tokens, API keys, cookies, secret values, personal data or private endpoints in context. Do not include a speculative branch, unverified tech stack or stale file path.

## What belongs in each supporting file

### Decisions

Record the date, decision, context/problem, chosen approach, alternatives rejected, consequences and evidence. Do not use the decisions file for routine task notes or temporary hypotheses.

### Work log

Record date, goal, changed files, commit SHA/link, tests run and outcomes. Keep entries concise. A commit without verification must say so. Never claim a test passed when it was not run.

### Session handoff

Record current branch/HEAD, user's goal and constraints, files inspected/changed, actions completed, checks, deployment status, unresolved blocker and the next safe action. A handoff is a snapshot, not a substitute for re-fetching.

## Learning promotion loop

1. **Observe:** identify a repeat problem or useful successful technique.
2. **Verify:** confirm the outcome using source diff, tests, deployment or reproducible behavior.
3. **Generalize:** separate reusable engineering guidance from project-specific facts.
4. **Record locally:** update the target project's context, decision or work log as appropriate.
5. **Promote centrally:** add a concise entry to this playbook's `docs/improvement-log.md` only when the lesson applies to multiple projects or agents.
6. **Validate:** check links, commands, workflows and affected templates.
7. **Reference evidence:** cite a commit, PR, test or workflow run. Mark missing evidence explicitly.

## What must not be promoted

- unverified guesses or proposed changes;
- private project code copied wholesale;
- credentials, secrets, personal information or private URLs;
- one-off preferences that do not generalize;
- outdated project facts presented as current;
- a long transcript with no extracted lesson.

## Context freshness

At minimum, update the `Last verified` commit/date whenever the context snapshot itself is refreshed. If the current branch head is newer than the note, use the repository source and then update the note if durable facts changed. Never let a remembered SHA block an edit or prove the file is current.
