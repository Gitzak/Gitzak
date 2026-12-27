---
name: github-profile-designer
description: Design, review, or implement GitHub profile READMEs and their local SVG banners, motion, statistics cards, and refresh workflows. Use for profile branding, GitHub rendering, or desktop and mobile visual QA.
---

# GitHub Profile Designer

1. Read the README and inventory profile assets, generators, and workflows. Keep verified identity, links, projects, and metrics. In Gitzak, inspect `assets/`, `scripts/update_contributions.py`, `scripts/update_cards.py`, and `.github/workflows/contributions.yml` before proposing replacements. Keep design-only work separate from implementation.
2. Put the name, role, one concrete proposition, and selected projects in readable Markdown. Give the profile one focal graphic and one restrained motion treatment. Choose hierarchy, palette, and layout from [design and GitHub rendering](references/design-and-rendering.md).
3. For motion, adapt the [neural network](assets/neural-network.svg) or [terminal](assets/terminal-typing.svg) using [SVG motion](references/svg-motion.md). Copy only the selected output into the profile's assets when implementation is in scope. Keep meaningful content available if images or motion are unavailable.
4. For dynamic metrics or Actions, follow [statistics and automation](references/stats-and-automation.md). Reuse suitable generators and keep the last successful image checked in.
5. Run [validation and visual QA](references/validation.md). Keep combined custom assets under 300,000 bytes, including theme and responsive variants. Prefer local SVG and system fonts. Avoid heavy GIFs and third-party widgets where a local asset works. Report the checks run and GitHub surfaces actually viewed.
