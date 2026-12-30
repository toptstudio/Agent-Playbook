# Temporary Repository Preflight

- Target repository: toptstudio/WebServer-Android
- Target branch: Online-Mode
- Prepared: 2026-12-30
- Authorized scope: inspect and make minimal evidence-backed code/documentation corrections for confirmed stale service-worker shell caching, the current Online APK link/version reference, Android SDK Platform documentation, and pre-deployment JavaScript syntax validation.
- Explicit exclusions: no UI redesign or visual restyling; no changes to layout, typography, colors, imagery, animations, copy structure, or application feature behavior; no broad refactor, speculative dead-code removal, dependency migration, authentication/security-policy change, release publication, or deployment.

## Verified constraints

- The target repository is public; Online-Mode is its current default branch and was re-fetched before this preflight.
- The target has no root AGENTS.md or AI-CONTEXT.md sidecar.
- The published app shell is a generated single-file HTML page with an inlined minified client bundle; preserve its bundle byte-for-byte except for the exact stale download URL.
- The app/service-worker cache is versioned. Current navigation handling returns cached HTML before attempting a network request, so a newer Pages document can remain hidden behind an unchanged cached shell.
- The current Online link in the compiled client bundle points to Beta 1, while the latest release asset is Beta 2.
- app/BUILD.md contains stale Platform 36 copy and one Platform 36 SDK path although the current workflow installs Platform 37.
- Repository duplicate candidates were inspected: the worker JS pair is enforced identical by CI, the launcher icon exists in separate Android and Pages roots, the repeated drawable resources have different semantic resource names, the same-content report JSON files are generated diagnostics, and the likely helper classes have source/XML callers. No deletion is authorized without stronger proof.
- Preserve all user-facing appearance and established runtime contracts. Do not remove code based only on absent static references.

## Plan

1. Recheck target HEAD and all intended file SHAs immediately before creating a work branch.
2. Apply only the confirmed cache-strategy, stale-release-reference, and Platform 37 documentation fixes; add syntax validation to the Pages deployment workflow.
3. Validate the worker and extracted client module syntax; verify the Online URL and llms version metadata; compare the HTML bundle against its baseline to confirm the exact intended URL-only change; inspect the diff for visual or behavioral scope creep.
4. Fetch all committed files back, report the exact checks, and open a pull request against Online-Mode. Do not merge or deploy.

## Verification required

- JavaScript syntax check for docs/sw.js.
- JavaScript syntax check for the inlined type=module client bundle.
- Automated verification that llms.txt fragment targets are represented in the client bundle.
- Exact before/after comparison proving docs/index.html differs only at the intended release URL.
- Diff review for docs/sw.js, app/BUILD.md, docs/llms.txt, and the Pages workflow.
- Fresh fetch-back of the branch and pull request state.
