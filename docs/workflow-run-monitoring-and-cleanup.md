# GitHub Actions Monitoring and Safe Cleanup

This policy protects diagnostic history and active release work.

## State handling

- Queued, pending, waiting or in-progress: never cancel or delete merely because a newer commit exists.
- Completed success: preserve as release/test evidence.
- Completed failure: preserve run and logs; inspect the earliest actionable failure and distinguish source defects from runner/setup/network problems.
- Completed cancellation: not a failed test; consider deletion only under the strict gate below.

## Failure review

Fetch the run/jobs, inspect failed-job logs, identify the earliest actionable error and classify its cause. Sanitize all excerpts; exclude secrets, query data, private URLs and raw user messages. Repair only a supported cause, then test and verify a newer run.

## Cancellation deletion gate

Delete a run only when all are true:
- Exact trusted repository, branch and allowlisted workflow.
- Run is completed with conclusion cancelled, on an older commit.
- A later successful run of the same workflow supersedes it.
- Current HEAD has successful required audit and deployment checks.
- No monitored run is active, queued, pending or missing.
- Candidate is not the current deployment/audit evidence.

Maximum three deletions per pass. Re-fetch branch HEAD and release runs immediately before cleanup; stop if HEAD or gate changes. If any condition is uncertain, delete nothing. Never delete failed, successful or active runs.

## Privileged workflow security

A workflow_run workflow may have write credentials even when the triggering workflow does not. Use only trusted default-branch code, exact repository/branch/workflow allowlists and minimum Actions: write/contents: read permissions. Never checkout or execute PR-head code, logs, commit text or event-provided commands.

The VF monitor is a deterministic cleanup tool, not an AI repair agent. AI work requires the separate browser-audit signal contract. Keep cleanup reasons in the Actions step summary, not persistent task logs.
