# ChatGPT, Codex and Other Agent Compatibility

## Important limitation

No central Markdown repository automatically injects itself into every model, ChatGPT chat, Codex workspace, Copilot session or third-party agent. The target project must provide an entry-point instruction file, and the agent must actually read the central documents. Connector availability and write permissions vary by environment.

## Recommended entry points

| Agent/workspace | Local entry point | Required behavior |
|---|---|---|
| ChatGPT with GitHub connector | `CHATGPT.md` in this central repo, plus target `AI-CONTEXT.md` / `AGENTS.md` | Fetch and read the files through authorized GitHub access before acting |
| OpenAI Codex | `AGENTS.md` | Read applicable root/nested agent instructions before modifying files |
| GitHub Copilot | `.github/copilot-instructions.md` | Read local agent instructions and linked shared guidance |
| Claude Code | `CLAUDE.md` | Read AGENTS.md and project context |
| Gemini CLI | `GEMINI.md` | Read AGENTS.md and project context |
| Other agents | Their supported project instruction mechanism | Point it to AGENTS.md and AI-CONTEXT.md |

The adapters should remain short and defer to the canonical `AGENTS.md` and project-specific context files. Avoid maintaining several conflicting full copies.

## ChatGPT workflow

When the user asks to inspect or edit a repository:
1. Resolve the exact target repository from the user's message.
2. Check whether an authenticated GitHub connector is available for that repository and whether it grants the required permission.
3. Fetch repository metadata, branch information and current head. Do not assume the default branch is the intended editing branch.
4. Read root `AI-CONTEXT.md`, `AGENTS.md`, README and relevant local docs/workflows.
5. Read this central playbook's relevant documents (especially context lifecycle, other-repository editing, GitHub command patterns and deployment verification).
6. Inspect current target files and all relevant references before editing.
7. Use the actual discovered tool schemas and exact repository/path/SHA values. Never fabricate connector commands or claim a remote edit when only a local draft was created.
8. After edits, fetch changed files from GitHub and verify content. Then update the local context/log files if the work changed durable knowledge.
9. For live sites, verify the deployment workflow and public website separately.

If the GitHub connector is unavailable, do not pretend to access the remote repository. Ask for source files or prepare a patch the user can apply.

## Codex workflow

When the repository is open in a Codex workspace, read root `AGENTS.md`, relevant nested instructions and `AI-CONTEXT.md`. A central repository referenced by URL is not guaranteed to be mounted or automatically read. Fetch/clone it only when the environment and permissions allow, or use the local snapshot adopted by the project.

## Freshness and precedence

User's latest scope > current target repository state > target local instructions/context > central playbook > handoff/work log > model memory. The AI-CONTEXT file is a fast map, not an authority over current code.
