# Workflow Run Monitoring and Safe Cancellation Cleanup

This is the common policy for monitoring GitHub Actions without destroying useful history or interfering with releases.

## 1. State classification

Treat these workflow states separately:

- **Queued / pending / in progress:** live work. Do not cancel, rerun, or delete it merely because a newer commit exists.
- **Completed + success:** preserve as deployment/test evidence.
- **Completed + failure:** inspect failed job logs, identify the earliest actionable error, and keep the run and logs until the root cause is fixed and a newer run is verified.
- **Completed + cancelled:** may be superseded by a later successful run. It is not proof of a code defect.

Do not equate a cancelled run with a failed test. Under concurrency controls, a newer commit may cancel work for an older commit; inspect the timestamps, branch, workflow and commit SHAs.

## 2. Failure-log review

For each failed run:

1. Fetch the run and its jobs.
2. Inspect logs from failed jobs, starting with the first failing step.
3. Classify the root cause (syntax/import, test assertion, dependency installation, browser/runtime, network/asset, timeout or unknown).
4. Distinguish a source defect from runner/setup failure.
5. Prepare a short sanitized technical task for the coding agent; exclude raw chat messages, secrets, query values and unrelated log output.
6. Make the smallest supported repair, run relevant tests, and verify the new workflow on the fixed commit.

Preserve failed-run history until the issue is understood. Do not delete a failed run as a way to make the Actions page look green.

## 3. Safe stale-cancellation cleanup

A cancelled run is eligible for deletion only if every condition below is true:

- It belongs to the repository's own trusted branch and an explicit allowlist of workflows.
- It is completed with conclusion `cancelled`; never delete a queued, pending, in-progress, failed or successful run.
- It is for an older commit than the current branch HEAD.
- A later successful run of the same workflow supersedes it.
- The current branch HEAD has both a successful UI audit and a successful Pages deployment (or the project's explicitly defined matching release checks).
- No monitored workflow for the current HEAD is pending, queued, in progress, missing or unsuccessful.
- The candidate is not the current deployment/audit run or the currently deployed commit.

Additional safeguards:

- Delete no more than three superseded cancellations per monitor execution; continue in a later scheduled/triggered pass.
- If any release gate is pending or in progress, cleanup is a no-op.
- Use `GITHUB_TOKEN` with the minimum required `Actions: write` permission only in the trusted monitor job. Keep other jobs read-only.
- Allowlist exact workflow names and branch. Do not accept workflow names, branch names or run IDs from untrusted logs.
- Keep the cleanup reason in the monitor step summary, but never store raw logs or prompts.
- If the monitor cannot prove that the current commit is deployed and audited, delete nothing.

GitHub's REST API supports deleting a workflow run with `DELETE /repos/{owner}/{repo}/actions/runs/{run_id}`; the fine-grained token requires repository `Actions: write`. See the [official endpoint documentation](https://docs.github.com/en/rest/actions/workflow-runs#delete-a-workflow-run).

## 4. Workflow security

A `workflow_run` workflow executes from the repository default branch and may have access to write tokens/secrets even when the triggering workflow did not. Therefore:

- Keep the monitor workflow on the trusted default branch.
- Restrict it to the repository's own branch, repository identity, event type and named workflows.
- Do not check out or execute pull-request head code in the privileged monitor job.
- Use `permissions:` to grant only `actions: write` and `contents: read` where needed.
- Do not run arbitrary shell commands sourced from workflow logs, commit messages, issue text or event payload fields.

See GitHub's [workflow_run event and security guidance](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_run).

## 5. AI-assisted repair boundary

The monitor may fetch and classify failed logs and write a sanitized technical handoff. An AI coding agent is only considered active when a supported runner is explicitly configured. If no runner is configured, the monitor must report that the issue is ready for AI review, not claim it repaired the code.

When an AI agent is configured, use `docs/automated-ui-audit-and-repair.md` and `templates/UI-AUDIT-AGENT-SIGNAL.md`: wait for the matching run/pass signal, verify the central playbook commit has been fetched back, then re-run tests. A process exit is not a success signal.

## 6. Source optimization and maintainability

Keep maintained HTML, CSS, JavaScript and Python source readable. Remove only demonstrably redundant code or meaningless status comments; preserve license, technical, accessibility, security and tool-directive comments. Generate minified production outputs separately when the deployment pipeline supports them. Do not in-place minify source or remove code based only on text search.
