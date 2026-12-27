# Temporary Repository Preflight

- Target repository: toptstudio/CBI-Unlimited-Clipboard
- Target branch: CBI
- Prepared: 2026-12-27
- Authorized scope: Pin the existing `actions/checkout` dependency in `.github/workflows/verify-pages-live.yml` to the official `v4.4.0` release commit; preserve workflow behavior.
- Explicit exclusions: No application source, deployment configuration, permissions, secrets, or unrelated workflow logic changes.

## Verified constraints
- Target repository is public and owned by the authenticated `toptstudio` account.
- Target default branch is `CBI`; exact preflight HEAD and workflow blob were fetched before this record.
- The official `actions/checkout` v4.4.0 tag resolves to commit `11d5960a326750d5838078e36cf38b85af677262`.
- Keep the existing `persist-credentials: false` and deployment SHA checkout input.

## Plan
1. Update only the `uses:` line to the full official v4.4.0 commit SHA.
2. Fetch the changed file back from branch `CBI` and compare all other workflow lines as unchanged.
3. Confirm no floating external action references remain in that workflow.

## Verification required
- Fetch-back of the exact target workflow and branch HEAD.
- Confirm only the checkout action reference changed.
- Run available static YAML/workflow checks; note that this deployment-status workflow is not manually dispatched.
