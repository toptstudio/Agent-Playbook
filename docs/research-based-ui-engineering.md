# Research-Based UI and Frontend Engineering Playbook

This is the actionable research baseline for redesigning Topt Studio websites and browser tools. It combines established usability/accessibility guidance, browser/platform documentation and task-specific comparator research. It does not claim a design will go viral or that a copied style is universally loved.

## Research sources

### UX research and visual design
- Nielsen Norman Group — 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/ (reviewed January 30, 2024). Apply visibility of system status, familiar language, user control, consistency, error prevention, recognition over recall and minimalist presentation.
- NN/g — Top 10 Guidelines for Homepage Usability: https://www.nngroup.com/articles/top-ten-guidelines-for-homepage-usability/. Make purpose and main task clear; use descriptive links; show meaningful product examples; do not let decoration compete with content.
- NN/g — 5 Principles of Visual Design in UX: https://www.nngroup.com/articles/principles-visual-design/ (reviewed September 1, 2026). Use scale, visual hierarchy, balance, contrast and Gestalt relationships.
- NN/g — Aesthetic and Minimalist Design: https://www.nngroup.com/articles/aesthetic-minimalist-design/. Every interface element competes for attention; retain detail only when it adds information value.
- Baymard Institute — Homepage and Category Navigation: https://baymard.com/research/homepage-and-category-usability. Use clear labels, predictable grouping and mobile discovery. Ecommerce findings are reference evidence, not a direct benchmark for a browser utility.

### Platform and frontend engineering
- Apple HIG — Typography: https://developer.apple.com/design/human-interface-guidelines/typography. Maintain readable type, restrained type families, clear hierarchy and adequate weight/contrast.
- Apple HIG — Layout: https://developer.apple.com/design/human-interface-guidelines/layout. Keep spacing consistent and use a coherent grid.
- MDN — Responsive Design: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design. Use fluid content, modern layout primitives and content-driven breakpoints.
- MDN — Media Queries: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries. Adapt to viewport and device features, not named device models.
- MDN — CSS Cascade: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Introduction. Understand cascade order/specificity and avoid layering overrides without a source of truth.
- web.dev — Responsive Web Design Basics: https://web.dev/articles/responsive-web-design-basics. Start with the smallest layout, use Grid for two-dimensional structure and Flexbox for one-dimensional alignment, avoid horizontal page scroll and constrain media to its container.
- web.dev — Accessible Responsive Design: https://web.dev/articles/accessible-responsive-design. Preserve zoom/reflow, use relative sizing, keep DOM/tab order aligned with visual order and size touch controls comfortably.
- web.dev — CSS for Web Vitals: https://web.dev/articles/css-web-vitals. Prevent layout shifts, reserve media dimensions and keep rendering stable.
- Google Search Central — Core Web Vitals: https://developers.google.com/search/docs/appearance/core-web-vitals. Field targets are LCP within 2.5 s, INP below 200 ms and CLS below 0.1 at the 75th percentile. Do not claim these without actual measurement.
- W3C — WCAG 2.2 Quick Reference: https://www.w3.org/WAI/WCAG22/quickref/. Review keyboard/focus, contrast, reflow at 320 CSS px, non-text contrast and target size. WCAG 2.2 SC 2.5.8 has a 24×24 CSS px minimum with exceptions; 44–48 px is a comfortable design target, not the normative minimum.

### Video-to-frame workflow comparators
- EZGIF — Video to JPG: https://ezgif.com/video-to-jpg. Study its visible sequence of choose file, range/FPS settings, preview and ZIP output, not its visual styling.
- Clideo — Video to Image Sequence: https://clideo.com/video-to-image-sequence. Its public instructions show a short add-video, choose extraction interval/rate, export and preview/download flow.
- These are task-flow references only. Do not copy their brand, upload model or claims. VF's local processing is a defining distinction.

## Actionable design rules

1. First-screen clarity: communicate what the tool does, accepted input, generated output, primary action and key privacy distinction.
2. One primary action: make Open the tool the clearest CTA. Keep documentation links secondary.
3. Real workflow preview: show a useful frame strip/timeline illustration. Label static visuals as illustrative; never imply they are live.
4. Hierarchy over decoration: title, concise lead, main action, a few high-value facts, then the guide. Avoid nested card piles, excessive badges, redundant CTAs and overlays that compete with text.
5. Shared system, page-specific content: homepage/privacy page share tokens, typography, header, nav, buttons, TOC and footer. Privacy keeps policy-only navigation and content.
6. Typography: one UI sans family, restrained type scale, readable body text, line length around 60–75 characters, strong contrast and relative units.
7. Responsive: start mobile-first; use minmax(0,1fr), min(), max(), clamp(), Grid and Flexbox. Let content decide breakpoints. Test 320, 360, 390, 768 and wide desktop; prevent page-level horizontal scrolling.
8. Navigation: concise desktop links; contained/wrapping mobile nav; sticky header/TOC must not hide anchors or focus. Preserve direct hash, back/forward and reduced-motion behavior.
9. Accessibility: one main landmark, labelled nav, logical headings, visible focus, meaningful accessible names, non-color state cues and no forced zoom restrictions.
10. Performance: no unnecessary UI libraries; no image assets without task value; reserve dimensions; avoid layout shifts; do not minify readable source without need.
11. Privacy accuracy: derive all claims from current code and integrations. Separate local processing, browser storage, third-party code, host/provider processing and email contact. Never imply local video processing means the entire website is offline or makes no network connections.

## CSS engineering rules

- Use one shared stylesheet for pages sharing a design system when appropriate.
- Keep tokens in one root section. Organize reset/base, shared layout, navigation, components, page-specific sections and responsive rules.
- Avoid multiple late-added refinement style blocks. Remove superseded declarations and keep one source of truth.
- Avoid unnecessary important declarations; keep specificity predictable.
- Prefer mobile-first styles and a small number of content-driven breakpoints.
- Use custom properties for colors, spacing, radii, shadows and widths.
- Keep decoration behind content with deliberate stacking and pointer-events none.
- Respect reduced motion and print.
- Use focus-visible and ensure sticky UI does not hide anchors.

## JavaScript engineering rules for editorial pages

- Keep page scripts focused on navigation; do not mix application extraction logic into guide/privacy pages.
- Initialize after required elements exist; optional elements should fail gracefully.
- Use small named helpers and avoid duplicated logic across pages. A shared site.js is appropriate only when it materially simplifies maintenance without adding deployment risk.
- Use requestAnimationFrame to coalesce scroll/resize work; use passive scroll listeners.
- Use ResizeObserver only for elements whose sizes can change; observe appropriate elements.
- Preserve direct hash links and History API back/forward behavior.
- Respect reduced motion for smooth scrolling.
- Validate every TOC anchor resolves to a unique ID. Native links should still work when scripts do not run.
- Prefer textContent over innerHTML for text; construct nodes safely when needed.

## Release checklist

### Structure and visual
- [ ] Purpose, primary CTA and privacy claim visible in first viewport.
- [ ] Shared page tokens/components consistent.
- [ ] No needless cards, borders or duplicate CTAs.
- [ ] Headline, line length and section spacing readable.
- [ ] Product workflow visual meaningful and not fake live state.
- [ ] Footer/navigation align on desktop and mobile.

### Responsive and accessibility
- [ ] Layout reflows at 320 CSS px without two-dimensional page scrolling.
- [ ] Header, TOC, footer and controls do not collide.
- [ ] Keyboard focus visible and not hidden by sticky UI.
- [ ] Anchor offsets account for sticky header/TOC.
- [ ] Reduced-motion respected.
- [ ] Contrast and touch target sizes reviewed.

### Logic and code
- [ ] No broken anchors or duplicate IDs.
- [ ] TOC links, back/forward and direct hash work.
- [ ] FAQ native disclosure remains intact.
- [ ] CSS rules consolidated; no duplicate refinement layers.
- [ ] JS syntax and shared navigation logic checked.
- [ ] Privacy claims match app scripts, local storage and service worker.

### Release
- [ ] Fetch changed files back.
- [ ] Run available HTML/CSS/JS validation.
- [ ] Review diff and changed-file scope.
- [ ] Wait for matching deployment success.
- [ ] Check live pages with cache-busting requests; retry stale output up to three total attempts.
- [ ] Never claim browser visual QA unless a real browser/screenshot was inspected.


## Automated browser verification and theme parity

For any meaningful UI change, use a browser automation runner when available. Playwright's official Python screenshot, device emulation, accessibility and screenshot-comparison documentation is the reference for capture and deterministic viewport testing:
- https://playwright.dev/python/docs/screenshots
- https://playwright.dev/docs/emulation
- https://playwright.dev/docs/accessibility-testing
- https://playwright.dev/docs/test-snapshots

Require complete dark and light themes, not a body background toggle. Define semantic tokens for page/surfaces, text/muted text, borders, accents, interactive/focus/disabled states, form controls, overlays and status colors. Check both values and representative computed foreground/background pairs in both modes. Keep state parity: theme changes must not reset content, navigation, selection, progress or form state.

Use WCAG 2.2 AA contrast minima for text: 4.5:1 for normal text and 3:1 for large text. Deque's axe-core rule notes that gradients, pseudo-elements, transparency and occlusion can make contrast difficult to determine automatically; those cases require screenshot/manual review. Sources:
- https://www.w3.org/WAI/WCAG22/quickref/
- https://dequeuniversity.com/rules/axe/4.14/color-contrast

Capture at least 320, 360, 390, 768, 1024 and 1440 CSS px for every affected route and theme when practical. Record horizontal overflow, suspicious clipped content, interactive overlap, sticky/fixed collisions, broken anchors, missing accessible names, console/page errors, failed/HTTP-error requests and supported performance timing signals.

Treat layout/overlap heuristics as candidate findings, not definitive defects. The real screenshot and visual inspection remain necessary for gradients, layered UI, pseudo-elements and complex stacking. Store captures and technical reports as local/CI artifacts outside source control by default.

A bounded AI-assisted repair loop is appropriate for non-trivial findings: baseline -> sanitized agent task -> wait for a fresh, matching success signal -> post-repair verification -> next pass or stop. Require a central playbook commit fetched back before accepting the signal. Limit retries and never run verification while the agent is editing.
