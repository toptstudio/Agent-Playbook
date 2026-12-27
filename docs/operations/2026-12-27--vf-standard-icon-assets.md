# Temporary Repository Preflight

- Target repository: toptstudio/Video-Frame-Extractor
- Target branch: vf
- Prepared: 2026-12-27
- Authorized scope: Rename the existing brand SVG to assets/icons/icon.svg; derive standard SVG/ICO/PNG favicon, PWA and Apple touch icon variants from that artwork; update app/home/privacy references, PWA manifest, app-only worker precache and README inventory.
- Explicit exclusions: Do not redesign page layouts, modify extraction logic, edit translations, change service-worker scope, or create a second logo design.

## Verified constraints
- Existing canonical artwork is assets/icons/vf-icon.svg.
- index.html, privacy.html and app.html currently reference that SVG for branding/icon display; the manifest and root sw.js also use it.
- app.html alone registers the root service worker for app.html scope.
- Root sw.js contains the app-only offline implementation; maintain its scope and precache only app resources.
- Use conversion tools (CairoSVG/Pillow/ImageMagick) to rasterize from the existing SVG and build multi-resolution ICO. Do not redraw the icon.

## Plan
1. Generate PNG sizes 16, 32, 180, 192 and 512 plus a multi-size favicon.ico; generate only from the existing SVG.
2. Rename the canonical SVG to assets/icons/icon.svg and add generated icon files under assets/icons/.
3. Update all page icon links, manifest icon entries, worker app-shell paths and README asset inventory.
4. Verify file signatures/dimensions, SVG/PWA references, ICO embedded sizes, worker syntax/scope, changed paths and unchanged application behavior.

## Verification required
- Old vf-icon.svg path is absent and canonical assets/icons/icon.svg exists.
- ICO and PNG outputs are valid, expected sizes, and were generated from the canonical SVG.
- All three HTML pages use the new icon paths; manifest references valid icon files.
- Worker still registers only for app.html and caches the app icon assets only.
- No unrelated source, translation or application extraction files changed.
