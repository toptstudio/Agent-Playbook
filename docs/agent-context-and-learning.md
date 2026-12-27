# Context, Memory, Backups, and Shared Knowledge Governance

This is the canonical policy for what an agent may remember, where each kind of information belongs, how to prove its provenance, how to back it up, and when a lesson may enter the public shared core. Other documents must link here instead of restating these rules.

## Keep five scopes separate

| Scope | Purpose | Canonical home | May be shared publicly? |
|---|---|---|---|
| **Shared agent core** | General operating rules, reusable procedures, verified techniques and non-sensitive lessons | This playbook's docs/, templates/, scripts and tests | Yes, after the promotion gate below |
| **User-level preferences** | Preferences that follow one person across unrelated projects | The AI platform's private user-memory/instructions facility, when supported | No; never copy into the public core |
| **Project context** | Verified facts, constraints, decisions and commands for one identified product/repository | That project's own AGENTS.md, AI-CONTEXT.md, and decision records | Only if the project repository is intentionally public and the owner approves |
| **Private project backup** | Recovery copy of approved project context and durable records | A separate private repository or secure storage explicitly selected by the user; local working copies may live under ignored .agent-private/ | No; never store payloads in this public playbook |
| **Session state** | Current task, temporary findings and unresolved handoff | Active conversation or temporary SESSION-HANDOFF.md; remove when resolved | No |

Credentials, access tokens, cookies, private keys, passwords, authentication data and other secrets are not memory or backup material. Never persist them in this playbook, a project context file, a manifest, or an audit artifact.

These scopes are not interchangeable. A public shared rule is not a user's personal preference; one project's memory is not another project's context; a chat transcript is not a durable decision; and a backup is not permission to access or modify its source repository.

## Verify identity, ownership, authorization and provenance before using project memory

Never infer that a repository or its backup belongs to the current user because its name looks familiar, it is public, it is in the same organization, it resembles the current project, or it appeared in another conversation.

Before loading a user-specific backup or importing project context:

1. Resolve the exact repository and project the current user identifies. Do not guess from another user's project folder or an example in this playbook.
2. Verify the authenticated GitHub account identity, repository owner, repository visibility, current branch and granted permission using the connected GitHub source of truth.
3. Compare those facts with the backup manifest: owner/authorized account, repository identity, project slug, source revision and approved file list.
4. Require the current user's explicit selection or approval to use that backup. Repository read permission is not proof of ownership, and ownership is not permission to make every possible change.
5. If account identity, repository relationship, project match, permission, manifest provenance or user approval is missing or conflicting, do not open/import the private backup. Ask for the exact repository and authorization evidence; continue using only generic public guidance and current task information.

For an organization or collaborator repository, record the actual relationship and use it only when the user explicitly confirms they are authorized to work with that project. Do not label a collaborator as the owner. A manifest is provenance evidence, not an access token and not a replacement for live permission checks.

Never use a different person's repository context, backup, memory, decisions or private project notes as a fallback or emergency ("panic") source. Do not merge context from different users or projects to fill missing details. Unknown means unknown; keep the gap explicit.

The backups/projects/video-frame-extractor/ folder in this repository is a public archived Topt Studio project reference. Use it only when the target is verified as toptstudio/Video-Frame-Extractor, or when the user explicitly asks to adapt that example. Its companion central tools are archived at backups/tools/video-frame-extractor/. It is not a default memory source for other repositories or users.

## Give every durable fact one canonical home

| Information | Store it here |
|---|---|
| Cross-project operating rules and reusable engineering techniques | Shared core in this repository |
| User's personal preferences | Private user-level memory/instructions supported by the selected platform |
| Project purpose, stack, paths, commands and verified runtime constraints | Target repository's AI-CONTEXT.md |
| Project-specific instructions, boundaries and preserved behavior | Target repository's AGENTS.md |
| Accepted architectural/product decisions and rationale | Target repository's docs/ai/DECISIONS.md or existing equivalent |
| Unfinished work needed to resume one task | Temporary docs/ai/SESSION-HANDOFF.md; delete it when complete |
| Recovery copy of approved context | User-designated private backup destination, described in backups/README.md |

Keep always-loaded entry instructions concise. Put task-specific procedures in their canonical documents and project facts in the target repository. Use links and short indexes instead of pasting the same policy into multiple files. Harnesses discover and load context differently; do not assume every model reads every filename or follows every instruction.

## Deduplicate without losing important information

When consolidating context, compare meaning, not just exact wording.

1. Inventory the source documents and identify each statement as a rule, project fact, decision, example, procedure, preference, historical note or sensitive item.
2. Assign each durable statement to one canonical file from the table above.
3. Merge paraphrased duplicates into one precise rule. Preserve any unique condition, exception, rationale, supported interface, safety boundary, date, source or validation result.
4. Move project facts to the correct project repository; do not generalize one project's behavior into a universal rule.
5. Keep decisions and evidence that are still needed to explain a current constraint. Archive or supersede obsolete decisions rather than deleting important context without checking its dependants.
6. Replace duplicate passages with a link to the canonical source. Update the context index, templates, tests and all references.
7. Review the final result for meaning, omissions, conflicts, stale facts, broken links and accidental exposure before deleting old copies.

Do not optimize for the smallest word count. Optimize for one authoritative place per fact, sufficient context to act correctly, and minimal repeated context loaded on every task.

## Back up project context safely

The public backups/ folder in this repository contains policy, a blank template and explicitly public archived VF context/tools under backups/projects/ and backups/tools/. These archives are not private user backups. Never add actual user backups, personal project notes, memory exports, private archives or generated snapshots here.

For a user-approved project backup:

1. Confirm the exact user, project, source repository, destination and purpose. Verify the source account/repository relationship as described above.
2. Use a separate private repository controlled by the user, or secure storage the user explicitly selects. Check that the destination is private and access is limited to authorized people before writing. A fork of this public playbook is public too; do not treat it as private storage. See [GitHub fork visibility](https://docs.github.com/en/pull-requests/reference/forks) and [repository visibility](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories).
3. Back up only durable, approved project context and decisions. Prefer readable Markdown files with a small manifest; do not back up whole chat histories or unnecessary source trees.
4. Record the owner/account, source and destination repository, project slug, branch, source commit, capture time, included files, exclusions and content digests in the manifest template. Never put secrets or authentication material in the manifest.
5. Create versioned snapshots rather than overwriting the only known-good backup. Keep the previous valid version until the new snapshot has been fetched back and checked.
6. Verify every saved file and digest. A successful upload alone does not prove a usable backup.
7. Before restoring, re-verify the current user's identity and authorization, project match, manifest provenance and file integrity. Restore only to the user-selected project. Do not overwrite newer context silently; reconcile differences first.
8. For critical project information, do not treat one cloud repository as the only recovery copy. Maintain a separately protected, offline encrypted copy where feasible and periodically test that the files can actually be restored. Keep encryption keys separate from the backup. See the [CISA StopRansomware Guide](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf).

An ignored local .agent-private/ folder is suitable only for a local working copy or temporary export. It is intentionally excluded from Git and will not provide cross-device recovery by itself. For durable cross-session or cross-device backups, use the separately verified private destination.

## Promote reusable learning into the public core

The shared core may be improved for everyone, but only through deliberate promotion.

A lesson is eligible when it is:
- broadly useful beyond one user, account, product or repository;
- supported by current source, reproducible tests, observed outcomes or credible independent references;
- generalized to remove project names, private details, personal preferences and proprietary information;
- not already covered by an existing canonical rule;
- accompanied by its conditions, limitations and validation method where those affect correctness.

Put the lesson in exactly one canonical document, or add a test/tool when the lesson is executable. Keep source references current. Do not promote one-off anecdotes, unverified suspicions, private memory, raw prompts, customer data, credentials or project-specific constraints into the shared core.

A public playbook is reusable guidance that other agents can read, fork and adopt. Committing to it does not retrain a model, change model weights or automatically distribute a user's memory to other accounts. Each agent or user must explicitly load or adopt the updated guidance.

## Platform-specific context is not uniform

Supported file names, scope, loading order, auto-memory behavior and context limits depend on the actual agent harness and product surface. Verify the selected harness's current documentation and inspect which files it loaded. An instruction file guides the agent; it is not a permission boundary or a deterministic security control. Enforce access with repository permissions, runtime checks, protected workflows and explicit approval gates.

Current official references reviewed 2026-12-27:

- [OpenAI Codex: AGENTS.md loading and instruction hierarchy](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.3-codex)
- [OpenAI Agents SDK: separate session history and persistent agent memory](https://openai.github.io/openai-agents-python/sandbox/memory/)
- [Anthropic Claude Code: project context, auto memory and session boundaries](https://code.claude.com/docs/en/how-claude-code-works)
- [Google Gemini CLI: hierarchical GEMINI.md context](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md)
- [Google Gemini CLI: memory file scopes and deduplication](https://github.com/google-gemini/gemini-cli/blob/main/docs/tools/memory.md)
- [GitHub Copilot: personal, repository and organization instruction scopes](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)
- [VS Code: supported agent instruction formats, scopes and discovery limitations](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)
- [GitHub: public and private repository visibility](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories)
- [GitHub: fork visibility and separate repository permissions](https://docs.github.com/en/pull-requests/reference/forks)
- [CISA: offline encrypted backups and restore testing](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf)
- [OpenAI Codex: keep instructions concise and task-relevant](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)
