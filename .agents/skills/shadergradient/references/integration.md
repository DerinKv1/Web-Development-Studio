# Integration notes

Reviewed on 2026-10-11 using the GitHub plugin. These notes are authored integration guidance, not an upstream skill or a bundled runtime. Refresh APIs against the installed release before implementation.

Source repository: https://github.com/ruucm/shadergradient
Reviewed default branch: main
Reviewed complete tree SHA: 68bdd740037a11c639f8b91fd775949c71d718d0
Reviewed README blob SHA: 9d00efb23ca404e26c9998d896cbf889025ae4bc
README: https://github.com/ruucm/shadergradient/blob/main/README.md
No SKILL.md was found in the complete repository tree.

## Integration facts

- React package: @shadergradient/react. It exports ShaderGradientCanvas and ShaderGradient; v2 renderer does not ship built-in store/UI.
- @shadergradient/ui is a separate ESM bundle; reviewed README says it is not published to npm. Do not recommend npm installation without rechecking.
- Vue support uses @shadergradient/vue; inspect packages/shadergradient-vue/README.md for that framework.
- React example: render ShaderGradient as a child of ShaderGradientCanvas with a sized parent. Canvas accepts pixelDensity, fov, lazyLoad, threshold, and rootMargin according to README; verify types for the installed release.
- Gradient settings include type (plane/sphere/waterPlane), animate (on/off), color1/color2/color3, uSpeed, uStrength, uFrequency, cDistance, and cPolarAngle.
- Query configuration uses control='query' and urlString; explicit configuration uses control='props'.
- Reviewed README says React 18/Fiber 8 or React 19/Fiber 9, and specifically Next 15 App Router requires React 19/Fiber 9. Manifest has broader peers (including three >=0.150.0), while README recommends three >=0.158.0; verify the target release rather than relying on the permissive range.
- Reviewed package manifest reports 2.4.24; this is a repository snapshot, not proof of the latest published npm version.

## Example requests

- “Make a Sustina-colored animated hero”: use brand colors, semantic HTML above the canvas, conservative density, and reduced-motion/static fallback.
- “Gradient fails in Next App Router”: inspect React/Fiber pairing and client boundary before adding aliases.
