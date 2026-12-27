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

## Automatic production asset minification

For every authorised frontend change that affects browser-delivered HTML, CSS or JavaScript, agents **must ensure production assets are minified automatically as part of the project's build/release path**. Treat this as a required production step, not an optional cleanup or a one-time manual command.

1. Inspect the repository's actual build, deployment and asset-reference contracts first. Extend the existing build/bundler/CI minification stage when one exists.
2. When no suitable build stage exists, add the smallest deterministic project-local minification step and connect it to the authorised build/release workflow. Do not silently change the hosting provider, Pages source branch/root, published URL paths or deployment contract. When wiring a build would cross the user's authorised scope or cannot preserve deployment behavior, report the blocker instead of claiming minification is complete.
3. Minify the production HTML, CSS and JavaScript outputs that the browser actually receives, including inline CSS/JS only through a parser-aware HTML minifier. Do not minify documentation, tests, source maps, vendor code, already-minified files or non-browser source files indiscriminately.
4. Use maintained, language-aware tools rather than regular expressions or whitespace deletion:
   - JavaScript: [Terser](https://github.com/terser/terser) or the existing bundler's maintained minifier.
   - CSS: [cssnano with PostCSS](https://cssnano.github.io/cssnano/docs/introduction/) or the existing bundler's maintained CSS minifier.
   - HTML: [html-minifier-terser](https://github.com/terser/html-minifier-terser) or the existing HTML-aware build tool.
5. Keep canonical source files readable and reviewable. Write minified outputs to the configured build directory (commonly `dist/`) or the repository's established generated-asset destination; never overwrite maintained source files by default. Deploy the generated output only when the verified deployment contract expects it.
6. Pin build-tool versions and retain the project's lockfile. Make the build fail clearly if a required minifier fails. Avoid unpinned network-fetched `npx latest` commands in production.
7. Configure HTML minification deliberately: HTML minifier options are configurable and many are disabled by default. Preserve meaningful whitespace in text-sensitive elements, required comments, license/copyright notices, structured data, accessibility attributes, custom-element fragments and runtime-sensitive markup. Preserve source maps and legal comment banners when required.
8. Do not double-minify inputs or produce competing copies of the same asset. Keep asset names, import paths, cache headers, CSP/SRI hashes, manifest references and service-worker precache entries consistent with the generated output.

### Minification verification

Before calling the task complete:

- Confirm the release pipeline consumes the minified outputs rather than the readable source by accident.
- Parse/validate generated HTML, CSS and JavaScript; check every generated asset reference, module/import path, source-map URL, manifest and service-worker cache entry.
- Run the project's tests and a real-browser smoke/regression check against the generated production output at representative desktop and mobile widths. Confirm scripts, styles, navigation, forms and core product behavior still work.
- Compare source/output byte sizes and report the actual reduction. Never claim a performance gain from byte-size reduction alone.
- Fetch generated outputs back or inspect the build artifact; distinguish source committed, minification build passed, deployment succeeded and public live output verified.

If a static repository serves source files directly and no safe generated-output route exists, do not replace them in-place merely to meet this rule. First establish a reversible build/deployment path within the user's authority; otherwise disclose the blocker.

## Code optimization

Use the existing formatter, linter, compiler, bundler and language-specific tools. Keep maintained source readable. For browser-delivered HTML, CSS and JavaScript, follow the mandatory production minification procedure above.

Before consolidating or deleting code, prove equivalence and inspect side effects. Run focused tests and regression checks; compare size/performance where meaningful. If behavior cannot be verified, do not perform the optimization autonomously.

## SEO and static sites

Preserve canonical URLs, metadata, robots/sitemap directives, verification records, structured data and page-specific navigation. Check local links/assets. Where the project uses both sitemap.txt and sitemap.xml, retain its established order; Topt Studio sites conventionally list TXT first.
 
## Design knowledge

For research, trusted references, user feedback and reusable design principles, use docs/design-research-and-knowledge.md and docs/design-knowledge-base.md. Do not duplicate those rules here.
