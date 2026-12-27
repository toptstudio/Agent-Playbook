# Adopting the Playbook in Other Repositories

Central guidance does not automatically reach every coding agent merely because a repository exists. Each project must opt in through a root instruction file and, where needed, a workflow caller.

## 1. Add a root `AGENTS.md`

Copy this reference file into each project root and adjust only project-specific notes:

```md
# Project Agent Instructions

Before editing this repository, read the shared Topt Studio engineering playbook:

- https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/AGENTS.md
- https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/docs/ui-and-code-standards.md
- https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/docs/github-command-patterns.md
- https://github.com/toptstudio/ToptStudio-Agent-Playbook/blob/main/docs/deployment-and-live-verification.md

Then follow this repository's own README, scripts, architecture and established conventions. The local project is authoritative for project-specific behaviour; the central playbook supplies shared safety, quality and automation patterns.
```

Until the central repository exists, do not add broken links to projects. Use the uploaded bundle as the working source and replace the links once the central repository URL is live.

## 2. Add agent-specific adapters where useful

- GitHub Copilot: `.github/copilot-instructions.md` can say to read the root `AGENTS.md` and shared playbook.
- Claude Code: root `CLAUDE.md` can point to `AGENTS.md` and central guidance.
- Gemini CLI: root `GEMINI.md` can point to the same source.
- Other agents: use their supported project instruction file and make it reference `AGENTS.md`.

Keep these adapter files short. Do not maintain multiple divergent copies of the same long rules.

## 3. Add a Pages verifier caller

For a project publishing to GitHub Pages, add a file such as `.github/workflows/verify-pages-live.yml`:

```yaml
name: Verify live GitHub Pages deployment

on:
  deployment_status:

permissions:
  contents: read

jobs:
  verify-live-site:
    if: github.event.deployment_status.state == 'success'
    uses: toptstudio/ToptStudio-Agent-Playbook/.github/workflows/verify-pages-live.yml@main
    with:
      site_url: https://YOUR-SITE.example
      deployment_sha: ${{ github.event.deployment.sha }}
      expected_files: '["index.html"]'
      asset_files: '["favicon.ico", "favicon.png", "icon.svg", "manifest.webmanifest"]'
```

Use only paths that exist in the deployed project. Add additional HTML pages and assets to the JSON arrays. The site URL must be the actual published root URL.

## 4. Existing Topt Studio repositories identified

The linked GitHub account currently exposes these project branches:

| Repository | Current default branch |
|---|---|
| `toptstudio/CBI-Unlimited-Clipboard` | `CBI` |
| `toptstudio/WebServer-Android` | `Online-Mode` |
| `toptstudio/LanScanner` | `LanScanner` |
| `toptstudio/Video-Frame-Extractor` | `vf` |
| `toptstudio/toptstudio.github.io` | `NORMAL` |

Adopt the playbook one project at a time. First add the agent reference file, then add the live verifier only where a stable public site exists and the expected outputs are known. Preserve each repository's own branch and deploy configuration.
