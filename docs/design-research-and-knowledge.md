# Design Research and Persistent Knowledge

## Mission

Build excellent, human-centred interfaces by combining verified UX knowledge, thoughtful visual craft, the product's own identity and evidence from real use. Design knowledge should compound across authorized Topt Studio repositories rather than disappear between tasks.

This is a working method, not a mandate to make every product look alike. A useful interface can also be expressive, distinctive, warm, playful or visually ambitious. Craft and originality matter, provided they serve the user's task and do not undermine clarity, accessibility or trust.

## When to load this system

For every meaningful website, product UI, UX, visual-design, navigation, interaction or responsive-layout task:

1. Read this procedure, [the persistent design knowledge base](design-knowledge-base.md) and [UI and code standards](ui-and-code-standards.md).
2. Read the target repository's agent instructions, current project context, relevant screens, assets, styles, components, routes and tests.
3. Reuse applicable lessons before researching them again. Research further when the problem is new, ambiguous, high-impact, disputed, dependent on changing platform guidance or explicitly asks the agent to learn.
4. Keep each project's brand, users, content, architecture and explicit preferences in view. Shared knowledge guides judgment; it does not override the latest user instruction or project-specific context.

A small isolated CSS or layout defect may need no new web research. A redesign, unfamiliar interaction, accessibility question or request to study design should trigger focused research. Do not browse merely to decorate an answer.

## Trusted research hierarchy

Choose the source type that matches the question. Prefer primary and accountable sources:

1. **Standards and public-interest guidance:** W3C/WAI, WHATWG, relevant official regulations and standards bodies. Use normative standards for requirements, and distinguish them from optional techniques.
2. **Official design systems and platform guidance:** Apple Human Interface Guidelines, Google Material Design, GOV.UK Design System, U.S. Web Design System, Microsoft Fluent and comparable maintained systems. Check the platform and product context before transferring a pattern.
3. **Usability and human-factors research:** Nielsen Norman Group, Baymard Institute, peer-reviewed research and published studies with a clear method, audience and date. Treat expert heuristics as evaluation aids, not proof that real users succeeded.
4. **Web-platform engineering references:** MDN, web.dev and official browser/platform documentation. Use these for current implementation capabilities and compatibility, not as a substitute for user research.
5. **Real websites, product examples and visual showcases:** study successful live products, award galleries and design portfolios for composition, art direction, typography, motion, storytelling and interaction ideas. Popularity, awards, screenshots, or visual polish alone do not prove usability, accessibility, conversion or suitability.

Do not treat search ranking, social engagement, AI-generated summaries, unsourced opinion posts or a single attractive website as authoritative evidence. Use community discussions as leads to investigate, not as standards.

## Research workflow

Before adopting a design recommendation:

1. **Define the problem.** Identify the user goal, key task, audience, content, device and input contexts, language/locale, brand direction, technical constraints and relevant privacy/accessibility needs.
2. **Find primary sources.** Search official documentation and reputable UX research. Open the original source rather than relying only on snippets or third-party summaries.
3. **Check freshness and scope.** Record the publisher, canonical URL, publication or last-reviewed date when available, standard/version, access date and the platform or user group the advice applies to. A recent article is not automatically better than a stable standard; an old article should not be assumed current for changing APIs.
4. **Cross-check important advice.** For a significant design decision, seek at least two independent credible sources where practical. A directly applicable normative standard may stand on its own for its requirements. When sources disagree, retain the disagreement and its context instead of inventing consensus.
5. **Classify the claim.** Mark it as a normative requirement, research-supported finding, expert heuristic, platform-specific recommendation, project observation, hypothesis or aesthetic preference. Do not present one category as another.
6. **Extract the principle.** Explain the user problem it addresses, why it helps, the conditions where it applies, its trade-offs and when it should not be used.
7. **Translate into an original solution.** Reinterpret the principle for the product's content, brand and architecture. Do not clone another site's layout, visual identity, copy, illustrations, proprietary assets or code. Respect licences and attribution requirements.
8. **Validate the result.** Test the actual implementation and user flow; do not stop at a research summary or attractive mockup.

## Design craft: make it human, not generic

Consider the complete experience, not just a component library:

- Establish a distinct visual direction that fits the product's purpose and audience.
- Compose clear hierarchy through typography, scale, spacing, alignment, contrast, shape, imagery, colour and deliberate negative space.
- Give the primary task prominence without making every element compete for attention.
- Use motion and micro-interactions to communicate state, causality or feedback; avoid decoration that delays or distracts.
- Make details feel considered: copy, icon consistency, empty states, focus states, transitions, loading, success, error and recovery states.
- Preserve recognisable brand character and original visual work. Reuse proven interaction patterns where they help people, but do not turn different products into the same template.
- Let accessibility, responsive behaviour, performance and content quality shape the art direction from the beginning, not as a final patch.

## Learn from user feedback and other repositories

User feedback is valuable design evidence. When a user corrects a layout, asks for a different interaction, points out visual awkwardness or praises a particular treatment:

1. Identify the actual friction or desired outcome behind the feedback.
2. Apply the explicit instruction to the current project first.
3. Ask whether the underlying lesson is transferable. A preference about one brand, page or task may be project-specific and must not be promoted into a universal rule.
4. Compare the lesson with trusted references and other verified examples when making a shared rule.
5. Persist a concise, generalized principle in the design knowledge base when it is durable and reusable. Keep project-only decisions in that project's context or decisions file.
6. Retain contrary evidence and conditions. Do not silently turn one user's correction into an absolute rule for every product.

When working in another repository under this playbook, agents may learn from its effective patterns, architecture, tests and explicit user guidance. Extract the reusable idea; do not import its identity, proprietary implementation or unrelated conventions. Respect that repository's own instructions, permissions, licensing, users and design system.

Never store raw prompts, private user information, personal data, credentials, private screenshots, form contents or unneeded conversation history in shared knowledge.

## Validation standard

Use the strongest checks available for the actual product and changed experience:

- Inspect real browser output, not only source code or static analysis.
- Check representative narrow, medium and wide viewports and test in-between widths where layouts change.
- Test keyboard-only navigation, visible focus, semantic labels, reading/order logic, Escape and recovery behaviour for custom controls.
- Check zoom/text resizing, orientation, touch/pointer input, reduced-motion preferences and light/dark themes when supported.
- Check contrast and non-text affordances against the applicable WCAG criteria. Automated audits help find issues but do not prove full accessibility or usability.
- Test loading, empty, success, error, offline/slow-network and long-content states when they exist.
- Check localisation, long strings and right-to-left layouts when the product supports them.
- Use heuristic review to find candidate problems, then validate important assumptions with real users or existing product evidence when authorized and feasible.
- Never claim human usability testing, accessibility conformance or a perfect score unless the corresponding work was actually performed.

## Persistent knowledge lifecycle

The canonical reusable design library is [design-knowledge-base.md](design-knowledge-base.md). It is version-controlled with the playbook so future agents can retrieve and improve it.

A useful entry should contain:

- **Principle:** a short, implementation-neutral rule.
- **Why it matters:** the user need or problem addressed.
- **Use when / avoid when:** the context and trade-offs.
- **Evidence:** credible source links and the date checked; distinguish standards, research, heuristics and examples.
- **Application notes:** practical implications for UI, content, accessibility, responsive behaviour or interaction.
- **Validation:** how to check that the pattern works.
- **Confidence and review:** evidence strength and whether guidance may have changed.

Keep the library curated. Add a lesson when it is durable, verified and reusable; merge equivalent entries instead of creating duplicates. If guidance becomes obsolete or is contradicted, mark it for review or supersede it with a reason and replacement. Do not delete established knowledge just to make the file shorter: check its references and migrate still-valid lessons first.

At the start of applicable work, agents must re-read the relevant procedure and knowledge entries. A repository knowledge file is durable external memory, not a change to model weights or a guarantee that every AI system has loaded the content. It persists because agents load it again and continue improving it.

## Starter source shelf

These sources were checked on 2026-12-27. Recheck their current versions, revision dates and scope when using them in a future task.

- [W3C WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/) — testable accessibility success criteria and supporting techniques.
- [W3C Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/intro) — explains criteria and notes that automated checks alone are not enough for all accessibility and usability questions.
- [Apple Human Interface Guidelines: Design Principles](https://developer.apple.com/design/human-interface-guidelines/design-principles) — purpose, agency, familiarity, flexibility, simplicity, craft and delight.
- [Apple HIG: Layout](https://developer.apple.com/design/human-interface-guidelines/layout) and [Typography](https://developer.apple.com/design/human-interface-guidelines/typography) — platform-specific hierarchy, adaptation and legibility guidance.
- [GOV.UK Design System: Patterns](https://design-system.service.gov.uk/patterns/) and [Components](https://design-system.service.gov.uk/components/) — task-focused, documented patterns and reusable components.
- [Nielsen Norman Group: 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) — expert evaluation heuristics; last reviewed 2024-01-30 when checked.
- [Nielsen Norman Group: How to Conduct a Heuristic Evaluation](https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/) — structured heuristic review method.
- [MDN: Responsive Web Design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design) — fluid layout, flexible grids, media queries and responsive media.
- [MDN: CSS Media Queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries) and [web.dev: Learn Design](https://web.dev/learn/design/intro) — web platform techniques and applied design learning.

This shelf is a starting point, not a closed list or permanent ranking. Add a new source only when its authority, relevance and maintenance can be explained.
