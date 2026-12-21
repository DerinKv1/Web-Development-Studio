---
name: shadergradient
description: Integrate animated shader backgrounds with ruucm/shadergradient and @shadergradient/react.
  Use for ShaderGradientCanvas/ShaderGradient setup, branded moving gradients, customization
  URLs, SSR/version issues, or performance tuning.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# ShaderGradient

Read [integration notes](references/integration.md) for package distinctions and API sources.

## Implement

1. Inspect framework, React version, lockfile, Fiber/Three dependencies, target placement, palette, and motion requirements. Check current upstream documentation and installed types before edits.
2. Use @shadergradient/react for React; do not substitute legacy shadergradient-old. For Vue/Nuxt use the dedicated @shadergradient/vue documentation instead of React code.
3. Match Fiber to React: reviewed guidance pairs React 18/Fiber 8 and React 19/Fiber 9. Treat broad peer ranges as insufficient evidence of every working combination. Preserve the project's dependency constraints.
4. Use the project's package manager. Upstream recommends @shadergradient/react, @react-three/fiber, three, three-stdlib, camera-controls, plus @types/three for TypeScript; recheck the current release before installing.
5. Render ShaderGradient inside ShaderGradientCanvas in an isolated client component. Give the parent dimensions and positioning, keep semantic content above it, and disable pointer interception for decorative layers.
6. Use control="props" for explicit props or control="query" plus a validated urlString for supplied customization URLs. Avoid conflicting modes and undocumented properties.
7. Establish color palette and camera framing before tuning speed/displacement. Start with conservative pixelDensity. Honor reduced motion with animate="off" or a static fallback. Provide a CSS gradient during loading and WebGL failure.
8. Use lazy loading/visibility handling where useful; verify whether hidden canvases stop work. Use a framework-supported client-only boundary when needed instead of blindly changing Next.js aliases/configuration.
9. Verify build/types and browser rendering, resize, contrast, client navigation, reduced motion, asset failures, and mobile GPU cost. Report dependencies, final settings, fallback, and actual checks.

Produce or edit application code; do not imply the effect runs inside an ordinary text-only ChatGPT response.
