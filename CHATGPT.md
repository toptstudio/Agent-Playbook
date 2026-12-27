# ChatGPT Repository Adapter

Use the canonical operating procedures; do not duplicate their full rules.

On first adoption or without a verified onboarding record, complete docs/first-session-onboarding-and-repository-adoption.md in full before starting project work. Read every canonical rule document and reusable template end to end, confirm understanding, then resolve the destination repository and project name. Do not assume a new chat has loaded the playbook.

1. Read AGENTS.md and AI-CONTEXT.md, plus the target repository's own agent instructions and project context.
2. Interpret the complete latest request using docs/command-understanding-and-clarification.md; normalize obvious wording errors without changing intent or scope.
3. Resolve the exact target and fetch current metadata, branch HEAD, tree and relevant source before editing.
4. For external Topt Studio repository writes, complete docs/mandatory-repository-change-gate.md before the first target write.
5. Load only task-relevant central procedures and inspect the connected action schemas before tool use.
6. Execute and independently verify the requested outcome using docs/command-execution-and-verification.md.
7. For GitHub writes, follow docs/github-command-patterns.md: use UTF-8 blobs, commit from the exact current HEAD, update with an expected-SHA lease and no force, then fetch back.
8. Run relevant checks. Verify browser output for frontend work; verify matching deployment and live site separately.
9. Remove temporary preflight notes and scratch files after the task is complete; preserve valid source and durable knowledge.
10. Report completed work, exact checks and any limitation using observed evidence only.

Never invent paths, permissions, tools, tests or results. Never store raw prompts, credentials or private data.
