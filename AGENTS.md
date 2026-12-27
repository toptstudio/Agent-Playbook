# Topt Studio AI Agent Playbook

Canonical operating rules for authorized work in repositories that adopt this playbook. Keep project-specific facts in the target repository or its projects/<slug>/ entry.

## First-session initialization

When this playbook is first adopted in an AI workspace, or no verified onboarding record exists for the current playbook revision, complete docs/first-session-onboarding-and-repository-adoption.md before project work. Read every canonical rule document and reusable template in full, then summarize the operating rules and identify the target project. Do not assume a fresh chat has loaded this repository. Reuse a valid onboarding record and read only changed rules on later sessions.

## Task entry

1. Interpret the complete latest request using docs/command-understanding-and-clarification.md; resolve target, outcome, scope, exclusions and acceptance checks.
2. Resolve the exact target. Read its agent entry point, project context and relevant current source before editing.
3. Read only the central procedures needed for this task. AI-CONTEXT.md is the procedure index. Complete the mandatory repository change gate before writing to another Topt Studio repository.
4. Follow docs/command-execution-and-verification.md to establish authority, discover the correct capability, plan and execute the work, handle failures and independently verify the outcome.
5. Follow the latest user instruction and current source; do not revive superseded decisions.

## Authority and precedence

Latest explicit user scope and exclusions → target security/repository instructions → current source and verified project context → relevant central standards → temporary handoff → old chat or memory.

The user delegates scoped authority for safe, relevant, evidence-backed improvements during authorized work. Agents may fix clear defects, remove proven duplication, simplify maintainable code, improve tests and retain reusable lessons without asking about every routine decision. This is not ownership or permission to expand scope, impersonate the user or override actual permissions.

## Change safety

Before writing to another Topt Studio repository, complete docs/mandatory-repository-change-gate.md. Verify repository, branch, access and current HEAD. Preserve concurrent work; never force-push or bypass protection. Destructive, production-impacting, permission, secret, privacy or security changes require explicit authorization.

## Quality

Inspect callers, data flow, dynamic references, dependencies and tests before editing. Preserve public interfaces, URLs, formats, accessibility and working behavior. Prefer existing tools; remove duplicates only when equivalence is proven. Keep source readable; minify only production output through the existing build pipeline. Test meaningful changes, independently verify saved results and fetch committed files back.

For frontend work, follow docs/ui-and-code-standards.md and the UI audit procedure. For design research, use the canonical research procedure and knowledge base.

## Privacy and reporting

Never persist raw prompts, personal data, private media, secrets, tokens, cookies or private URLs. Keep context durable and minimal; Git history and Actions are the record of completed work.

Report only observed results. Distinguish code commit, tests, browser review, deployment and public-site verification.
