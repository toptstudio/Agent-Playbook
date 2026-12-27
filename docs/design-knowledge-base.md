# Persistent Design Knowledge Base

A curated, reusable set of human-centred design principles for authorized Topt Studio work. This is a knowledge library, not a UI template. Apply each lesson in context, preserve product identity and check the linked source before relying on guidance that may have changed.

For source selection, research steps, feedback handling, and validation requirements, see [Design Research and Persistent Knowledge](design-research-and-knowledge.md).

## Core principles

### 1. Start with the person's goal

Make it clear what the product does, who it helps, what input or information is needed, what outcome to expect and which action starts the main task. Organize the interface around the person's goal rather than internal architecture or feature names.

**Use when:** planning a homepage, onboarding, tool, dashboard, form or task flow.

**Avoid:** vague hero copy, hidden prerequisites, competing primary actions and unexplained jargon.

**Evidence:** [Apple design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles), [NN/G usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/).

### 2. Design hierarchy as a path, not decoration

Typography, spacing, grouping, alignment, contrast, imagery and colour should make relationships and the next useful action understandable. Give each visual element a reason to exist. Strong visual character is welcome when it supports the product's purpose.

**Use when:** establishing art direction, page composition, component hierarchy or content density.

**Avoid:** decorative containers, badges, gradients, shadows or animations that compete with content or obscure the task.

**Evidence:** [Apple layout](https://developer.apple.com/design/human-interface-guidelines/layout), [Apple typography](https://developer.apple.com/design/human-interface-guidelines/typography), [NN/G minimalist design heuristic](https://www.nngroup.com/articles/ten-usability-heuristics/).

### 3. Make system state visible

Show users what the interface is doing and what happened after an action. Provide timely, specific feedback for loading, progress, selection, completion, failure and recovery. Do not use a success state for work that has not succeeded.

**Use when:** building uploads, processing, saving, navigation, search, form submissions and async actions.

**Avoid:** silent waits, fake progress, ambiguous icon changes and generic errors that hide the next step.

**Evidence:** [NN/G visibility of system status](https://www.nngroup.com/articles/ten-usability-heuristics/), [Apple design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles).

### 4. Preserve user agency and recovery

People should understand their options, retain control, and be able to back out or recover from mistakes where practical. Prevent errors with clear constraints and helpful defaults; explain errors in the user's language and identify a useful next step.

**Use when:** designing destructive actions, settings, forms, menus, navigation and multi-step tasks.

**Avoid:** trapping users in custom controls, surprising irreversible actions, blameful error copy or hidden exits.

**Evidence:** [NN/G usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/), [GOV.UK patterns](https://design-system.service.gov.uk/patterns/).

### 5. Reuse familiar patterns, adapt them to context

Established interaction patterns reduce learning effort when they match the user's mental model. Consistency should make behaviour predictable within a product, but it does not require identical appearance or layout across different products.

**Use when:** choosing navigation, inputs, dialogs, tabs, menus, notifications or common task flows.

**Avoid:** novelty that makes common actions harder, and copying a reference product without checking its audience, platform or constraints.

**Evidence:** [GOV.UK task patterns](https://design-system.service.gov.uk/patterns/), [Apple familiarity and consistency](https://developer.apple.com/design/human-interface-guidelines/design-principles).

### 6. Adapt the layout to the available space and context

Design for a range of viewport sizes, text lengths, orientations, input methods and content—not a short list of device mockups. Use flexible layout primitives and introduce breakpoints when the content needs them. Keep important actions reachable without horizontal page scrolling.

**Use when:** building responsive pages, multi-column layouts, navigation and media experiences.

**Avoid:** fixed device-specific widths, breakpoint-only thinking and shrinking desktop layouts until controls become cramped.

**Evidence:** [MDN responsive design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design), [Apple layout adaptability](https://developer.apple.com/design/human-interface-guidelines/layout).

### 7. Build accessibility into the design

Semantic structure, keyboard operation, visible focus, readable text, sufficient contrast, meaningful labels, alternative text and motion preferences are design requirements—not finishing touches. Apply the relevant WCAG criteria and supplement automated checking with human review.

**Use when:** creating or changing any interactive, visual or content interface.

**Avoid:** communicating meaning through colour alone, removing focus indicators, using unlabeled icon controls or assuming an automated audit proves usability.

**Evidence:** [W3C WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/), [Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/intro).

### 8. Treat content and errors as part of the interface

Labels, helper text, instructions, empty states, confirmation, validation and error recovery shape the experience as much as layout and colour. Write in language familiar to the intended audience and make the next step obvious.

**Use when:** writing product copy, form flows, error handling, file tools and service pages.

**Avoid:** internal jargon, unexplained technical errors, false certainty and messages that make users guess what to do next.

**Evidence:** [NN/G match between system and real world](https://www.nngroup.com/articles/ten-usability-heuristics/), [GOV.UK patterns](https://design-system.service.gov.uk/patterns/).

### 9. Use visual delight with intention

Distinctive illustration, motion, colour, texture, transitions and micro-interactions can create memorable product character. Their value comes from coherence, emotional fit and craftsmanship—not from quantity. Keep decoration subordinate to usability and performance.

**Use when:** defining brand character, communicating personality or clarifying a meaningful state transition.

**Avoid:** copying another brand's signature visuals, gratuitous animation, inaccessible contrast or effects that slow down the primary task.

**Evidence:** [Apple craft and delight principles](https://developer.apple.com/design/human-interface-guidelines/design-principles), balanced with [WCAG 2.2](https://www.w3.org/WAI/WCAG22/quickref/).

### 10. Heuristic review is a starting point, not user proof

Expert reviews can expose likely usability issues, but assumptions about real people should be tested with relevant users or reliable product evidence when authorized and feasible. Combine heuristic evaluation, browser checks, accessibility review and task-based observation where possible.

**Use when:** evaluating a substantial redesign, new interaction or high-impact flow.

**Avoid:** claiming that an interface is user-tested, universally intuitive or fully accessible based on a checklist or screenshot alone.

**Evidence:** [NN/G heuristic evaluation method](https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/), [W3C Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/intro).

## How this library grows

Add new entries only when a principle is durable, verified and reusable beyond one screen or one repository. Use the record structure in [the research procedure](design-research-and-knowledge.md). Prefer improving an existing principle over adding a near-duplicate.

Keep one-off brand choices, product-specific decisions and user preferences in the relevant project's context. Do not overwrite valid knowledge because a newer visual trend appears; record what changed, why the old guidance no longer applies and where the replacement is supported.
