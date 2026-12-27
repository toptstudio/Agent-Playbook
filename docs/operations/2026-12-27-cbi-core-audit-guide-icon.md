# Temporary Repository Preflight

- Target repository: toptstudio/CBI-Unlimited-Clipboard
- Target branch: CBI
- Prepared: 2026-12-27
- Authorized scope: Perform a repository-wide read-only core-issue audit of the current CBI repository using the applicable Agent Playbook procedures, and add an inline SVG icon to the existing Guide link in app.html.
- Explicit exclusions: Do not repair unrelated audit findings, change app/file/clipboard behavior, change privacy or advertising behavior, change service-worker policy or deployment configuration, alter SEO/canonical URLs, add dependencies, or redesign other app controls unless a confirmed issue is directly required by the Guide icon change.

## Verified constraints
- Central Agent Playbook repository: toptstudio/Agent-Playbook; default branch verified as AI.
- Target CBI repository is public and its default branch is CBI.
- Target branch HEAD and source paths were inspected before this preflight.
- Target has no root AGENTS.md or AI-CONTEXT.md; project-specific onboarding/context has not been established.
- CBI is a static HTML/CSS/JavaScript application with separate app, homepage and privacy pages; no package.json or declared build/test scripts were present in the inspected repository tree.
- The app top bar Guide anchor currently contains text only; adjacent controls use inline SVG with the .i icon class.
- Existing app-only service-worker cache policy and shared home/privacy styles/scripts must remain unchanged during this task.

## Plan
1. Complete the scoped source audit across pages, assets, manifest, service worker, SEO files, README and GitHub Pages verification workflow. Classify findings by evidence/confidence and report unrelated issues without silently broadening the repair scope.
2. Re-fetch current CBI branch HEAD and app.html SHA immediately before the scoped SVG edit.
3. Add a small accessible inline SVG to the Guide link, reusing .i, preserving the visible Guide text, href, accessible name and responsive behavior.
4. Fetch the changed file back and validate HTML structure, SVG attributes, asset references and existing link behavior.
5. Run relevant browser/layout checks where available and separately verify Pages build, deployment and live state if triggered.

## Verification required
- Guide link still points to the homepage and retains its accessible label and visible text.
- SVG is inline, decorative to assistive technology, and uses the existing icon system.
- Existing app HTML, theme, file input, editor, preview, clipboard and external-link-confirmation behavior are unchanged.
- Audit evidence distinguishes confirmed issues from tentative observations.
- Report static source checks, browser checks, CI, deployment and public live verification separately.
