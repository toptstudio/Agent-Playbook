# Deployment and Live-Site Verification

A commit, a queued deployment, and a live updated website are three different states. Report them separately.

## Required sequence

1. Commit the source change to the intended branch.
2. Find the Pages workflow run associated with that exact commit SHA.
3. Wait for that run to complete successfully; queued/in-progress is not success.
4. Trigger the live-site verifier only after a successful `deployment_status` event.
5. Check every configured HTML page and every required icon/manifest asset.
6. Compare the live bytes with the source at the deployed commit, not with an unpinned branch that may have moved.
7. Send cache-busting query strings and `Cache-Control: no-cache, no-store` / `Pragma: no-cache` headers.
8. Retry at most three total attempts, with delays (default 10 and 20 seconds) between attempts.
9. If another commit has superseded the deployment, skip the older comparison and let the newer deployment verify itself.
10. Fail visibly if the live page or any required asset remains stale/missing.

## Recommended report states

- **Source committed:** commit SHA and files changed.
- **Deployment:** queued, in progress, success or failure; link to the exact workflow run.
- **Live verification:** passed, stale after retries, missing asset, HTTP error, or skipped as superseded.
- **Next action:** only what is actually needed; do not label queued as complete.

## Reusable workflow

The `.github/workflows/verify-pages-live.yml` workflow in this playbook is a `workflow_call` workflow. Each project adds a short caller workflow listening to `deployment_status` and invokes it only when the deployment state is `success`.

The script verifies:

- configured HTML pages by exact SHA-256 match against the deployed commit checkout;
- configured static assets by exact SHA-256 match;
- HTTP 200 and a non-empty response;
- up to three attempts with cache busting and configurable delays.

For complex applications or sites whose host transforms HTML, replace exact-byte checks with explicit stable markers or semantic checks and document why. Do not silently weaken checks just to make a workflow green.

## CBI Unlimited Clipboard reference

The CBI project already has a project-specific verifier at `.github/workflows/verify-pages-live.yml`. It runs after a successful deployment status, checks the deployed commit, compares homepage/app/privacy HTML and manifest/icon assets, and retries stale responses up to three times. Its site URL and file list are CBI-specific; new projects should use the reusable workflow with their own values.
