# Temporary Repository Preflight

- Target repository: toptstudio/LanScanner
- Target branch: LanScanner
- Prepared: 2026-12-27
- Authorized scope: Audit and repair non-HTML scanner JavaScript, non-HTML CSS, service-worker/cache configuration and inaccurate README claims; improve scanner accessibility and motion handling; preserve existing root HTML files byte-for-byte.
- Explicit exclusions: Do not modify index.html, app.html or privacy.html. Do not move or rename existing root icon files while the unchanged HTML references their current paths. Do not add duplicate image copies, change hosting/DNS, or add a new build/deployment system.

## Verified constraints
- Target branch HEAD and repository tree were fetched; previous asset-split commit is the baseline.
- Root HTML pages reference icon.svg and app icon PNGs by their current root URLs; the PWA manifest also references the PNGs at root paths.
- The extracted app.js includes scanner validation, WebRTC IP detection, probe classification and unused background gateway probing.
- The extracted app.css disables native input focus outline without a replacement focus-visible rule and has motion effects without a reduced-motion override.
- The extracted site.js updates the mobile section label using the full link text, including the section number.
- README claims manual IP entry, configurable /16–/30 prefixes and 4,096 host selection; current app UI exposes only host offsets 1–254, timeout, concurrency and neighbor radius, and derives a /24 from detected IPv4.
- No existing package/build/test workflow was found in the target repository.

## Plan
1. Correct probe result classification, restrict scanner activity to the selected host range, bound all numeric settings, and make WebRTC detection close resources on timeout/cancellation.
2. Add keyboard focus and reduced-motion styles; correct the mobile contents-label text.
3. Bump the service-worker cache version for the changed app assets; preserve the app-only HTML cache rule.
4. Correct README feature and range claims, then run syntax, reference, input-validation, scanner-behavior, CSS and cache-policy checks.
5. Fetch changed files back and prove that all three HTML files remain byte-for-byte unchanged.

## Verification required
- Exact HTML SHA comparison against the preflight source.
- JavaScript syntax and targeted behavior tests for invalid/zero concurrency, timeout/radius bounds, private IP filtering, cancellation cleanup, redirect policy and no extra background probes.
- CSS block balance, focus-visible, reduced-motion and selector/reference checks.
- Service-worker simulation proving only app.html is cached as HTML and required app assets still work offline.
- Commit fetch-back; deployment and live verification reported separately if the hosting environment supports them.
