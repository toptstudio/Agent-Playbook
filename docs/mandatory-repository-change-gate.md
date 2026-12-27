# Mandatory External-Repository Change Gate

Use this gate before the first authorized write to any Topt Studio repository other than this central playbook. Inspection or discussion of another repository does not authorize a write.

## Preflight

1. Read this procedure and verify the central repository's current default branch from GitHub metadata.
2. Fetch the exact target repository metadata, branch/HEAD/tree, local agent instructions, project context and relevant source.
3. Create one temporary note in `docs/operations/` from `templates/REPOSITORY-OPERATION-RECORD.md`.
4. Record only the target, authorized scope, exclusions, verified constraints, plan and checks. Never copy raw prompts, personal/private data, credentials, full commit/run identifiers or test logs into the note.
5. Commit the note to the current central default branch and fetch it back. Do not write to the target until this succeeds.

## Target work

Recheck target HEAD and file SHAs immediately before writing. Make the smallest authorized change, preserve concurrent work, run relevant checks and fetch changed files back. Verify deployment and live content separately when relevant.

## Closeout

After target verification, delete the temporary preflight note from the current central default branch and fetch back the deletion. If work remains blocked, retain only the minimal unresolved state until resolved. Do not store task completion, commit/run IDs or test transcripts in Markdown.

Never bypass this gate, infer authorization from connector permissions, or proceed after a failed preflight write.
