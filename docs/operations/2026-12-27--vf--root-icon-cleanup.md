# Temporary Repository Preflight

- Target repository: toptstudio/Video-Frame-Extractor
- Target branch: vf
- Prepared: 2026-12-27
- Authorized scope: Remove the obsolete root `icon.svg` duplicate and update any remaining references to the canonical `assets/icons/vf-icon.svg`.
- Explicit exclusions: Do not modify `app.html`, other product pages, translations, the manifest files, service-worker registration, or application behavior.

## Verified constraints
- Homepage, privacy page and application metadata now point to `assets/icons/vf-icon.svg`.
- The root service-worker entry point is required for root scope and must remain.
- The full service-worker implementation is under `assets/js/sw.js`; remove any obsolete root icon precache reference there.
- The canonical asset must remain byte-identical; do not create or alter icon artwork.

## Plan
1. Search the current `vf` tree and source for remaining root `icon.svg` references.
2. Remove the root duplicate, eliminate only stale root-icon references and update the website file inventory.
3. Fetch the resulting paths and verify no functional references to the removed root icon remain.

## Verification required
- Confirm `icon.svg` is absent and `assets/icons/vf-icon.svg` remains.
- Confirm HTML and manifests point to the canonical asset.
- Confirm only the service worker and inventory files are changed besides deleting the duplicate.
- Confirm `app.html` remains unchanged.
