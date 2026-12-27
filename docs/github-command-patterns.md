# GitHub Command and Execution Patterns

This document records safe GitHub operations for agents using GitHub's API or an approved GitHub connector. Tool names below are examples from the connected GitHub integration used during CBI work; an agent must inspect its available tools and schemas rather than assume every environment exposes the same actions.

## A. Read before write

1. Resolve the intended repository and branch explicitly.
2. Fetch the latest branch head and target file(s).
3. Keep the returned commit SHA, tree SHA and each file's blob SHA.
4. Inspect the relevant surrounding code and references.
5. Validate the proposed edit before committing.

Typical connector sequence:

```js
const file = await tools.mcp__GitHub__fetch_file({
  repository_full_name: "toptstudio/CBI-Unlimited-Clipboard",
  path: "index.html",
  ref: "CBI"
});
const currentContent = file.result.content;
const currentBlobSha = file.result.sha;
```

For repository metadata/permissions use the available `get_repo` operation. For a list of connected repositories use `list_repositories`. Do not use a search result as proof of write permission.

## B. Single existing UTF-8 file

Use a contents update only after fetching the latest blob SHA:

```js
const updated = await tools.mcp__GitHub__update_file({
  repository_full_name: "OWNER/REPOSITORY",
  path: "path/to/file.html",
  content: newContent,
  message: "Describe the focused change",
  sha: currentBlobSha,
  branch: "branch-name"
});
```

Then fetch the file again and verify the saved text. If the SHA changed between fetch and write, stop, re-fetch and reconcile; never overwrite unseen edits.

## C. Multiple text and binary assets in one commit

For coherent multi-file changes, use Git's data model:

1. Fetch the current branch ref (`GET /repos/{owner}/{repo}/git/ref/heads/{branch}`) and latest commit/tree.
2. Create one blob for each changed text or binary asset.
3. Create a tree using the latest base tree SHA and entries `{path, mode:"100644", type:"blob", sha}`. Use `100755` only for executable scripts.
4. Create a commit whose parent is the exact previously fetched branch-head SHA.
5. Update the branch ref with `expected_sha` equal to that fetched head. Do not force the update.
6. Re-fetch the branch and changed paths to verify.

Example outline:

```js
const blob = await tools.mcp__GitHub__create_blob({
  repository_full_name: "OWNER/REPOSITORY",
  content: sourceOrBase64,
  encoding: "utf-8" // use "base64" for binary bytes
});

const tree = await tools.mcp__GitHub__create_tree({
  repository_full_name: "OWNER/REPOSITORY",
  base_tree_sha: currentTreeSha,
  tree_elements: [
    { path: "docs/guide.md", mode: "100644", type: "blob", sha: blob.result.sha }
  ]
});

const commit = await tools.mcp__GitHub__create_commit({
  repository_full_name: "OWNER/REPOSITORY",
  message: "Add shared engineering guidance",
  tree_sha: tree.result.sha,
  parent_sha: currentHeadSha
});

await tools.mcp__GitHub__update_ref({
  repository_full_name: "OWNER/REPOSITORY",
  branch_name: "main",
  sha: commit.result.sha,
  expected_sha: currentHeadSha,
  force: false
});
```

Important: create blobs for all changed paths, but retain all untouched entries by using `base_tree_sha`. Do not accidentally create a tree that removes unrelated files.

## D. Binary assets

- Fetch binary files as base64 if the connector supports it.
- Use Git Blob API `encoding: "base64"` for binary content; never pass binary bytes through a UTF-8 contents writer.
- Verify the resulting file size, signature (PNG/ICO/SVG), manifest entry and live HTTP response.
- Use explicit cache-busting asset URLs when replacing favicons or installable-app icons. Bump the service-worker cache name when the precached assets change.

## E. GitHub Actions

- Prefer reusable workflows (`workflow_call`) for shared automation.
- Keep a tiny project-specific caller workflow with only the site URL and project file list.
- Use least-privilege permissions such as `contents: read`.
- Use built-in `${{ github.token }}` only where needed; do not hard-code credentials.
- Gate live verification on `deployment_status.state == 'success'`.
- Use `concurrency` to avoid redundant checks and handle superseded commits deliberately.

## F. Limits and honesty

The GitHub connector available in the CBI session exposed repository listing, fetching, file writes, branches, blobs, trees, commits and ref updates, but did not expose a create-new-repository operation. Repository creation must be performed by an authorized GitHub UI/API operation when that action is available. Do not claim a new remote repository exists until its URL and metadata have been verified.

Never put private connector command payloads, tokens or authentication material into the repository. Keep only safe, generic command patterns and examples.


## G. Static frontend asset moves and verification

For a static multi-page app, organize styles under `assets/css/`, runtime code under `assets/js/`, language payloads under `assets/js/lang/`, and SVG/PNG/ICO assets under `assets/icons/`. Preserve root HTML routes and root service-worker scope. If the worker implementation moves, retain a root `sw.js` loader using `importScripts("./assets/js/service-worker.js")`.

Move files with a tree built from the latest fetched base tree; preserve the original blob SHAs for unchanged language/asset bytes. Update all page references, dynamic language loaders, manifest icons and worker precache paths as one coherent change. Bump the cache version. Verify file presence, local references, language inventory, icon signatures/dimensions, JavaScript syntax and browser routes, then fetch the committed tree and files back.

Use an existing SVG logo as the canonical icon source. Create only derived PNG/ICO formats; do not invent a second brand mark when a vector already exists. Do not move service-worker registration out of the scope-preserving root path unless the hosting and scope are explicitly verified.

