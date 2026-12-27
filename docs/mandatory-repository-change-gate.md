# Mandatory Central Repository Change Gate

**Policy:** Before writing to any Topt Studio repository other than this playbook, save a dated preflight here. After target verification, update and fetch back the same record.

## Before target writes

1. Fetch current central `main` and read the current entry point and relevant procedures.
2. Re-fetch target metadata, exact branch head, recursive tree and relevant source.
3. Create/update one dated record under `docs/operations/` using `templates/REPOSITORY-OPERATION-RECORD.md`.
4. Record target/branch/starting SHA, authorized scope and exclusions, findings, ordered plan, behavior to preserve and actual verification criteria.
5. Commit the record to central `main`, fetch it back and verify. Do not write to the target before this succeeds.

## Target implementation

1. Re-check target head and files; revise and save the central preflight first if scope or material facts changed.
2. Make only the authorized, smallest coherent change. Preserve unrelated work and protect concurrent updates.
3. Run relevant source tests, browser checks or builds.
4. Commit using current SHAs and an expected-head lease; fetch changed paths back and verify the saved tree/content.

## Central completion

Return to the same operation record. Add target commit/link, changed paths, tests actually run, fetch-back result, deployment workflow/state, live URL/cache-busted result and remaining issues. Commit and fetch the completion record back. Mark COMPLETED, PARTIALLY-COMPLETED or BLOCKED accurately.

## Context location

By default, project context lives in the target repository. If the user explicitly asks to centralize agent-only material, store it under `projects/<slug>/` here and retain only a minimal target-side discovery pointer when needed. Never keep full duplicate manuals or tool implementations beside product UI source.

## Safety and date handling

- Verify repository identity, branch, permissions and user authorization. Public visibility is not write authorization.
- Do not bypass a failed central write or assume a preflight was saved.
- Never store raw prompts, secrets, tokens, cookies, private URLs or unnecessary personal data.
- Keep one active operation record, named `YYYY-MM-DD--repository-slug--short-task.md` using Asia/Dhaka date. On a later-day resume, rename the same active record before target writes; preserve completed history.
- For UI work, include routes, themes, responsive widths, screenshots, network/error checks and deployment/live gates. Follow `docs/automated-ui-audit-and-repair.md`.
- A source commit, successful deployment and fresh public site are separate outcomes.
