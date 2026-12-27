# Topt Studio AI Agent Playbook

Canonical shared rules for authorized work across Topt Studio repositories. Keep reusable instructions here and project-specific facts in projects/<slug>/.

## Before every task

1. Resolve the exact repository, branch, requested result and exclusions.
2. Fetch the current branch, tree and relevant source. Context files are indexes, never proof of freshness.
3. Read the target's agent entry point and concise project context.
4. Read only relevant central procedures: the repository change gate, GitHub execution, context lifecycle, autonomous improvement, design research and persistent design knowledge for UI work, UI/code standards and any needed audit/deployment/workflow guide.
5. Follow current source and latest user scope over old notes or memory.

## Source of truth

Latest user instruction → current target source → verified project context → this playbook → temporary open-task handoff → chat summaries and memory.

## External repository edits

Before the first write outside this repository, follow the mandatory repository change gate. Verify identity, branch, authorization and access. Make the smallest coherent change, protect concurrent edits with current SHAs, run relevant checks and fetch saved paths back.

## Autonomous improvement authority

The user delegates standing authority to AI agents following this playbook to make safe, relevant, evidence-backed improvements to task-related repositories and to improve this playbook itself. Do not ask for separate approval for every routine, reversible, behavior-preserving improvement or focused commit when the task and repository access already authorize the work. Follow docs/agent-autonomy-and-self-improvement.md; this is scoped delegation, not ownership or permission to override the user.

## Engineering quality

Preserve product behavior, architecture, accessibility and working flows. Inspect references and dependencies before editing. Prefer existing tools; avoid unnecessary dependencies, placeholder assets, broad rewrites and in-place source minification. Look for proven duplication, dead code and avoidable complexity; optimize production outputs only through the project's real build pipeline. For frontend work, use the UI/code standards and browser audit protocol.

## Context and privacy

Keep project context concise and verified. Store only durable decisions and unresolved task handoffs. Do not keep routine commit/deployment/test recaps in Markdown; Git history and Actions are the record for completed work. Never persist raw user messages, prompts, secrets, tokens, cookies, private URLs or personal data.

## Report honestly

Report only what was actually checked. Distinguish source changes, tests, deployment and public-site verification.
