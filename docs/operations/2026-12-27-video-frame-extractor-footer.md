# Temporary Repository Preflight

- Target repository: toptstudio/Video-Frame-Extractor
- Target branch: vf
- Prepared: 2026-12-27
- Authorized scope: Correct the public homepage and privacy-page footer alignment so the product title and tagline remain on the left while the copyright sits at the top-right edge; adjust responsive layout and verify the result.
- Explicit exclusions: Do not modify Agent-Playbook beyond this temporary preflight record; do not change other repositories, app behavior, feature copy, SEO metadata, privacy text, branding outside the requested footer, or deployment configuration.

## Verified constraints
- User explicitly authorized work in the separate Video Frame Extractor website repository.
- Target is public repository toptstudio/Video-Frame-Extractor, branch vf; permission and HEAD were verified.
- Target has no root AGENTS.md, AI-CONTEXT.md, CLAUDE.md or GEMINI.md.
- Existing public-page footer is shared structurally by index.html and privacy.html and uses assets/css/site.css.
- Previous change placed the copyright inside the left brand block; this did not satisfy far-right alignment.
- Follow the central Agent Playbook UI standards and browser UI audit procedure.
- Preserve footer links, product title, tagline, existing icon, page-specific navigation and mobile usability.
- Technical alignment reference: MDN flexbox alignment and auto margins; use a two-column grid for explicit left/right regions and a stacked mobile layout.

## Plan
1. Make and fetch back this preflight record on the central AI branch.
2. Recheck target branch HEAD and exact file SHAs; move copyright back into a dedicated right-side region and use a two-column footer grid with responsive stacking.
3. Validate the DOM structure, CSS cascade and layout rules; run browser checks at 320, 360, 390, 768, 1024 and 1440 CSS px if a browser engine is available; fetch all changed files back.
4. Remove this temporary preflight record from the central AI branch and fetch back the deletion.

## Verification required
- Copyright is a separate footer item, top-aligned and flush with the right edge of the footer content container on desktop.
- Product title and tagline remain left-aligned in their own block.
- Existing footer links remain available without overlap.
- Narrow layouts stack in a readable order and do not overflow.
- Static checks and real-browser checks are reported separately; deployment/live-site status is verified separately if possible.
