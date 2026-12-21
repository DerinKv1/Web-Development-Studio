---
name: liquid-logo
description: Adapt collidingScopes/liquid-logo for liquid metal WebGL logo animation,
  integration, PNG frames, or video export. Use for explicit liquid-logo requests,
  animated metallic marks, GLSL logo textures, or browser/export pipeline debugging.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# Liquid Logo

Read [integration notes](references/integration.md) before adapting the application or promising output formats.

## Implement

1. Resolve logo asset, palette, destination, and required export dimensions/duration. Use project context for integration; ask only for essential missing asset/output details.
2. Fetch current source through GitHub tools or a checkout. Review main.js, shaders.js, GLSL files, presets.js, gui-controls.js, background-removal.js, canvasVideoExport.js, and index.html script order. Preserve upstream and bundled dependency licenses when copying.
3. Treat upstream as a browser application with globals and named DOM controls, not an npm LiquidLogo component. Run an isolated local app or deliberately refactor initialization into a component-owned renderer; replacing just the canvas is insufficient.
4. Serve over HTTP because shaders.js fetches vertex-shader.glsl and fragment-shader.glsl. Preserve or adapt their asset paths. Detect null WebGL/shader failure before initialization continues; show a static logo fallback.
5. Use clean edges, inspect background removal/transparency, preserve aspect ratio, center the texture, and bound image/render dimensions. Do not promise perfect automatic background removal.
6. Customize actual shader uniforms/presets while retaining logo identity. Prefer supplied assets over third-party demo marks. Include accessible HTML text or an image alternative.
7. Manage play/pause and time; stop unneeded frames when hidden or reduced motion is requested. Cancel animation frames/export intervals, remove listeners, destroy GUI, release owned GL resources, close encoders, stop media tracks, and revoke object URLs on cleanup.
8. Capture a freshly rendered PNG frame and inspect size/alpha. For video feature-detect VideoEncoder codec support or MediaRecorder MIME support. Keep the actual container, MIME type, and filename consistent; do not label WebM as MP4. Do not promise transparent MP4; verify an alpha-capable format if transparency matters.
9. Verify browser rendering, resize, upload replacement, pause/resume, remount, and fallback; run build checks if applicable. Inspect exported files and representative video frames before claiming delivery.

Return the actual artifact or changed application files and report export format, checks, and material browser limitations.
