# Integration notes

Reviewed on 2026-10-11 using the GitHub plugin. These notes are authored integration guidance, not an upstream skill or a bundled runtime. Refresh APIs against the installed release before implementation.

Source repository: https://github.com/pmndrs/react-three-fiber
Reviewed default branch: master
Reviewed complete tree SHA: 9e53355ce499ea518ac3729de7fd4dcc06d8cdb9
Reviewed README blob SHA: d14eaf7e8981c0692b438bb24f0ae8df5b2c58cd
README: https://github.com/pmndrs/react-three-fiber/blob/master/readme.md
No SKILL.md was found in the complete repository tree.

## Integration facts

- Package: @react-three/fiber, with three; TypeScript projects also need compatible @types/three.
- Reviewed README pairs Fiber 8 with React 18 and Fiber 9 with React 19. Recheck future versions before dependency changes.
- Canvas hosts scene components. Animation hooks run under its context. Prefer delta-based ref mutation, reusable objects, and cached loaders.
- Review current docs/API/canvas.mdx, hooks.mdx, events.mdx, and advanced/scaling-performance.mdx when implementing advanced behavior.
- Existing source documents performance pitfalls including per-frame setState, object allocation, repeated mounts, and uncached loaders.

## Example requests

- “Build a rotating product viewer in my React 18 app”: select a compatible Fiber version, provide DOM interaction and static fallback, and verify rendering.
- “My useFrame hook crashes outside Canvas”: inspect component placement before changing dependencies.
