# Reusable Engineering Lessons

Keep only durable lessons that are not already fully specified by a canonical procedure. This is not a task history; do not add commit IDs, run IDs, deployment states or chat transcripts.

## Interface and visual quality
- Make the primary task obvious; remove unsupported claims, duplicate actions/FAQs and decorative containers without purpose.
- Keep decorative layers behind content and inspect real foreground/background pairs.
- Share design tokens and structure where behavior is genuinely shared; preserve page-specific navigation and policy content.
- Use full-width grid rows such as minmax(0,1fr) auto for aligned two-sided footer content.

## Frontend architecture
- Audit CSS cascade and scripts before redesign; consolidate overrides/listeners only when equivalence is clear.
- Treat asset moves as compatibility changes: update HTML/CSS/JS, dynamic loaders, manifests and service-worker precache paths together.
- When a suitable brand SVG exists, derive required favicon/PWA formats from it rather than creating a competing logo.

## Accessibility and privacy
- Verify light/dark state parity; a theme switch must not reset content, selection, progress or navigation.
- Computed contrast is not sufficient for gradients, opacity, images or pseudo-elements; inspect screenshots.
- Derive privacy disclosures from runtime storage, service-worker, advertising, hosting and third-party behavior. Local media processing does not mean the whole site is offline or request-free.
- Use accessible, non-blocking recovery messages; distinguish offline state from a single failed request.

## Operations
- A remote playbook URL is not automatically loaded; fetch relevant central rules explicitly.
- Preserve failed, successful, queued, pending and active workflow runs. Remove only strictly superseded completed cancellations under the workflow cleanup procedure.
- A process exit is not an agent success signal; require a fresh matching run/pass signal and verified context.
- Source commit, test result, deployment and fresh live content are distinct claims.

## Static-site discovery
Where both sitemap.txt and sitemap.xml exist, preserve the project's established order; verify each canonical URL.
