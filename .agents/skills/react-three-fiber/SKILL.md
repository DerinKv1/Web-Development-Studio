---
name: react-three-fiber
description: Build and debug React Three Fiber and Three.js scenes. Use for interactive
  React 3D components, model viewers, WebGL scenes, Canvas/useFrame/useLoader issues,
  or explicit React Three Fiber requests.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# React Three Fiber

Read [integration notes](references/integration.md) for upstream sources and compatibility.

## Implement

1. Inspect package.json, lockfile, React/framework versions, client boundaries, existing scene code, and available assets. Use the project's package manager.
2. Check current upstream documentation and installed peer dependencies. Reviewed guidance pairs React 18 with Fiber 8 and React 19 with Fiber 9. Do not upgrade an entire application just to add a scene.
3. Define camera, lighting, assets, interaction, mobile performance budget, and fallback. Isolate the scene in reusable components and give the Canvas parent an explicit height.
4. Keep browser-dependent rendering in the framework's client boundary; use client-only loading when SSR actually requires it.
5. Call useFrame, useThree, and useLoader only from components rendered beneath Canvas. Use refs and delta time for continuous animation, React state for discrete UI changes. Avoid per-frame setState and repeated vector/material allocations.
6. Load assets with cached loaders and Suspense; provide loading/error UI and correct public or bundled asset paths. Share geometries/materials and instance repeated objects.
7. For static scenes consider frameloop="demand" and invalidate imperative changes. Keep continuous animation on an appropriate loop. Dispose only resources owned by custom code; do not destroy shared cached assets still in use.
8. Keep essential actions and content in semantic HTML. Provide DOM alternatives for mesh-only interactions, a static WebGL fallback, and reduced-motion behavior. Cap pixel ratio/postprocessing based on measured device cost.
9. Verify build/type checks and actual browser rendering: resize, pointer/keyboard interaction, reduced motion, missing assets, and WebGL failure. State which checks ran; compilation alone does not prove rendering.

Report changed files, dependency pairing, behavior, and remaining browser/asset limitations.
