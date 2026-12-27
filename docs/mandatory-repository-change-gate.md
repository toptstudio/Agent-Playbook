# Mandatory Central Repository Change Gate

**Policy:** Before an agent edits any Topt Studio repository other than toptstudio/ToptStudio-Agent-Playbook, it must first save a preflight and execution plan in this central repository. After target work, it must return here and save verified progress and outcomes.

Chat messages, memory summaries and verbal plans are not substitutes for the central record.

## Phase A — central preflight (before target writes)

1. Open the current main branch of this repository.
2. Read current CHATGPT.md or AGENTS.md, AI-CONTEXT.md and relevant docs.
3. Create or update a dated operation record under docs/operations/ using templates/REPOSITORY-OPERATION-RECORD.md.
4. Record exact target owner/repository, branch and starting HEAD SHA; user-requested scope and exclusions; relevant files/workflows; research and audit findings; ordered implementation plan; behavior to preserve; validation/deployment plan; status PREFLIGHT-SAVED.
5. Commit the record to central main, fetch it back and confirm the exact content. Only then may target-repository editing begin.

## Phase B — target implementation

1. Re-fetch target metadata, branch head and relevant files; check preflight assumptions.
2. If the branch or target files materially changed since preflight, update and commit the revised central plan before continuing.
3. Implement only authorized scope, following central and local rules.
4. Run available checks, commit the target changes using current SHAs, then fetch target files back and verify.

## Phase C — central completion record

1. Return to this central repository.
2. Update the same operation record with target commit/link and changed paths, tests actually run, fetch-back verification, deployment run/status, live URL/retries/result, unresolved issues and final status COMPLETED, PARTIALLY-COMPLETED or BLOCKED.
3. Commit and fetch back the central record. The task is not fully documented until this is saved.

## Failure and interruption

- If central repository access or writing fails, do not silently bypass this gate; state the blocker and ask for an alternate workflow.
- If preflight succeeds but target work cannot proceed, mark BLOCKED and record why.
- If target source commits but deployment is queued or live content is stale, distinguish source completion from deployment/live verification.
- For multiple targets, create a separate operation record for each and save each preflight before editing that target.
- Never put secrets, tokens, private URLs, personal data or unnecessary private details into this public repository.
- Keep the record factual and concise.

## Naming

Use docs/operations/YYYY-MM-DD--repository-slug--short-task.md. Update an existing active record rather than making duplicates.


## Additional gate for automated UI audit and repair

For UI/frontend changes, read `docs/automated-ui-audit-and-repair.md` before target writes. The operation record must identify both theme states, routes, viewport matrix, screenshot location, browser/static checks, agent wait/signal contract, retry limit and deployment/live gates.

Do not accept an agent process exit as completion. The orchestrator must wait for a fresh run/pass-matched success signal proving that target work is ready and central playbook context was updated and fetched back. Reverify only after the signal passes validation.

At task intake, derive a sanitized internal brief. Never persist the raw user message in code, docs, commit messages, reports, telemetry, artifacts or agent task files. Persist only the minimal technical scope and verifiable outcomes.
