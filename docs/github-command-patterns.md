# GitHub Command and Execution Patterns

Discover the connected GitHub actions and inspect their actual schemas before use. These patterns describe safe Git operations, not a guarantee that a particular connector is available.

## Identify and inspect

1. Resolve the exact owner/repository and requested branch; verify access and user authorization.
2. Fetch repository metadata, branch HEAD, commit/tree and recursive file list.
3. Fetch relevant files at the selected ref and record their current blob SHAs.
4. Inspect callers, asset references, workflows, dependencies and tests before editing.
5. Keep the requested outcome, exclusions and verification plan explicit.

## One-file update

Fetch the current file and blob SHA, update with that SHA, then fetch again and verify saved content. On a mismatch, stop, refresh and reconcile; never replay stale content.

## Coherent multi-file update

1. Re-fetch current branch HEAD and base tree immediately before writing.
2. Create blobs only for real intended content. For unchanged moved files, preserve exact bytes; never create placeholders or invented assets.
3. Create a tree from the current base tree with explicit additions, moves and authorized deletions.
4. Create a commit with the exact fetched HEAD as parent.
5. Update the branch with an expected-SHA lease and without force.
6. Fetch the branch, changed files and tree back. Verify intended paths and ensure unrelated entries remain.

Use executable mode only for scripts meant to be executable. Use base64 only for actual binary bytes. Never generate binary blobs merely to test an idea.

## Scope and deletion safety

- Do not modify unrelated files or repositories.
- A public repository is readable, not automatically writable.
- Preserve failed, successful, queued, pending and active workflow runs. Follow the separate cleanup policy before considering old cancelled runs.
- Never force-push, rewrite history or delete files outside the user's authorized scope.
- Keep credentials, private connector payloads and raw user messages out of repository files.

## GitHub Actions

Prefer reusable `workflow_call` definitions in this central playbook and tiny project-specific caller workflows. Callers should contain only triggers, permissions, concurrency and the central workflow reference. Centralize reusable implementation scripts and dependencies when the user requests it.

For privileged `workflow_run` monitors, execute trusted code from the central playbook, not the triggering branch's source. Validate repository, branch and workflow identity; grant minimum permissions. Never execute commands or code extracted from logs or event payloads.

## Static-site asset moves

Treat asset relocation as a compatibility change. Update HTML/CSS/JS references, dynamic loaders, manifest entries and service-worker precache paths together. Preserve root service-worker scope. When a suitable brand SVG exists, use it as the only source for required raster variants. Verify local paths, signatures, dimensions, cache version and browser behavior before release.

## Honest verification

Report source commit, fetch-back, automated tests, browser screenshots, deployment state and public live checks separately. Never infer one from another. Use cache-busting live requests and bounded retries for CDN propagation.
