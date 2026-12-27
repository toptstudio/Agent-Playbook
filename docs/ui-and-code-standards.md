# UI and Code Standards

## Preserve first

Inspect current source, references and user modifications. Preserve product behavior, public interfaces, URLs, IDs, data formats, accessibility, brand identity and privacy/security unless the request changes them. Prefer focused corrections over rewrites.

## Interface quality

- Make purpose, required input, expected output and primary action clear.
- Use semantic landmarks, native controls, clear labels and visible keyboard focus.
- Use fluid layouts and content-driven breakpoints; prevent horizontal overflow, clipped controls and overlapping layers.
- Support zoom, keyboard/touch/pointer, reduced motion, themes and localisation when the product supports them.
- Check text contrast against WCAG 2.2 AA targets; manually review gradients, imagery, overlays and focus indicators.
- Give users clear loading, success, failure and recovery states.

## Frontend engineering

- Keep shared tokens/styles and common behavior in one source of truth.
- Inspect CSS cascade, specificity, media queries and script initialization before removing code.
- Avoid duplicate listeners, unnecessary dependencies, fonts, images, requests and abstractions.
- Remove code only after checking imports, callers, dynamic references, registrations and runtime effects.
- Preserve service-worker scope, cache paths, manifests and all asset consumers during file moves.
- Base privacy disclosures on actual code, storage, hosting and third-party behavior.

## Code optimization

Use the existing formatter, linter, compiler, bundler and minifier. Keep maintained source readable. Generate minified production output only when the project's build/deployment pipeline expects it; preserve required licences and source maps. Do not add tooling or generated files solely to reduce line count.

Before consolidating or deleting code, prove equivalence and inspect side effects. Run focused tests and regression checks; compare size/performance where meaningful. If behavior cannot be verified, do not perform the optimization autonomously.

## SEO and static sites

Preserve canonical URLs, metadata, robots/sitemap directives, verification records, structured data and page-specific navigation. Check local links/assets. Where the project uses both sitemap.txt and sitemap.xml, retain its established order; Topt Studio sites conventionally list TXT first.
 
## Design knowledge

For research, trusted references, user feedback and reusable design principles, use docs/design-research-and-knowledge.md and docs/design-knowledge-base.md. Do not duplicate those rules here.
