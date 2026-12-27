# Editing a Different GitHub Repository Safely

This procedure is for tasks where the repository being changed is not the central Agent Playbook repository.

## 1. Confirm target and authorization

- Resolve the exact owner/repository from the user's URL or explicit instruction.
- Confirm the requested branch or discover the repository's default branch and ask/choose only when the task permits a reasonable default.
- Confirm the connected account has the required read/write permission.
- Confirm the user asked for the particular edit. A public repository is readable, not automatically writable or authorized for unrelated changes.
- Keep the task scope narrow; do not opportunistically modernize or synchronize unrelated files.

## 2. Load project context

Fetch these, when they exist:
1. root `AI-CONTEXT.md`;
2. root `AGENTS.md`;
3. README and contribution instructions;
4. relevant nested AGENTS.md files;
5. architecture/configuration/build/test docs;
6. deployment workflows and relevant assets;
7. current source files being changed.

If AI-CONTEXT.md or AGENTS.md is missing, inspect the repository itself. Offer or add the template only when it is within the user's scope. Never fabricate the missing content.

## 3. Verify actual repository state

- Fetch repository metadata and the exact branch head.
- Inspect the recursive tree for path names and current structure.
- Fetch every target file at the chosen branch.
- Record blob SHAs for existing files.
- Check for recently changed commits and branch protection/conflicts where possible.
- Do not rely on an old chat summary or stale cached content.

## 4. Plan and edit

- Identify the smallest set of files needed.
- Preserve unrelated text, behavior, metadata and user work.
- For source code, inspect callers, asset references, tests, build scripts and workflows.
- For archive uploads, extract first; compare archive paths with the remote tree; add only missing paths unless replacement is explicitly requested. Never upload the archive itself when the user asked for its contents.
- For one text file, use a SHA-aware contents update.
- For a coherent multi-file change, create blobs and a tree based on the latest base tree, commit with the latest HEAD as parent, then update the ref with an expected-SHA lease.
- If the branch head moves, stop and rebuild the change on the new base.

## 5. Verify and preserve memory

- Fetch changed files from the remote branch after commit.
- Verify expected paths, exact content and relevant diff.
- Run syntax/tests/builds that are available.
- Update target `AI-CONTEXT.md` only if durable project facts changed.
- Append a concise target `docs/ai/WORK-LOG.md` entry for meaningful changes.
- Add a decision record only if a new long-lived technical/product decision was made.
- Update a session handoff only if work remains unfinished.
- Promote general verified lessons to this central playbook's improvement log; do not copy project-specific internals into it.

## 6. Report separately

Report target repository/branch, changed files, commit SHA/link, fetch-back result, test results, deployment state and live verification. State what was not checked. Do not imply that repository memory or future-agent context was updated unless those files were actually committed.
