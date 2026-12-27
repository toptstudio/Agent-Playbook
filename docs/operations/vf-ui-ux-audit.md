# Temporary Repository Preflight

- Target repository: toptstudio/Video-Frame-Extractor
- Target branch: vf
- Prepared: 2026-12-27
- Authorized scope: Audit the public website and current source; correct confirmed UI/UX, accessibility, responsive, spacing and color-contrast defects; make low-risk, evidence-backed improvements while preserving the product's existing identity and behavior.
- Explicit exclusions: Do not alter browser-local media processing, locale/RTL behavior, public URLs, PWA/service-worker scope or cache behavior, output formats/downloads, privacy/security behavior, advertising/monetization, or the intentional app-page noindex policy. Avoid unrelated redesigns, migrations, new dependencies and destructive changes.

## Verified constraints
- The target's default branch is `vf`; current source has no repository-level AGENTS.md, AI-CONTEXT.md or workflow directory.
- The project README and central project context require local-only video processing, preservation of language/RTL support, theme and locale preferences, navigation, output formats, downloads and app-only offline scope.
- The live crawl returned HTTP 200 for the homepage, app and privacy routes; it found no broken internal links, missing titles, missing meta descriptions or images missing alt text.
- The app's `noindex,follow` is consistent with its exclusion from the sitemap and is intentionally out of scope.
- Lighthouse reports accessible-name mismatches for the visible homepage brand link and app upload target. Source confirms mismatched aria-label text.
- Source contains invalid `NaNs` reduced-motion CSS values and a continuously animated spinner in the reduced-motion override.
- Source and computed contrast checks show weak control-border contrast and a light-theme accent reused for small text/icons. Use separate control-boundary and text-accent roles without changing primary button fills.
- The homepage's high performance and accessibility summary scores coexist with detailed name-mismatch warnings; use detailed audit evidence and standards rather than relying on aggregate scores alone.

## Plan
1. Correct verified accessible names and states for the brand, upload area, language disclosure and remove-video action; repair reduced-motion CSS.
2. Refine app control-border and text-accent tokens while preserving the brand's filled accent and decorative dividers.
3. Validate code and references, fetch committed files back, then repeat the live route and Lighthouse checks. Report static, live, browser and deployment evidence separately.

## Verification required
- Recheck target branch head and changed-file SHAs before writing; use a non-force expected-head update.
- Run relevant syntax/static checks and any existing project tests without adding dependencies.
- Recheck responsive/accessibility findings and mobile/desktop Lighthouse after the new revision is live.
- State any manual browser interaction or visual screenshot checks that cannot be performed.
