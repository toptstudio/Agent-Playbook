# Temporary Repository Preflight

- Target repository: toptstudio/Video-Frame-Extractor
- Target branch: vf
- Prepared: 2026-12-27
- Authorized scope: Rename the canonical brand SVG to assets/icons/icon.svg; derive standard favicon, PWA PNG and Apple touch icon variants from that source; update all page, manifest, worker and README references.
- Explicit exclusions: Do not redesign pages, modify extractor behavior, edit translations, or change the app-only service-worker scope.

## Verified constraints
- The existing canonical artwork is assets/icons/vf-icon.svg (512x512 SVG).
- index.html and privacy.html use the SVG for visible brand images and favicons; app.html uses it for favicon metadata.
- The web app manifest is assets/manifest/manifest.json.
- app.html alone registers root sw.js scoped to app.html; the worker caches app resources only.
- CairoSVG and Pillow are available for standards-based image rasterization and multi-size ICO generation.

## Plan
1. Rasterize the existing SVG into 16x16, 32x32, 180x180, 192x192 and 512x512 PNGs; generate a 16/32/48 multi-resolution ICO and maskable 512 PNG.
2. Rename assets/icons/vf-icon.svg to assets/icons/icon.svg.
3. Update index.html, privacy.html and app.html favicon/Apple touch icon links and visible logo image paths.
4. Update the web manifest icon definitions, app-only service-worker precache and README inventory.
5. Validate image file signatures and dimensions, HTML/manifest/local references, worker syntax/scope/cache list and final saved tree.

## Verification required
- Old vf-icon.svg path is absent; assets/icons/icon.svg is the canonical SVG.
- PNG dimensions are exact; favicon.ico contains 16, 32 and 48 pixel images.
- All HTML references resolve; manifest references valid SVG/PNG assets.
- app.html remains the only service-worker registrant; cache remains app-only.
- Only icon assets and directly dependent HTML/manifest/worker/README files change.
