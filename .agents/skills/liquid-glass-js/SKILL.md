---
name: liquid-glass-js
description: Integrate and adapt dashersw/liquid-glass-js refractive glass containers
  and buttons. Use for explicit liquid-glass-js requests, nested WebGL glass controls,
  or debugging its Container/Button background snapshot rendering.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# Liquid Glass JS

Read [integration notes](references/integration.md) before choosing an integration strategy.

## Implement

1. Inspect framework, script rules, controls, background content, browser targets, and existing styles. For general glass styling use this library only when its refraction justifies the cost.
2. Fetch and review current container.js, button.js, glass.css, and necessary styles through GitHub tools or a checkout. Preserve MIT notices when copying source and scope vendor CSS to avoid demo style collisions.
3. Treat the reviewed source as classic browser scripts, not a published npm package or native React component. Load html2canvas before container.js, then button.js. Mount after the DOM exists, append instance.element to its host, and use addChild for nested library instances.
4. Inspect snapshot capture and refresh behavior before promising continuously live backgrounds. Recapture after fonts/assets or dynamic changes only as necessary; avoid capture every animation frame. Check CORS and same-origin assets when capture fails.
5. Build a lifecycle adapter for SPA frameworks and test repeated mounts and Strict Mode. The reviewed source has no public destroy method: do not invent instance.destroy(). Add cleanup for scroll/click listeners, initialization timers, registry entries, and owned GL resources as needed.
6. Supply semantic controls, keyboard activation, focus indication, labels, and readable contrast. Upstream Button uses div elements; pointer click alone is insufficient.
7. Provide CSS glass or opaque fallback after context, shader, capture, or asset failure. Respect reduced motion if adding animation. Keep context counts modest and avoid decorative rendering across dense forms/tables.
8. Verify actual browser rendering, nested controls, scrolling, resize, changing backgrounds, remounts, keyboard use, and mobile cost. Run build/type checks where applicable.

Verify source behavior rather than repeating README browser claims: reviewed source requests WebGL 1 although README says WebGL 2. Report vendor patches, fallback behavior, and checks that could run.
