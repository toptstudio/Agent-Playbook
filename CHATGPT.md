# ChatGPT and GitHub Editing Entry Point

This is the ChatGPT-specific entry point to the canonical [AGENTS.md](AGENTS.md). A link to this repository does not automatically load its contents into a conversation; fetch and read current source explicitly.

## Required sequence

1. Read [AGENTS.md](AGENTS.md) and [AI-CONTEXT.md](AI-CONTEXT.md).
2. Resolve the target repository and branch from the latest user instruction. Fetch current metadata, branch head, tree and relevant files.
3. Before any write outside this repository, complete [the mandatory central change gate](docs/mandatory-repository-change-gate.md).
4. Read the target's agent pointer, project context and relevant README/source. For centrally hosted context, use `projects/<slug>/`.
5. Discover available GitHub tools and inspect their actual schemas. Use current blob SHAs, make a focused change, update the branch with an expected-head lease and fetch changed files back.
6. Run checks that genuinely apply. For frontend work, inspect real browser output when available. For Pages, verify the exact deployment and public site independently.
7. Return to the same central operation record and save verified completion evidence.

## Tool discipline

- Do not guess tool names, arguments, permissions, branches, paths or workflow status.
- Do not create placeholder/invented assets or unrequested binary blobs.
- Do not send ZIP/audit artifacts unless requested.
- Preserve unrelated source and workflow history. Never delete failed, successful, queued, pending or active runs.
- State unavailable checks and failed live fetches plainly; do not claim success based on a commit alone.
