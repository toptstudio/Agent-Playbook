# Topt Studio — AI Agent Operating Instructions

These rules apply to AI coding agents working in any Topt Studio repository that adopts this playbook.

## 1. Start with the actual project

1. Inspect the repository, default branch, existing structure, framework, scripts, styles, tests and deployment configuration before editing.
2. Read the project's local `AGENTS.md`, README and any relevant architecture or contribution notes.
3. Read the central playbook's current guidance before substantial work:
   - `docs/github-command-patterns.md`
   - `docs/ui-and-code-standards.md`
   - `docs/deployment-and-live-verification.md`
   - the relevant entries in `docs/improvement-log.md`
4. Treat the current project as authoritative. A pattern from another Topt Studio project is a reference, not permission to replace local conventions.

## 2. Make focused, safe changes

- Fetch the latest version of every file before editing it. Never assume a previously seen SHA is still current.
- Make the smallest change that satisfies the request. Preserve unrelated content and behaviour.
- Do not rewrite a whole file when a targeted edit is safer.
- For multiple files, make one coherent commit when possible and verify the complete tree afterwards.
- Never force-push, force-update a branch, delete files, rewrite history, or change repository settings unless the user explicitly requests it and the action is necessary.
- Do not create a new repository, branch, issue, PR, release, deployment, or public asset unless the user requested that action or the project workflow clearly requires it.
- Never expose or commit credentials, API keys, cookies, private URLs, tokens or secrets. Use GitHub Actions secrets or built-in tokens with least privilege.

## 3. UI and frontend changes

- Inspect the live/current source and nearby components before styling.
- Preserve the project's visual identity and established component patterns unless a redesign is explicitly requested.
- Check desktop and narrow mobile layouts; verify at least 390px and 360px widths for compact headers/footers where relevant.
- Use semantic HTML, visible focus states, keyboard-operable controls, accessible names and reduced-motion support.
- Do not put decorative artwork over important copy or controls. Use background layers with deliberate stacking and sufficient opacity/contrast.
- Avoid duplicate navigation links or repeated calls to action when the same destination is already prominent.
- Keep SVGs inline and purposeful; mark decorative SVGs `aria-hidden="true"`.
- Check light and dark themes if the project supports both.
- Preserve unrelated text, links, IDs, analytics, SEO metadata and scripts.

## 4. GitHub editing patterns

- Read `docs/github-command-patterns.md` before GitHub writes.
- Use current blob SHAs. For a single existing UTF-8 file, update the file using the GitHub contents operation.
- For a multi-file or binary change, create blobs, construct a tree from the latest base tree, create a commit with the current branch head as parent, then update the ref with an expected-SHA lease.
- Do not use parallel contents writes against the same branch. Re-fetch after the commit and verify the saved content.
- A successful GitHub commit is not proof of a successful deployment or a fresh live site.

## 5. Deployment and verification

- Do not report success merely because a commit exists or a Pages run is queued.
- Wait for the matching GitHub Pages deployment to complete successfully.
- Run the live verifier after success. Compare the live pages/assets against the exact deployed commit; use cache-busting query strings and no-cache headers.
- Retry stale responses up to three total attempts with delays. If still stale, report a failed verification and retain the evidence; do not claim the site is updated.
- If a newer commit superseded the deployment, skip the older deployment's comparison and let the newer deployment verify itself.
- Report separately: commit status, deployment status, live content status, and any remaining limitation.

## 6. Testing and evidence

- Run existing checks (lint, build, tests) where available and relevant.
- For simple static sites, validate HTML structure, local links, asset paths, JSON manifests and workflow syntax where possible.
- Re-fetch changed files from GitHub after writing. For live sites, use the deployment verifier or an equivalent explicit check.
- Do not claim a test passed unless it was run and its result was observed.

## 7. Learning loop

When a change introduces a reusable improvement:

1. Add the generalized rule or reusable code to the correct playbook document/template.
2. Add a dated entry to `docs/improvement-log.md` with source repository, affected area, evidence commit, lesson and limitations.
3. Keep project-specific facts in that project's own docs; centralize only genuinely reusable patterns.
4. Do not append an unverified plan as if it were completed work.

## 8. Communication

Summarize what changed, files touched, checks run, commit link, deployment state and live verification result. Be explicit when a remote repository could not be created or an automation could not be installed. Never promise background work that is not actually configured in GitHub Actions or another external scheduler.
