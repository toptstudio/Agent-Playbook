# Agent Context and Learning

Keep project context concise, verified and easy to refresh. Do not turn it into a transcript, task history or duplicate operating manual.

## Files with distinct purposes

| File | Purpose |
|---|---|
| AI-CONTEXT.md | Verified project map: purpose, stack, key paths, commands, deployment and fragile behavior. |
| AGENTS.md | Project-specific preservation rules and central-playbook pointer. |
| docs/ai/DECISIONS.md | Durable decisions and rationale that should remain in force. |
| Central docs/design-research-and-knowledge.md | Trusted research process and feedback-to-knowledge workflow for UI/UX work. |
| Central docs/design-knowledge-base.md | Curated reusable design principles shared across repositories. |
| docs/ai/SESSION-HANDOFF.md | Temporary unresolved task state only. Remove it when the task is complete. |

Templates are in templates/. Prefer a local context and agent entry point for automatic discovery. When the user explicitly requests central storage, put project rules/context under projects/<slug>/ and leave only a short local pointer. Do not keep full copies in both places.

## Load context efficiently

1. Identify the exact repository and branch.
2. Read its agent entry point, context map and README.
3. Fetch current source; context does not prove freshness.
4. Read only decisions and central procedures relevant to the task.
5. Follow the latest user scope, not unrelated old tasks.

## What to store

Include only verified durable facts: project purpose, real stack, important paths, commands, deployment source, data flow and non-obvious compatibility constraints. Avoid transient run states, routine test summaries, commit recaps and duplicated guidance; Git and Actions already retain completed-change evidence.

Use decisions only for lasting choices. Use a handoff only while work remains unfinished. Do not create a separate work log by default.

## Learning and autonomous playbook improvement

AI agents are authorized to improve this playbook when work reveals a verified, reusable gap or a better operating method. Do not wait for the user to dictate every documentation edit. First search existing rules and the improvement log; refine the canonical section instead of adding duplicate or competing instructions. Keep project-specific implementation details in that project's context, not in shared rules.

Promote a lesson only when it is evidence-backed, broadly reusable and expressed as a concise rule. Update the relevant entry-point/context map and validation requirements when adding a canonical procedure. Run the playbook validator and relevant tests, inspect the diff, commit through the current SHA-safe process and fetch the saved files back. Never weaken the user-authority, permission, privacy, security or verification boundaries to make autonomous work easier.

Do not copy project implementation, run IDs, commit SHAs, raw conversations, secrets or one-off status into the playbook. Check links and commands after changing guidance.

## Persistent UI/UX learning

For website and interface work, load the central design research procedure and knowledge base. Treat explicit user feedback as authoritative for the current task, then generalize it only when evidence shows that the lesson applies beyond that project. Store project-specific preferences in project context; store verified reusable principles in the central design knowledge base. Preserve valid lessons, merge duplicates carefully and mark outdated guidance with a reason instead of silently deleting it.
