# Reusable Design Principles

Use these as decision aids, not a template. Apply them in the context of the product's users, identity, content and constraints. Research details and evidence-quality rules live in docs/design-research-and-knowledge.md.

1. **Start with the user's goal.** Explain what the product does, what input is needed, what outcome to expect and the primary next action. Avoid vague value claims and hidden prerequisites.
2. **Make hierarchy meaningful.** Typography, spacing, alignment, contrast, shape and imagery should reveal relationships and guide attention. Remove decoration that competes with the task.
3. **Show system state.** Give timely, specific feedback for loading, progress, selection, success, failure and recovery. Distinguish a genuine offline state from an individual failed request. Never imply success before the work succeeds.
4. **Preserve user agency.** Make choices, consequences and exits understandable. Prevent avoidable mistakes and provide recovery where practical.
5. **Reuse familiar interactions, not generic appearance.** Predictable patterns reduce learning effort; adapt them to the product and platform rather than copying a reference site's identity.
6. **Design for real constraints.** Support fluid layouts, varied content, keyboard/touch/pointer input, zoom, themes, localisation and reduced motion where relevant.
7. **Treat accessibility as product design.** Use semantic structure, keyboard operation, visible focus, meaningful labels, sufficient contrast and appropriate alternatives. Automated checks do not prove conformance.
8. **Make content and recovery part of the interface.** Labels, instructions, empty states and errors should use familiar language and make the next step clear.
9. **Use delight with restraint and craft.** Distinctive illustration, motion, colour, texture and micro-interactions can create character when they serve meaning, emotion or feedback without slowing the main task.
10. **Heuristics are not user proof.** Expert review finds likely problems; validate important assumptions with real user evidence when authorized and feasible.
11. **Measure intentional geometry.** Check centering, symmetry and spacing against the correct parent while preserving optical balance; exact implementation checks live in docs/ui-and-code-standards.md.
12. **Protect typographic clarity.** Keep role hierarchy, glyph spacing and responsive text readable; exact text-spacing resilience checks live in docs/ui-and-code-standards.md.
13. **Compare adjacent colors.** Check text against its actual surface and meaningful boundaries against adjacent colors; exact contrast rules live in docs/ui-and-code-standards.md.
14. **Learn from evidence, not anecdotes.** Record reusable lessons with conditions, source, confidence, severity, disposition and validation. Use the finding lifecycle in docs/automated-ui-audit-and-repair.md; a scanner flag or screenshot preference is not proof or a universal rule.
15. **Separate color roles.** A bright brand color that works for a filled action may fail as small text or an outline on a light surface. Use distinct accent-fill, accent-text and control-boundary tokens where necessary, and test each against its immediate rendered neighbor; exact thresholds live in docs/ui-and-code-standards.md.

## Reusable layout pattern

For a two-sided footer or action row where the content side should take remaining width and the control should stay aligned at the outer edge, a grid such as `minmax(0, 1fr) auto` can prevent text and actions from fighting for space. Verify wrapping and alignment at narrow widths; this is a useful pattern, not a universal layout rule.

Keep new lessons only when they are durable, evidence-backed and reusable. Merge semantically equivalent guidance and preserve conditions and contrary evidence.
