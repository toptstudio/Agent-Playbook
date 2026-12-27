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

## Mathematical layout and type checks

- Measure alignment in the correct parent box. For intentionally centered elements, compare geometric centers and target a settled difference within 1 CSS px; use screenshot review for optical centering. For deliberately mirrored layouts, compare both outer margins, column widths and gaps. Do not force symmetry on compositions intended to be asymmetric.
- Use consistent spacing tokens (a 4px/8px rhythm is a starting point), CSS Grid/Flexbox and fluid constraints. Avoid piles of arbitrary offsets or fixed heights that break when text wraps.
- Establish a role-based type scale. Resize oversized or undersized text proportionally to restore hierarchy; do not shrink everything globally. Check actual font metrics, kerning, line-height, tracking, word spacing, baseline and long-string wrapping.
- Keep characters and lines visibly distinct. Body text commonly uses a 1.4–1.6 line-height; use comfortable line lengths and avoid negative tracking that causes collisions. Check labels, buttons, badges and headings at narrow widths and zoom.
- Preserve WCAG 1.4.12 text-spacing overrides without loss of content/functionality: line-height 1.5, paragraph spacing 2em, letter spacing 0.12em and word spacing 0.16em. These are override test values, not a default style to impose on all scripts.

## Color and surface checks

- Compare text with its immediate rendered background: card text against the card, not the page. Check the card surface against its parent separately.
- Calculate WCAG relative-luminance contrast: normal text 4.5:1, large text 3:1, meaningful control boundaries/states and graphical objects 3:1 against adjacent colors.
- When card/page fills are close, add purposeful separation through a visible edge, shadow, spacing or a sufficiently distinct surface. If a border is essential to identify a control/component, its adjacent-color contrast must meet the 3:1 requirement. Decorative surface fills do not each need an arbitrary contrast threshold.
- Composite alpha, overlays and gradients using the actual final background. Inspect screenshots in both themes; computed token values alone are insufficient.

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
