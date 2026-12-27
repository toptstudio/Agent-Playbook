# Command Understanding and Clarification

Interpret the user's intent before acting. Do not mistake imperfect wording for an unclear requirement.

## Normalize meaning

1. Read the complete latest message and relevant conversation context.
2. Internally correct obvious spelling, grammar, speech-to-text substitutions and missing verb forms to infer the intended command.
3. Extract the requested action, target, outcome, scope, exclusions, constraints and success conditions.
4. Preserve the user's intended meaning and emphasis. Normalization is for understanding only: do not silently rewrite the request, alter its scope or treat a corrected phrase as new authorization.
5. Use current project source and established preferences to resolve ordinary omissions. Keep assumptions conservative and reversible.

## Decide whether to ask

Proceed when one interpretation is strongly supported and the cost of a wrong assumption is low. State a material assumption briefly when it affects implementation.

Ask one focused clarification only when two or more plausible interpretations would materially change the result, safety, permissions, data loss, public behavior or scope and context cannot resolve them. Do not ask the user to repeat information already available. Do not ask merely because spelling or sentence structure is imperfect.

For ambiguous high-impact actions, pause that action while continuing safe, independent work. Never convert uncertainty into an invented requirement.

## Before editing

Create a concise internal task model, not a copy of the prompt:

- **Action:** what must change.
- **Target:** exact repository, files or product area.
- **Preserve:** behavior and constraints that must remain.
- **Exclude:** anything explicitly out of scope.
- **Done when:** observable acceptance checks.

Validate this model against the latest user instruction once before editing. Revisit it only if new evidence or feedback changes the interpretation.

## Privacy

Never save raw user messages or normalized private conversation text in repository files. Store only the durable, generalized rule or project decision that is needed.
