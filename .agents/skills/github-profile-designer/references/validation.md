# Validation

From the repository root, with Python 3.10+:

```sh
python .agents/skills/github-profile-designer/scripts/validate_assets.py .agents/skills/github-profile-designer/assets
python .agents/skills/github-profile-designer/scripts/validate_assets.py assets
python .agents/skills/github-profile-designer/scripts/preview_svg.py preview.html .agents/skills/github-profile-designer/assets/neural-network.svg .agents/skills/github-profile-designer/assets/terminal-typing.svg
```

Use a scratch path for preview output. The validator accepts files and directories. It counts each resolved file once, including common raster and font formats discovered during directory scans. Pass any other custom asset types explicitly. Check all published variants within the same budget and exclude unused examples. The checker covers bytes, SVG structure, and common image-mode restrictions. Use browser checks for rendering, contrast, preferences, Markdown, and GitHub behavior.

| View | Verify |
| --- | --- |
| Desktop at 1280 CSS px | Clear hierarchy, whitespace, crisp artwork and working links |
| Mobile at 320 and 390 CSS px | Single-column reading order, readable text, usable links and no horizontal overflow |
| Light and dark | Legible text, boundaries and accents. Check manual GitHub appearance if it differs from system preference |
| Reduced motion | Complete terminal line, stable network and no moving cursor. Confirm the host selects the static image |
| Default motion | Brief motion, smooth path and typing reveals, and legible settled frame |
| Unavailable images | Identity, projects and contact links remain readable in Markdown |
| Generated metrics | Accurate values and sensible empty, stale and failure behavior |

The preview loads SVGs as images and supports browser preference emulation. Inspect early and settled frames. Check the actual GitHub-rendered README when a suitable branch is available or publication is authorized. Inspect rendered image URLs, sanitization, and cache behavior there. Label local previews as local in the handoff.
