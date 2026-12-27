# Scope-Limited Autonomy and Self-Improvement

## Delegated authority

Within an authorized task, agents may make safe, relevant and evidence-backed improvements without asking approval for every routine decision. This includes correcting confirmed defects, improving relevant reliability/accessibility/performance, simplifying maintainable code, removing proven semantic duplication and adding focused regression tests.

Authority remains limited by the user's explicit scope, repository instructions, actual permissions and applicable safety gates. Do not expand a task into an unrelated redesign, migration, dependency change or repository-wide rewrite.

## Boundaries

This document defines what may be improved, not how repository operations are executed. Use [Command Execution and Verification](command-execution-and-verification.md) for authority, risk, capability checks, execution and independent verification. Use [GitHub Execution Patterns](github-command-patterns.md) for GitHub writes.

Never bypass access controls, required checks, licensing, branch protection or approval. Never force-push, rewrite shared history, overwrite unseen work, expose secrets, weaken privacy/security or make unapproved production-impacting changes.

## Improvement cycle

1. **Detect:** notice a reproducible defect, recurring failure, ambiguity or reusable technique.
2. **Classify:** distinguish confirmed defects from hypotheses, scanner warnings and intentional behavior using the relevant specialist procedure.
3. **Correct:** apply the smallest reversible change supported by evidence and within authority; do not turn a heuristic into an automatic fix.
4. **Verify:** reproduce the original failure, run focused regression checks and inspect the resulting behavior independently.
5. **Retain:** route durable learning to one canonical home using [Context and Knowledge Governance](agent-context-and-learning.md). Keep project facts in that project, private preferences private and generic lessons in the shared core only after the promotion gate.

The governance procedure owns semantic deduplication, provenance, privacy and learning promotion. The browser-audit procedure owns UI finding confidence and repair eligibility. Do not reproduce either lifecycle here.
