# Deployment and Live-Site Verification

A source commit, a queued deployment and a fresh public website are different states. Report them separately.

## Required sequence

1. Commit to the intended branch and identify the exact source SHA.
2. Find the Pages/deployment workflow run associated with that SHA.
3. Wait for that run to complete successfully; queued/in-progress is not success.
4. Run live verification only after the matching successful deployment.
5. Check every configured HTML route and required static asset.
6. Compare against the exact deployed commit, not a moving branch.
7. Send cache-busting query strings and no-cache headers.
8. Retry stale responses up to three total attempts (typical delays: 10s and 20s).
9. Skip an older comparison when a newer commit supersedes it.
10. Fail visibly if required pages/assets remain stale or missing.

## Report states

- **Source:** commit SHA and changed paths.
- **Deployment:** queued, in progress, success or failure with exact run link.
- **Live verification:** passed, stale after retries, missing asset, HTTP error, or skipped as superseded.
- **Remaining work:** only an observed next action.

## Reusable workflow

`.github/workflows/verify-pages-live.yml` is the central `workflow_call` verifier. A project adds a short caller triggered only after a successful `deployment_status` and supplies its site URL, exact deployed SHA, page list and asset list.

It compares configured static files by SHA-256, checks HTTP 200/non-empty responses and supports bounded cache-busted retries. Do not use byte-for-byte comparison on hosts that transform output; define stable semantic markers and explain the limitation instead.

A successful Actions run proves only what that workflow tested. It does not prove a user's browser loaded a fresh page.
