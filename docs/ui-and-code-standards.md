# UI, Design and Code Standards

## Preserve before improving

- Inspect the current implementation before changing it.
- Keep the working layout, copy, navigation, URLs, IDs and behaviour unless the request calls for a change.
- Prefer a targeted CSS or markup patch over a wholesale rewrite.
- Reuse the project's existing design tokens, typography, radii, spacing and interaction patterns.
- When matching two pages, compare the actual shared CSS and structure rather than approximating from memory.

## Responsive layout

- Test wide desktop, tablet, 390px mobile and 360px compact mobile.
- Prevent header controls, navigation, logos and footer text from colliding or wrapping unpredictably.
- For two-sided footer rows, use a full-width layout and explicit right alignment for the right item. Example:

```css
.footer-title-row {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  align-items: baseline;
  gap: 16px;
  width: 100%;
}
.footer-copyright {
  justify-self: end;
  text-align: right;
  white-space: nowrap;
}
```

- At compact widths, reduce type and gap thoughtfully; if content cannot fit, allow a deliberate stacked layout rather than visual collision.

## Visual layering

- Keep decorative gradients, circles, rings and pseudo-elements behind meaningful content.
- Decorative layers must not overlap labels, buttons or status text in a way that reduces legibility.
- Use `pointer-events:none` for non-interactive decoration where appropriate.
- Give important cards sufficient opaque or translucent backgrounds to separate text from decoration.
- Keep illustrative content explicitly identified as illustrative; do not imply a static diagram reports live application state.

## Icons and SVG

- Use a consistent icon family, stroke weight, line caps and rounded joins.
- Use SVG paths for crisp checkmarks and action icons rather than text glyphs where fidelity matters.
- Provide clear internal padding and avoid detail that disappears at 16–24px.
- Mark decorative SVGs `aria-hidden="true"`; label functional icon-only buttons.
- When creating a favicon family, keep the vector source and raster exports visually consistent, include 96px favicon, ICO, Apple touch icon, 192px and 512px app icons, plus maskable icon when needed.
- Update `manifest.webmanifest`, HTML icon references and service-worker cache together. Use versioned URLs or a deliberate cache invalidation strategy.

## Accessibility and interaction

- Use semantic elements (`nav`, `header`, `main`, `footer`, `button`, `a`, `details/summary`) and meaningful labels.
- Preserve keyboard focus visibility, Escape/outside-click behaviour where applicable, and reduced-motion settings.
- Do not add ARIA roles that change native semantics without a real need.
- Maintain readable text contrast in light and dark themes.

## SEO and static-site hygiene

- Preserve canonical URLs, descriptions, robots directives, verification metadata, structured data and page-specific titles.
- Keep sitemap entries in the intended order where requested; for the known Topt Studio pattern, place the TXT sitemap before the XML sitemap.
- Confirm links and assets are local/valid and do not add duplicate calls to action or duplicate nav entries.

## Code hygiene

- Follow the local language, formatting and naming conventions.
- Avoid duplicated CSS rules and stale responsive overrides.
- Keep JavaScript small, scoped and defensive around browser storage and optional APIs.
- Do not add dependencies for a small static-site requirement without a clear reason.
- Run the project's existing checks and inspect the final diff for accidental changes.
