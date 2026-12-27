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
3. Search the playbook first; refine the canonical rule instead of creating duplicates.
4. Separate general principles from project-specific facts.
5. Make the smallest coherent update; add validation when behavior or structure changes.
6. Run relevant checks, inspect the diff and fetch committed files back.
7. Retain only durable lessons in the appropriate canonical file. Never save raw prompts, private data, credentials, transient IDs or task recaps.

## Optimization gate

Establish the actual problem before optimizing. Inspect callers, dependencies, dynamic loading and tests. Preserve APIs, URLs, formats, accessibility and user-visible behavior. Compare output, size or performance when useful. If equivalence or safety cannot be established, do not make the change autonomously.

## Design learning

For UI/UX tasks, follow docs/design-research-and-knowledge.md and consult docs/design-knowledge-base.md. Keep design research, source quality, user-feedback learning and validation in those canonical files; do not repeat them here.

## Keep the playbook healthy

One canonical rule per concern. Keep entry points short and use links to procedures. Remove obsolete instructions only after checking references and migrating unique value. Preserve user-authority, privacy, security and verification boundaries.
