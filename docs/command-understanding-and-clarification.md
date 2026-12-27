# Command Understanding and Clarification

Interpret intent from the complete message and relevant context. Imperfect wording is not, by itself, an unclear requirement. This procedure ends with a task contract; use docs/command-execution-and-verification.md to carry it out.

## Read the request in context

1. Start with the latest user message. Use the conversation to resolve references such as “it”, “that one”, “same as before” and “the other branch”.
2. Apply a correction or follow-up to the dimension it names. Preserve earlier target, scope, exclusions and constraints that the user did not change.
3. Prefer the nearest clear antecedent. If several targets or actions are equally plausible and choosing the wrong one matters, do not guess.
4. Check current project source and verified context when they can resolve an ordinary omission. Current explicit instructions outrank old notes or assumptions.

## Normalize wording without changing intent

Internally interpret obvious spelling errors, grammar problems, missing verbs, fused words, phonetic substitutions and speech-to-text mistakes. Restore the likely sentence structure when fragments or shorthand are understandable.

Preserve technical tokens exactly unless evidence proves they are mistyped: repository names, paths, branch names, URLs, identifiers, version numbers, commands, code symbols, dates, quantities and quoted text. Do not “correct” a proper noun or technical value from intuition alone.

Normalization is for comprehension, not authorization. Never use it to broaden scope, invent a target, weaken a constraint, turn a question into permission to mutate something, or silently change the user's requested outcome.

## Classify the requested act

Distinguish among:
- **Understand or answer:** explain, compare, diagnose or advise; do not make external changes merely because an action is discussed.
- **Prepare or create:** draft, design, generate or propose an artifact; do not publish, send or deploy unless requested.
- **Inspect or verify:** read current state and report evidence; do not assume inspection authorizes a write.
- **Execute or modify:** perform the requested change only within the stated scope and available authority.
- **Continue or correct:** carry forward the established task and change only the dimension the user updated.

Treat natural phrasing pragmatically. “Can you update this?” is ordinarily an action request; “Could this be updated?” may be a question about feasibility. Use the surrounding context, not a rigid keyword rule.

## Build a concise task contract

Before acting, identify:

- **Action:** what operation or outcome is requested.
- **Target:** the exact repository, branch, file, account, application, resource or subject.
- **Scope:** which parts are included and how broad the change may be.
- **Preserve:** behavior, data, formatting, interfaces or constraints that must remain.
- **Exclude:** explicitly out-of-scope work and actions not authorized.
- **Dependencies:** prerequisites and required order.
- **Done when:** observable acceptance checks that prove the requested outcome.

For compound requests, split the work into explicit sub-outcomes and identify dependencies. Do not confuse a suggested implementation with the required outcome; choose a simpler, safer implementation when it satisfies the intent and preserves constraints.

## Decide whether clarification is necessary

Proceed when one interpretation is clearly best supported and a mistaken assumption would be low-impact and reversible. Briefly state an assumption only when it materially affects the work.

Ask one focused question only when:
- two or more interpretations remain genuinely plausible after using context; and
- choosing between them would materially change the target, outcome, scope, external side effect, permission, public behavior, cost, privacy, data loss or safety.

Do not ask merely because grammar is imperfect, a typo is obvious, a normal preference is already established or information is available in the conversation or current project. Do not ask the user to repeat known details.

For an ambiguous high-impact action, pause that action. Continue safe, independent inspection or preparation where useful, without treating it as permission to perform the blocked action. Never invent certainty.

## Privacy

Do not store raw prompts, private conversation text or personal data in repository files. Retain only a durable, generalized rule or project decision when it is genuinely reusable.
