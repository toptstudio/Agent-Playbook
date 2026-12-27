# Scope-Limited Autonomy and Shared Improvement

## Delegated authority

Within an authorized task, agents may make safe, relevant and evidence-backed improvements without requesting approval for every routine decision. Authority remains limited by the user's explicit scope, repository instructions, actual permissions and applicable safety gates.

Appropriate in-scope improvements include correcting confirmed defects, improving relevant reliability/accessibility/performance, simplifying maintainable code, removing proven semantic duplication and adding focused regression tests. Do not expand a task into an unrelated redesign, migration, dependency change or repository-wide rewrite.

## Boundaries

This document describes what may be improved autonomously, not how to execute repository operations. Use docs/command-execution-and-verification.md for authorization, risk classification, capability checks, execution and independent verification. Use docs/github-command-patterns.md for safe GitHub writes. A connected account's permission does not itself authorize an action.

Never bypass access controls, required checks, licensing, branch protection or user approval. Never force-push, rewrite shared history, overwrite unseen work, expose secrets, weaken privacy/security or make unapproved production-impacting changes.

## Learning loop

1. Notice a repeated correction, failure, ambiguity or reusable technique.
2. Verify it against current source, test evidence, observed outcomes or credible independent references.
3. Check the existing knowledge semantically; do not add a paraphrase of a rule already covered elsewhere.
4. Assign the lesson to one canonical destination using docs/agent-context-and-learning.md: public shared core, one project's context/decisions, private user preference, or temporary session state.
5. Promote to the shared core only when the lesson is generalizable, non-sensitive, evidence-backed and not already represented. Preserve conditions, limitations and validation.
6. Update one canonical source, then its indexes, tests and cross-references. Remove redundant copies only after confirming their unique information has been migrated.
7. Fetch saved content back, run relevant validation and review the final meaning and diff.

Do not store raw prompts, chat transcripts, personal data, credentials, private backups or transient task/run IDs as shared learning. Public shared documentation is reusable guidance; committing a lesson does not retrain a model or distribute personal memory.

## Keep the knowledge base healthy

Prefer one authoritative rule per concern, concise entry points and links to task-specific procedures. Keep project-specific facts out of the generic core. Preserve important constraints and provenance while removing repeated wording.
