# Design Research and Persistent UX Knowledge

Use this procedure for meaningful website, product UI, UX, interaction, navigation and responsive-design work. For a trivial isolated defect, reuse the knowledge base and project conventions without unnecessary browsing.

## Research sources

Prefer evidence in this order:

1. Standards and public-interest guidance: W3C/WAI, WHATWG and applicable standards bodies.
2. Maintained official design systems: Apple HIG, Material Design, GOV.UK, USWDS, Fluent and equivalent platform guidance.
3. Usability research: Nielsen Norman Group, Baymard and peer-reviewed studies with identifiable method, audience and date.
4. Platform engineering references: MDN, web.dev and official browser documentation.
5. Live products, portfolios and award galleries for visual inspiration only.

Open original sources, check current versions/dates and applicability. Popularity, awards, screenshots, search snippets and AI summaries are not proof of usability. Label evidence correctly: standard requirement, research finding, expert heuristic, platform convention, project observation, hypothesis or aesthetic preference.

## Design workflow

1. Define the user, task, content, context, devices, input methods, brand and technical constraints.
2. Load the relevant principles from docs/design-knowledge-base.md and inspect the target's existing UI, content, assets, architecture and user flows.
3. Research unfamiliar or high-impact questions; cross-check significant recommendations with independent credible sources where practical.
4. Extract the user need, principle, conditions and trade-offs. Adapt the insight into an original design; do not clone another brand's identity, copy, assets or proprietary implementation.
5. Build a coherent visual direction, then check its geometry, type rhythm, color relationships and hierarchy mathematically before visual review.
6. Validate the actual experience with browser inspection, responsive checks, keyboard/focus, semantic controls, themes, zoom, text-spacing overrides, reduced motion, contrast and relevant loading/error/empty states.
7. Use heuristic review as a diagnostic, not proof of usability. Claim user testing or accessibility conformance only when actually established.

## Measurable visual review

Apply the exact geometry, typography, spacing and adjacent-color checks in docs/ui-and-code-standards.md; that file is the single source for implementation thresholds. The design research process should identify which relationships are intentional, which measurements matter and where human visual judgment is still required.

Use mathematics to expose misalignment, inconsistent rhythm, clipping and weak hierarchy—not to force symmetry, a golden ratio or identical dimensions onto every product. Geometric centering is a diagnostic; optical balance, reading order, content and visual mass still matter. Inspect actual font rendering and the final composited colors. Treat automated findings as candidates until the rendered experience is reviewed.

## Trusted starting points

- W3C WCAG 2.2 Quick Reference: https://www.w3.org/WAI/WCAG22/quickref/
- WCAG 1.4.12 Text Spacing: https://www.w3.org/WAI/WCAG22/Understanding/text-spacing
- WCAG 1.4.11 Non-text Contrast: https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast
- WCAG 2.5.3 Label in Name: https://www.w3.org/WAI/WCAG22/Understanding/label-in-name
- WAI-ARIA APG Disclosure Pattern: https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/
- MDN WAI-ARIA Basics: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility/WAI-ARIA_basics
- MDN prefers-reduced-motion: https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
- Apple Design Principles: https://developer.apple.com/design/human-interface-guidelines/design-principles
- Apple Typography: https://developer.apple.com/design/human-interface-guidelines/typography
- Apple Layout and Typography: https://developer.apple.com/design/human-interface-guidelines/layout
- GOV.UK Design System: https://design-system.service.gov.uk/
- Nielsen Norman Group usability heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/
- MDN Responsive Design: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design
- web.dev Design: https://web.dev/learn/design/intro

Recheck guidance at point of use; this list is a starting point, not a permanent ranking.
