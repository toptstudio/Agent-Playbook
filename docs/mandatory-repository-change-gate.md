# Mandatory Repository Change Gate

Before writing to any Topt Studio repository other than this central playbook, save a short temporary preflight note here and fetch it back. This prevents target changes from starting without a recorded scope and preservation plan.

## Before target writes

1. Fetch current central main and read its entry point and relevant procedure.
2. Fetch the target repository, exact branch, current tree and relevant source.
3. Create one temporary note under docs/operations/ from templates/REPOSITORY-OPERATION-RECORD.md.
4. Record only the target repository/branch, requested scope, exclusions, verified architecture constraints, a short plan and checks to run. Do not paste the raw user message or store commit/run IDs.
5. Commit the preflight note to central main and fetch it back. Do not write to the target before this succeeds.

## Target work

1. Re-check the target branch and relevant files immediately before writing.
2. Make only the authorized, smallest coherent change; protect concurrent edits.
3. Run relevant checks and verify the saved target paths.
4. For deployments, check the matching workflow and public site separately.

## After verification

Delete the temporary preflight Markdown from central main and fetch back the deletion. Do not append a completion report, target commit SHA, workflow run ID, test transcript or deployment status to Markdown files. Git commits and GitHub Actions are the source of truth for completed work. The final response should provide necessary evidence links.

If work is genuinely blocked or unfinished, retain only the minimal open scope and next safe action; remove that temporary note when the task is resolved.

## Safety

- Verify repository identity, branch, permission and explicit authorization. Public visibility is not write authorization.
- Never bypass a failed preflight write or overwrite unseen concurrent changes.
- Never store raw prompts, credentials, tokens, cookies, private URLs or personal data.
- Preserve failed, successful, queued, pending and active workflow runs.
- A source commit, successful deployment and fresh public website are separate outcomes.
- For UI changes, follow docs/automated-ui-audit-and-repair.md; report only checks actually performed.
