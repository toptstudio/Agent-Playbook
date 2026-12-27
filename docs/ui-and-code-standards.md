# UI, Design and Code Standards

## Preserve before improving

- Inspect current branch/source before edits.
- Preserve working layout, copy, navigation, URLs, IDs, product behavior and privacy/security boundaries unless the user requests a change.
- Prefer the smallest targeted fix over a rewrite. Reuse existing design tokens, typography, spacing and interaction patterns.
- Remove duplicated controls/copy and decoration that obscures the main task. Do not add containers, dependencies or promotional claims without a clear purpose.

## Hierarchy and responsive layout

- Make purpose, accepted input, expected output and primary action clear early.
- Use one primary action; keep documentation links secondary. Use clear, familiar labels.
- Use a coherent type scale, readable line length (often 60–75 characters) and consistent spacing/grid.
- Build mobile-first with content-driven breakpoints, Grid/Flexbox and fluid sizing. Useful primitives include `minmax(0,1fr)`, `min()`, `max()` and `clamp()`.
- Check 320, 360, 390, 768, 1024 and 1440 CSS px as applicable. Prevent horizontal page scroll, collisions, clipped controls and unexpected wrapping.
- Sticky headers/TOCs must not hide anchors or keyboard focus. Preserve direct hashes, back/forward navigation and reduced motion.
- Two-sided footer rows should use a full-width grid such as `minmax(0,1fr) auto` and explicit right alignment.

## Visual layering and assets

- Keep gradients, rings and pseudo-elements behind meaningful content. Use `pointer-events:none` for non-interactive decoration.
- Label static illustrations as illustrative; never imply they show live application state.
- Use consistent SVG icon weight/spacing. Label functional icon-only controls and hide decorative SVGs from assistive technology.
- If a suitable brand SVG exists, use it as the only source for favicon/PWA exports. Derive only required formats; do not draw a second logo. Update HTML, manifest and service-worker cache together.
- Keep routes at the root when hosting/routing depends on them. When moving assets, update every consumer, dynamic loader and cached path in the same change; preserve root worker scope.

## Accessibility, themes and interaction

- Use semantic landmarks and native controls with meaningful names.
- Preserve visible keyboard focus, logical DOM/tab order, Escape/outside-click behavior and browser zoom.
- Light and dark themes must include surfaces, text, borders, accents, controls, overlays, status states and focus. Switching themes must not reset content, selection, progress or navigation.
- Target WCAG 2.2 AA text contrast: 4.5:1 normal text, 3:1 large text. Review non-text/focus contrast separately.
- Gradients, opacity, images and pseudo-elements require screenshot/manual inspection; computed-color sampling alone is not proof.
- Do not override native semantics with ARIA without a clear need.

## Network, privacy and errors

- Base privacy claims on actual code, storage, service-worker behavior, hosting and third-party integrations.
- Distinguish local processing from network-dependent actions. Local processing does not mean the whole site is offline or never makes requests.
- Give network actions understandable loading, success, failure, timeout and recovery states. Distinguish offline state from an individual failed request.
- Prefer non-blocking accessible status regions over modal alerts for recoverable errors. Never report success when a request failed or cached content is stale.

## CSS, JavaScript and performance

- Keep one source of truth for shared tokens/styles. Check cascade and specificity before removing overrides.
- Keep page scripts focused; initialize after required elements exist, fail safely when optional APIs are unavailable and avoid duplicate event handlers.
- Preserve hash/history behavior and use safe DOM APIs such as `textContent` for text.
- Keep maintained source readable. Remove only demonstrably unused code and meaningless status comments; preserve licences, TODO/FIXME, directives, security notes and API documentation.
- Avoid unnecessary UI libraries, fonts, images, requests and dependencies. Reserve media dimensions to reduce layout shifts.
- Generate minified production outputs only through a real build pipeline; never minify maintained source in place.

## Autonomous cleanup and optimization

When the user has authorized work in a repository, agents may independently apply focused, low-risk improvements discovered in the code they inspect. This includes removing verified duplicate logic/styles/markup, consolidating repeated behavior behind an existing shared abstraction, deleting code proven unreachable or unused, simplifying expensive operations, improving loading/performance and correcting clear accessibility or reliability defects. Do not refactor merely to reduce line count; measure duplication and preserve the project's established architecture.

Treat minification as a build optimization, not a source-editing style. Use the repository's existing minifier/bundler to generate production outputs when its build/release process expects them. Keep maintained source readable, preserve source maps when configured, retain required licences/copyright banners and verify generated output against source. Do not add a minification dependency or commit generated artifacts when the project does not already use that workflow.

For every optimization, inspect callers and side effects, preserve public APIs and user-visible behavior, run focused tests plus relevant regression checks, and compare output/size/performance where meaningful. If equivalence cannot be established, do not perform the optimization autonomously.

## SEO and static-site hygiene

Preserve canonical URLs, page titles/descriptions, robots/sitemap directives, verification metadata, structured data and page-specific navigation. Check local links/assets. Keep TXT sitemap before XML sitemap where that is the project's established convention.

## Evidence-based references

Use established guidance as evidence, not a template to copy:
- [Nielsen Norman Group usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) and [homepage usability](https://www.nngroup.com/articles/top-ten-guidelines-for-homepage-usability/).
- [MDN responsive design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design), [media queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries) and [CSS cascade](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Introduction).
- [Apple HIG layout](https://developer.apple.com/design/human-interface-guidelines/layout) and [typography](https://developer.apple.com/design/human-interface-guidelines/typography).
- [WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/) and [web.dev responsive design](https://web.dev/articles/responsive-web-design-basics).

Use product comparators for workflow inspiration only, not for copying their branding, upload model or unsupported claims.
