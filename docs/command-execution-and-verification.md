# Command Execution and Verification

Use this procedure after docs/command-understanding-and-clarification.md has produced a clear task contract. It governs how authorized work moves from intent to a verified result; it does not grant permissions or replace specialized procedures.

## 1. Establish the execution boundary

Before taking action, confirm from the task contract and current evidence:

- The exact target and current state.
- The requested outcome and observable acceptance checks.
- Which operations are read-only, reversible writes or high-impact/irreversible side effects.
- The user's authorization, repository or service policy, and the actual capabilities available in this session.
- What must be preserved and what must not be touched.

A connected account's technical permission is not, by itself, user authorization. Do not infer permission to publish, send, purchase, delete, deploy, merge, change access, expose data or affect production from a request to inspect, draft, recommend or prepare. Follow the relevant safety gate for high-impact actions. When authorization is absent or ambiguous, stop that mutation and continue only safe independent work.

## 2. Discover the correct capability

1. Prefer the user's requested application, connector or source of truth. Use a specialized procedure or installed skill when it applies.
2. Inspect the exact tool/action description and input schema before calling it. Use only documented action names, fields, identifiers and argument shapes.
3. Confirm that the action actually supports the requested operation. Do not invent an API, simulate success, or silently substitute another account, provider or service.
4. Read the current resource before changing it. Check relevant callers, dependencies, versions, references and constraints.
5. If a required capability is unavailable, state the limitation and the safest supported alternative. Do not claim an action was performed through a tool that cannot perform it.

For GitHub operations, follow docs/github-command-patterns.md. For UI/code work, use the applicable standards, project tests and browser-audit procedure. For deployment, use docs/deployment-and-live-verification.md.

## 3. Plan the smallest complete sequence

Translate the acceptance checks into a short ordered plan. Include prerequisites, dependencies, expected outputs and verification for each consequential step.

- Prefer the minimum change that satisfies the full request.
- Group independent read-only lookups when doing so is safe and useful.
- Run dependent operations in order. Serialize writes to the same file, branch, record or resource.
- Recheck current state immediately before a consequential write.
- Do not expand into unrelated cleanup, redesign, migration, dependency changes or additional side effects.
- For substantial work, give the user a brief plan and meaningful updates when there is a durable finding or a material blocker. Avoid filler status messages.

If new evidence changes the target, safety or scope, revisit the task contract before proceeding. A follow-up normally changes only the dimension it names; retain all other constraints.

## 4. Execute with state and failure awareness

Use exact, freshly verified identifiers and current versions. Respect concurrency controls, permissions, rate limits, confirmation requirements and project conventions. Preserve unrelated or concurrent work.

Treat tool results as evidence, not as assumptions:
- Read the returned status and relevant structured fields.
- Check that the result refers to the intended target and operation.
- Do not equate a queued, accepted or pending operation with completion.
- Keep successful independent steps; do not repeat them just because another step failed.
- Do not make a second write merely because the first response timed out or was unclear. Read the resource first to determine whether the write took effect.
- On a stale-version or conflict response, refresh the current state and reconcile the intended change. Never replay a stale write.
- Retry a read after a likely transient failure only when useful and bounded. Retry a write only after checking its state and establishing that retrying is safe and authorized.
- On permission, authentication or policy failure, stop. Do not evade it by switching identities, credentials or tools.
- On schema or validation errors, re-check the actual action schema and correct the arguments; do not guess fields or repeatedly submit an invalid call.
- If a requested outcome is only partly possible, preserve completed work, isolate the remaining blocker and report the partial result accurately.

Stop before proceeding when the observed target differs materially from the task contract, an unexpected destructive effect is required, a safety boundary is reached, or the next step would exceed the authorized scope.

## 5. Verify the outcome independently

Verification must test the user's acceptance checks, not merely whether a tool returned success.

1. Re-read the changed resource or query the authoritative resulting state.
2. Compare actual changes with the intended scope. Check for omissions, accidental extra changes and regressions.
3. Run the most relevant targeted validation first, then the appropriate broader test/build suite. Inspect failures and fix only causes supported by evidence and within scope.
4. For code, verify syntax, behavior, references and relevant tests. For UI, inspect rendered output at relevant breakpoints and assess accessibility and interaction. For external operations, confirm the final service-side state.
5. Distinguish each stage: saved/committed, CI or tests passed, browser-reviewed, deployed, and freshly verified live. One stage does not prove another.
6. If a check cannot run or evidence is incomplete, identify that exact limitation. Never replace missing evidence with confidence or a promise.

Use a fresh read after writes wherever the system supports it. For important or public-facing changes, retain the exact source revision and the matching verification evidence.

## 6. Close out clearly

Report only what the evidence supports:

- **Completed:** the requested outcome and exact target changed.
- **Verification:** checks actually run and their observed result.
- **Not completed or blocked:** remaining work, why it stopped and what evidence or authorization is missing.
- **Links:** direct links to the relevant commit, file, result or artifact when available.

Be clear about partial completion. Do not imply that an operation succeeded when it was only attempted, queued, drafted or prepared. Do not claim perfection, complete safety, zero defects or full verification without evidence.

## 7. Learn without preserving private task history

After meaningful work, compare expected and actual outcomes. Keep a reusable lesson only when it is durable, evidence-backed and not already covered by a canonical procedure. Improve that canonical procedure rather than creating near-duplicate guidance. Never persist raw user messages, private data, credentials, transient identifiers or routine completion recaps.
