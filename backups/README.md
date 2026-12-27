# Public Backup Policy and Archived References

This directory is public. It contains the backup policy, blank metadata template, and an intentionally preserved public Video Frame Extractor archive under `tools/` and `projects/`. Those archived files are public reference assets, not private backups or generic agent memory. A fork of this public playbook also remains public; do not use the fork itself as a private backup location.

**Never commit actual user backups, private project context, memory exports, transcripts, personal information, media, credentials or private archives here.** A folder named "backup" inside a public repository does not make its contents private. The existing public archive is an explicit archival exception, not a precedent for storing private or unrelated material.

## Approved backup locations

Use a separate private repository controlled by the verified user, or secure storage explicitly selected by that user. Verify the authenticated account, repository owner, private visibility, granted permissions, project identity and user approval before reading or writing a backup. For critical context, consider a second offline encrypted copy and periodically test restore; do not keep its encryption key beside the backup. For organization/collaborator repositories, record the actual authorized relationship; do not claim ownership where there is none.

Use .agent-private/ only for temporary local working copies. It is ignored by Git and is not a cross-device backup. Never place private data under this public directory.

## Backup contents

The `tools/` and `projects/` archive paths are public historical material. For a separate user-approved private backup destination, keep backups minimal and project-scoped. Normally include only approved:
- AGENTS.md and AI-CONTEXT.md;
- durable decision records;
- selected verified project facts or operational constraints required to resume work.

Exclude secrets, tokens, passwords, private keys, cookies, raw chat transcripts, raw prompts, personal data, private media, unrelated source files and stale task logs.

Use CONTEXT-BACKUP-MANIFEST.template.yml to describe provenance and integrity. The manifest does not grant access or prove ownership by itself. Verify file hashes after saving and before restoring. Restore only when current user identity, authorization and project identity match the manifest. See the [GitHub fork visibility guidance](https://docs.github.com/en/pull-requests/reference/forks) and [CISA backup recommendations](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf).

## No cross-user fallback

If the user or repository relationship is unknown, do not inspect or import someone else's backup or memory to fill the gap. Ask the user to identify the correct repository and confirm authorization. Generic shared rules in the public playbook may still be used without project-specific assumptions.
