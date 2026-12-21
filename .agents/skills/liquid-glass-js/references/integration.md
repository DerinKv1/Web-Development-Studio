# Integration notes

Reviewed on 2026-10-11 using the GitHub plugin. These notes are authored integration guidance, not an upstream skill or a bundled runtime. Refresh APIs against the installed release before implementation.

Source repository: https://github.com/dashersw/liquid-glass-js
Reviewed default branch: main
Reviewed complete tree SHA: 78cb6ccb0b9987bb60a88b14ccbd13a9e6e8ab2a
Reviewed README blob SHA: c08d3a30d960020ff7a5d0c06275d860e54eb638
README: https://github.com/dashersw/liquid-glass-js/blob/main/README.md
No SKILL.md was found in the complete repository tree.

## Integration facts

- Root contains container.js, button.js, glass.css and demo files; no package.json or upstream SKILL.md was found.
- Load html2canvas first, then container.js, then button.js. Constructor output is instance.element.
- Container options include borderRadius, type (rounded/circle/pill), and tintOpacity. Methods include addChild, removeChild, and updateSizeFromDOM.
- Button extends Container; options include text, size, type, onClick, warp, and tintOpacity.
- Source creates div controls with textContent, records Container.instances, takes a page snapshot through html2canvas, and attaches a scroll listener.
- Source requests getContext('webgl'); the README's WebGL 2 and browser compatibility claims require verification. No public destroy/dispose method was found.
- Plan cleanup and snapshot refresh explicitly; removing a DOM element alone does not remove a registry entry or window listener.

## Example requests

- “Add liquid-glass navigation to React”: vendor reviewed scripts with a lifecycle adapter, preserve semantic navigation, and check repeated mounts.
- “Background is stale after content changes”: inspect the page snapshot and recapture strategy before modifying shader uniforms.
