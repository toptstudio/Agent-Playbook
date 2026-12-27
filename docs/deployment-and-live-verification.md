# Deployment and Live-Site Verification

A source commit, deployment workflow and fresh public site are separate outcomes.

## Verification

1. Identify the exact source commit and changed paths.
2. Find the deployment workflow for that SHA; wait until it completes successfully.
3. Check every configured route and required asset against the exact deployed checkout.
4. Use no-cache headers and bounded cache-busting retries.
5. Skip an older commit if a newer one supersedes it.
6. Report stale/missing responses visibly; do not infer live freshness from a successful build.

The reusable verifier is .github/workflows/verify-pages-live.yml and scripts/verify_pages.py. It validates configuration and compares configured static files byte-for-byte. For hosts that transform output, use stable semantic markers and explain the limitation rather than claiming byte equality.

## Report

State source commit, deployment run/result, live-site checks/result and remaining issues separately. A workflow success proves only the checks that workflow actually performed.
