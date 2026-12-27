# Reusable Engineering Lessons

This is a short collection of durable techniques, not a task history. Do not add commit SHAs, run IDs, deployment states or task-by-task summaries.

## Interface hierarchy

- Make product purpose and the primary action obvious. Remove unsupported claims, duplicate FAQs/actions, fake empty-state decoration and redundant containers.
- Keep decorative gradients and shapes behind content. Preserve readable surfaces and inspect the real foreground/background pair.
- Share page design systems where appropriate, but retain page-specific navigation and policy content.
- For two-sided footer rows, use a full-width grid such as minmax(0,1fr) auto and explicitly align the right-hand element.

## Shared frontend architecture

- Audit the existing CSS cascade and scripts before redesign. Consolidate duplicated overrides and event logic only when behavior is genuinely shared.
- Treat static asset moves as compatibility changes: update HTML/CSS/JS references, dynamic loaders, manifest entries and service-worker precache paths together. Preserve root worker scope.
- When a suitable brand SVG exists, derive only required favicon/PWA formats from that artwork. Do not create a second logo. Update cache versions with the assets they cover.

## Accessibility and verification

- Require complete light/dark themes with state parity; a theme toggle alone is insufficient.
- Use WCAG 2.2 AA contrast targets, but manually inspect gradients, transparency, images and overlays. Computed-color heuristics can be wrong.
- Use real browser screenshots across affected routes and responsive widths. Treat geometry findings as candidates until visually confirmed.
- Keep screenshots/reports as temporary CI artifacts; never capture private media or personal form values.

## Privacy and network accuracy

- Derive privacy disclosures from actual runtime behavior: local processing, browser storage, service-worker cache, third-party scripts, hosting and external services.
- Browser-local processing does not mean the whole site is offline or makes no network requests.
- Use accessible non-blocking status messages for recoverable errors. Distinguish offline state from individual request failure and provide a recovery path.

## Agent and GitHub operations

- A remote playbook link is not automatically loaded by an agent. Keep target-side entry points short and explicitly fetch central rules.
- Keep shared instructions centralized and project context minimal; do not duplicate manuals or store routine completion status in Markdown.
- A process exit is not an AI-agent success signal. Require a fresh run/pass-specific signal and verified context updates before post-repair checks.
- Preserve failed, successful, queued, pending and active workflow runs. Only superseded completed cancellations may be considered under strict release gates and a small deletion cap.
- Distinguish source commits, test results, deployments and live-site freshness; never infer one from another.

## Design knowledge retention

Durable, cross-project UI/UX principles belong in the central [design knowledge base](design-knowledge-base.md), supported by the [research and learning procedure](design-research-and-knowledge.md). Store only verified, reusable principles; keep product-specific preferences in the project's context and preserve the source and conditions behind each lesson.

## Static-site discovery

Where both sitemap.txt and sitemap.xml are used, preserve the project's established order. The Topt Studio convention is TXT before XML; verify the canonical URL before updating each project.
