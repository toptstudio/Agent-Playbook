# GitHub Execution Patterns

Use the connected GitHub actions available in the current session; inspect their schemas before use. These are safe operation patterns, not a promise that every action is available.

## Inspect

1. Resolve the exact owner/repository and branch. Verify repository identity, permissions and scope.
2. Fetch metadata, branch HEAD, commit/tree and recursive file list.
3. Fetch relevant files at that ref; retain current blob SHAs.
4. Inspect callers, references, workflows, dependencies and tests before editing.

## Write one file

Fetch the current file/blob SHA, update that version, then fetch again. On a SHA mismatch, stop, refresh and reconcile; never replay stale content.

## Write several files atomically

1. Re-fetch branch HEAD and base tree immediately before writing.
2. Create blobs only for intended UTF-8 text or supported direct binary operations. Never encode files as base64 as a workaround.
3. Create a tree from the current base, including only intended additions/changes/deletions.
4. Create a commit with the exact fetched HEAD as parent.
5. Move the branch with expected-SHA protection, non-force.
6. Fetch the branch/tree/files back. Verify changes and unchanged paths.

Use executable mode only for executable scripts. If safe binary transport is unavailable, stop and explain rather than encoding it.

## Scope and Actions safety

Do not modify unrelated repositories/files, rewrite history or delete outside scope. Keep credentials and private connector payloads out of repository files.

Pin external GitHub Actions to full commit SHAs; use least-privilege permissions and persist-credentials false where checkout credentials are not needed. For privileged workflow_run jobs, execute trusted default-branch code only, validate repository/branch/workflow identity and never run untrusted PR code or commands from logs/events.

## Verification

Report fetch-back, tests, browser screenshots, deployment and public-site checks separately. Never infer one from another.

## Repository renames

A repository rename is an owner-level metadata change, not a Git commit or file move. Use an authorized GitHub repository-settings/API operation; never imitate a rename by creating a second repository or moving files. After the owner completes a rename, fetch repository metadata to confirm the new canonical name, update hard-coded owner/name references in workflow checkouts, badges, docs and integrations, then verify redirects, clone URLs and workflows. Do not claim the rename is complete until repository metadata confirms it.
