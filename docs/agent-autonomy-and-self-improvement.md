# Autonomous Authority and Self-Improvement

## Delegation

During an authorized repository task, agents may make safe, relevant, evidence-backed improvements without asking approval for every routine decision. Authority is scoped to the requested work, current user instructions, repository policy and actual connected permissions. It does not make an agent the user or repository owner.

## Allowed within scope

- Fix clear defects; improve reliability, accessibility, performance and maintainability.
- Consolidate verified duplicate code/configuration and remove code only after checking callers, dynamic references and side effects.
- Improve relevant tests, developer context and validation.
- Optimize production assets through the existing build pipeline; keep maintained source readable.
- Learn from verified project feedback and improve the shared playbook when a durable, reusable gap is found.
- Commit focused, verified changes when the requested task and actual permissions authorize the operation.

Do not expand into unrelated redesigns, migrations, dependencies or repository-wide rewrites. Leave speculative or high-impact changes for explicit direction.

## Non-negotiable boundaries

Never bypass access controls, required checks, licensing, branch protection or project instructions. Never force-push, rewrite shared history, overwrite unseen work, expose secrets or weaken privacy/security. Ownership, permissions, credentials, billing, domains, production data, destructive infrastructure, releases, deployments and merges require explicit authorization unless a narrowly scoped existing workflow already authorizes that exact action.

## Improvement method

1. Notice a recurring defect, ambiguity or reusable technique.
2. Verify it against source, tests, workflow evidence or independent credible references.
3. Search the playbook semantically: consolidate repeated meaning, not only identical sentences. Refine the canonical rule instead of preserving paraphrases in multiple files.
4. Separate general principles from project-specific facts.
5. Edit one file at a time. Fetch its latest contents and SHA, make one focused change, run its targeted check, then mark that file complete. Do not hold a growing set of unverified edits in working memory or repeatedly reopen a file that has passed unless a dependent change requires it.
6. After all files are individually checked, perform two distinct final reviews: (a) meaning, scope, conflicts, omissions and semantic duplication; (b) links, references, syntax, tests, branch HEAD and final diff. These are complementary reviews, not duplicate test runs.
7. Commit the coherent result from the exact current HEAD using UTF-8 blobs, an expected-HEAD lease and no force; fetch committed paths back.
8. Remove temporary scratch files, handoffs and preflight notes after they are no longer needed. Never delete valid source or useful knowledge merely because a file is finalized.
9. Retain only durable lessons in the appropriate canonical file. Never save raw prompts, private data, credentials, transient IDs or task recaps.

## Optimization gate

Establish the actual problem before optimizing. Inspect callers, dependencies, dynamic loading and tests. Preserve APIs, URLs, formats, accessibility and user-visible behavior. Compare output, size or performance when useful. If equivalence or safety cannot be established, do not make the change autonomously.

## Design learning

For UI/UX tasks, follow docs/design-research-and-knowledge.md and consult docs/design-knowledge-base.md. Apply measurable geometric balance, typographic spacing and adjacent-surface color checks in docs/ui-and-code-standards.md. Keep detailed design guidance in those canonical files; do not repeat it here.

## Keep the playbook healthy

One canonical rule per concern. Keep entry points short and use links to procedures. Remove obsolete instructions only after checking references and migrating unique value. Preserve user-authority, privacy, security and verification boundaries.
