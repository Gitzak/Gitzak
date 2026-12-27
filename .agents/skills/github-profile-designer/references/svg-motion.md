# SVG motion and accessibility

The animated templates are standalone SVG images with a light palette override. Their CSS opts motion in under `prefers-reduced-motion: no-preference`. An embedded SVG may evaluate media preferences differently from the host, so serve an explicitly static fallback using a host-level query.

```html
<picture>
  <source media="(prefers-reduced-motion: no-preference)" srcset="./assets/terminal-typing.svg">
  <img src="./assets/terminal-typing-static.svg" alt="Terminal showing git status">
</picture>
```

Pair the [terminal static variant](../assets/terminal-typing-static.svg) or [network static variant](../assets/neural-network-static.svg) with its matching animation. Confirm that GitHub preserves the source media condition and that the browser selects the static image for reduced motion. Use the static asset alone when that behavior cannot be verified for the target renderer. Keep static and animated compositions aligned when adapting them.

- **Network and particles.** Keep edges and nodes static. Set `pathLength="100"` on highlighted routes so short dashes travel predictably. Offset one or two pulses and fade them at the ends. Reuse small circles for particles and change opacity sparingly. Use a finite entrance under five seconds and keep the static topology visible.
- **Terminal.** Keep the complete line present and reveal it with a clip width animated using `steps()`. Reserve the final line's space. Update text extent, cursor location, and step count together when the copy changes. Use a steady or finite caret. Keep essential identity, links, and status available outside the animation.
- Use a compact `viewBox`, matching aspect ratio, few animation targets, and simple paths. Skip animated filters, embedded raster data, downloaded fonts, and large particle fields. Add Markdown alt separately from SVG metadata. Use labels alongside meaningful color cues.
- Preserve `viewBox`, accessible metadata, unique IDs, CSS media queries, and local references when optimizing. Compare image-mode screenshots before and after any optimization. Measure savings before adding an optimizer dependency.
