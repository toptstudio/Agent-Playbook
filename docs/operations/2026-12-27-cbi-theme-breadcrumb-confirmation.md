# Temporary Repository Preflight

- Target repository: toptstudio/CBI-Unlimited-Clipboard
- Target branch: CBI
- Prepared: 2026-12-27
- Authorized scope: Repair light/dark theme colors for the homepage chunk-map illustration and endcap/footer; complete missing breadcrumb structured data on the app route where appropriate; add shared external-link confirmation behavior to index.html, app.html and privacy.html.
- Explicit exclusions: No changes to clipboard/file processing workflows, storage, permissions, monetization, privacy behavior, hosting/deployment configuration, branch rules or unrelated pages/assets.

## Verified constraints
- Current target branch: CBI.
- Verified target HEAD before target writes: d18a6e8b4ee81d6370c0d272fc58bb76710fdbf2.
- Target README identifies a static, dependency-free HTML/CSS/JavaScript site.
- No target AGENTS.md, AI-CONTEXT.md or provider adapter was found at repository root.
- Homepage already has BreadcrumbList JSON-LD and privacy page already has BreadcrumbList JSON-LD; app.html has WebApplication JSON-LD but no BreadcrumbList.
- Homepage chunk-map illustration and endcap use hard-coded dark palette values while the root theme tokens switch between light and dark; the source-file mock card is already a separate light surface.
- The task is limited to the homepage illustration/endcap/footer, the app breadcrumb metadata gap, and outbound/email confirmation on the three named HTML pages.

## Plan
1. Add theme-aware design tokens and apply them to the chunk-map illustration, endcap and affected footer text/surfaces while preserving the existing dark appearance.
2. Add BreadcrumbList JSON-LD for the app page using the site's hierarchy.
3. Add a shared native confirmation handler to index.html, app.html and privacy.html for cross-origin HTTP(S) and mailto links only.
4. Fetch all changed files back; validate CSS/HTML/JSON-LD/JavaScript and use a browser at light/dark and representative widths.

## Verification required
- Render the affected homepage in light and dark themes at mobile and desktop widths; inspect the Chunk Map, endcap and footer.
- Verify every outbound web/email link on all three pages prompts; cancel prevents navigation; confirm proceeds; same-origin links do not prompt.
- Parse JSON-LD and confirm the app BreadcrumbList is valid and consistent with visible/site hierarchy.
- Check navigation, local anchor targets, overflow, focus visibility and console errors where the browser environment permits.
- Confirm source commit, CI/deployment result and live-site output separately.
