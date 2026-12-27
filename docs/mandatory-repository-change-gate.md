# Mandatory External-Repository Change Gate

Applies before the first write to any Topt Studio repository other than this central playbook.

## Preflight

1. Read the central repository's current default branch from GitHub metadata and this procedure.
2. Fetch target repository metadata, exact branch/HEAD/tree, local agent instructions, project context and relevant source.
3. Create one temporary note in docs/operations/ from templates/REPOSITORY-OPERATION-RECORD.md.
4. Record only repository/branch, authorized scope, exclusions, verified constraints, plan and checks. Never copy the raw prompt or private data.
5. Commit the note to the current central default branch and fetch it back. Do not write to the target until that succeeds.

## Target work

Recheck target HEAD and file SHAs immediately before writing. Make the smallest authorized change, preserve concurrent work, run relevant checks and fetch changed files back. Verify deployment and live content separately when relevant.

## Closeout

After target verification, delete the temporary preflight note from the current central default branch and fetch back the deletion. If work remains blocked, retain only the minimal unresolved state until resolved. Do not store task completion, commit/run IDs or test transcripts in Markdown.

Never bypass this gate, invent permission, or proceed after a failed preflight write.
