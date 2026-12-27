# Temporary Repository Preflight

- Target repository: toptstudio/Video-Frame-Extractor
- Target branch: vf
- Prepared: 2026-12-27
- Authorized scope: Remove obsolete root `icon.svg` and `manifest.json` duplicates now that all pages reference their `assets/` locations; update stale references. Keep only the root service-worker loader because the app requires site-wide worker scope.
- Explicit exclusions: Do not modify `app.html`, other product pages, translations, the manifest files, service-worker registration, or application behavior.

## Verified constraints
- Homepage, privacy page and application metadata now point to `assets/icons/vf-icon.svg`.
- The root service-worker entry point is required for root scope and must remain.
- The full service-worker implementation is under `assets/js/sw.js`; remove any obsolete root icon precache reference there.
- The canonical asset must remain byte-identical; do not create or alter icon artwork.

## Plan
1. Search the current `vf` tree and source for remaining root `icon.svg` references.
2. Remove root icon and manifest duplicates, remove stale precache references, and update the website file inventory.
3. Fetch the resulting paths and verify no functional references to the removed root icon remain.

## Verification required
- Confirm root `icon.svg` and `manifest.json` are absent; their canonical assets remain.
- Confirm HTML and manifests point to the canonical asset.
- Confirm only the service worker and inventory files are changed besides deleting the duplicate.
- Confirm `app.html` remains unchanged.
