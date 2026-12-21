# Integration notes

Reviewed on 2026-10-11 using the GitHub plugin. These notes are authored integration guidance, not an upstream skill or a bundled runtime. Refresh APIs against the installed release before implementation.

Source repository: https://github.com/collidingScopes/liquid-logo
Reviewed default branch: main
Reviewed complete tree SHA: c733c38a043009b873cb9a6062c0defa9c70ee7d
Reviewed README blob SHA: 1197a95b4fe10b39cf24ae427b412a32c5ae4cd0
README: https://github.com/collidingScopes/liquid-logo/blob/main/README.MD
No SKILL.md was found in the complete repository tree.

## Integration facts

- Root application contains main.js, shaders.js, vertex-shader.glsl, fragment-shader.glsl, gui-controls.js, presets.js, background-removal.js, canvasVideoExport.js, index.html, and styles.css.
- No root npm package or upstream SKILL.md was found. The nested mp4-muxer-main folder is an export dependency, not a LiquidLogo library API.
- shaders.js fetches GLSL files using relative URLs. main.js uses a named canvas element, GUI/control globals, and a WebGL context with preserveDrawingBuffer.
- Renderer resizes and centers logos, stores aspect ratio, replaces the existing texture, and updates uniforms for time, speed, color, noise, opacity, logo scale, and interaction strength.
- Main animation uses requestAnimationFrame. Page-unload cleanup handles the animation frame and logo texture, but a component adapter needs more complete resource/listener cleanup.
- PNG uses canvas capture. MP4 path uses VideoEncoder plus Mp4Muxer; fallback uses MediaRecorder and browser detection. Reviewed fallback labels output MP4 without robust MIME negotiation, so patch/verify export before promising a working MP4 on every browser.
- Do not reuse upstream user-agent detection as reliable feature detection. Validate supported codec configuration and actual resulting file format.

## Example requests

- “Animate my uploaded logo as liquid metal”: use the supplied asset and inspect edge quality/transparency.
- “Export a transparent MP4”: resolve a suitable alpha-capable format and verify it instead of promising unsupported output.
