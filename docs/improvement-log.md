# Topt Studio Improvement Log

This is a curated record of verified, reusable lessons from work in Topt Studio repositories. It is not a raw chat transcript. New entries must include evidence or clearly say when evidence is unavailable.

## 2026-12-27 — CBI Unlimited Clipboard (`CBI`)

### Shared header and navigation

- Refined the homepage three-dot disclosure navigation with guide-section links, responsive panel behaviour, active-section indication, keyboard focus and closing behaviour.
- Kept the privacy page menu policy-specific; do not carry homepage guide-section links into that menu.
- Matched the privacy-page header's brand lockup, theme control, three-dot navigation and Open Clipboard action to the homepage, while retaining the privacy-specific menu entries.
- Lesson: when two pages should share a header, copy/compare the actual shared structure and responsive CSS rather than recreating an approximate version.

### Hero and workflow illustration

- Removed the outer frame around the homepage hero copy while preserving the dark illustrative workflow card.
- Changed the workflow label from `ONE FILE · ORDERED PARTS` to `ORDERED PARTS`.
- Improved the completed chunk's checkmark with a dedicated SVG and a green gradient badge.
- Moved the decorative rings farther into the lower-right background and gave waiting rows a solid dark surface so labels such as `04 / Waiting / About 1 MB` and `05 / Waiting / About 1 MB` remain unobstructed.
- Lesson: decorative circles and rings must never compete with text; place them behind content, lower their contrast and preserve an opaque text surface.

### Footer system

- Rebuilt the homepage footer around a product-title/copyright row, a supporting description and a separate links/back-to-top row.
- Explicitly right-aligned the copyright within a full-width grid so its right edge matches the footer content edge.
- Matched the privacy footer to the same homepage footer CSS and responsive positioning while preserving its link labels: `Home and guide`, `Open the tool`, `Contact`.
- Lesson: for precise left/right footer alignment, use a full-width grid with `minmax(0,1fr) auto` and `justify-self:end`; avoid relying only on inline flex content width.

### Icon family and PWA cache

- Created a consistent purple rounded-square layered-mark identity across SVG, ICO, 96px favicon, 180px Apple touch icon, 192px app icon, 512px app icon and a dedicated 512px maskable icon.
- Updated HTML icon references and the web app manifest together, added a maskable icon entry, versioned the asset URLs and bumped the service-worker cache to invalidate old assets.
- Lesson: changing a favicon is a family update, not a single-file swap. Update every reference and the PWA cache together.

### Robots and sitemap ordering

- The established Topt Studio robots pattern uses `Allow: /` and lists the TXT sitemap before the XML sitemap when both are provided.
- This ordering was applied to the known project branches: CBI, Online-Mode, LanScanner, vf and NORMAL.
- Lesson: preserve a consistent robots.txt pattern across projects, but confirm the actual canonical site URL for each project before editing.

### GitHub evidence commits

- Header/navigation and visual page refinements: `8397b28b9f5b77b073aee61bc67753b0fbf84022`, `726b4af81b97b5de33e10feef41142416f9c8222`, `cec432f110bec9fdc62166d6aa730b316b526d58`.
- Privacy navigation/footer and homepage footer/header work: `4c8c5af969371f3975005aff1243fe9583f3e188`, `32f665fb55672fd57da7b0b96cfc3d1e0f8dc122`, `c5b602e98c289ee60b532e1937d4c4e7a9e3ada1`, `cb321c755a82d2f6e0c6ef1346c60cb3dae5f16e`, `d74e7c85d7500c8c63d36550622a7a80df8923c3`.
- Icon family and PWA cache refresh: `8b183549ddec8293e2cc80c664b7c7cfcb965829`.
- Chunk map checkmark and waiting-row layering: `344d89f58319c0dd5ed97cd40d197a17c9e917df`.

## Entry template

For future improvements, add:

- Date:
- Repository / branch:
- Files or subsystem:
- User goal:
- Change actually committed:
- Verification performed:
- Commit or PR evidence:
- Reusable lesson:
- Project-specific limitations:
