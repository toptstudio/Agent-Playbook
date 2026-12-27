# Temporary Repository Preflight

- Target repository: toptstudio/LanScanner
- Target branch: LanScanner
- Prepared: 2026-12-28
- Authorized scope: Remove meaningless AI/status comments from relevant maintained source; correct light-mode CTA text colors on the homepage; maintain and improve the existing root llms.txt context index; inspect minification and use only a safe, deployment-compatible production path.
- Explicit exclusions: Scanner probing logic, privacy-page behavior/content, unrelated assets, hosting provider, Pages source configuration, public URLs, and deployment contract.

## Verified constraints
- The target branch currently has no package manifest, build configuration or GitHub Actions workflow.
- The target repository already contains a root llms.txt.
- Keep every target change in its own commit, fetch it back and verify before proceeding to another file.
- Preserve readable maintained source and remove only comments with no technical, legal, operational or documentation value.

## Plan
1. Inspect existing Pages publishing configuration and relevant homepage/style/AI-index files.
2. Make narrow one-file commits for the CTA color correction, supported comment cleanup and llms.txt context refresh.
3. Verify source, syntax, local references, contrast and each commit by fetching it back.

## Verification required
- Confirm whether production minification can be integrated without changing the established Pages deployment contract.
- Confirm each target commit touches exactly one file and fetched contents match.
- Check generated references, current branch HEAD and all changed content.
