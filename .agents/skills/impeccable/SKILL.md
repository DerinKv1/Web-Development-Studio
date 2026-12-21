---
name: impeccable
description: Design, redesign, shape, critique, audit, polish, simplify, harden, or
  animate a frontend interface. Use for marketing websites, landing pages, dashboards,
  product UI, forms, component systems, accessibility, motion, hierarchy, typography,
  and responsive refinements; not for backend-only work.
---

# Impeccable design workflow (portable edition)

A design-direction and quality workflow adapted from Impeccable by Paul Bakaus. This edition is self-contained; it does not include the native CLI, hooks, browser extension or live picker.

## 1. Establish intent

Read the project brief, current UI, implementation conventions, and PRODUCT.md / DESIGN.md if available. Identify the page's main job, audience, context, constraints, and critical actions. Honor an explicitly selected aesthetic and factual content. Distinguish refinement (retain identity, content, function and scope) from redesign (new visual identity while retaining product facts and required behavior). Use the user's brief as authority. If the target is unclear, ask a focused question only if necessary.

Choose the predominant use mode:
- Persuade: clarify offer, trust, proof, and one primary next action; use meaningful imagery and distinctive art direction.
- Operate: optimize repeated work, scanability, predictable controls, dense data where warranted, and error recovery.
- Read: legible content hierarchy, useful navigation and comfortable measure.
- Experience: prioritize the subject or artwork; make immersion deliberate without compromising controls.

## 2. Route the request

Choose one or more targeted passes rather than run every pass for every task.

| Intent | Pass |
| --- | --- |
| New UI or redesign | Shape a compact brief, compare viable composition concepts, choose design direction and implement |
| Critique / audit | Inspect actual rendered interface against goals, accessibility, responsive behavior, consistency and performance; rank evidence-backed issues |
| Polish / layout / typeset | Refine alignment, spacing rhythm, type scale, density, hierarchy and components; preserve scope |
| Bolder / quieter / colorize / distill | Introduce or remove visual emphasis strategically; retain contrast and clarity |
| Animate / delight | Motion that communicates state, feedback or narrative; keep keyboard actions usable and honor reduced motion |
| Harden / onboard / clarify / adapt | Empty, loading, error, disabled and success states; clear labels, content overflow, orientation and small-screen behavior |
| Document / extract | Capture reusable components, color, typography, spacing, radius and motion tokens in a design document |
| Optimize | Measure rendering and asset costs using available profiling tools; prioritize measured bottlenecks |

For a new design, produce a short design direction with actual content, visual concept, type roles, color roles, spacing, responsive behavior and one memorable feature. Prefer original composition and appropriate real visual assets. Do not copy a proprietary design or depend on unlicensed content.

## 3. Quality floor

- Verify hierarchy from a quick glance, clear affordances and consistent controls.
- Avoid decorative labels, arbitrary numbers, gratuitous cards or animation, fabricated metrics and generic filler.
- Use semantic headings, labels, accessible names, keyboard navigation and visible focus. Test contrast and reduced motion where evidence is available.
- Inspect narrow and wide viewports; check content overflow, long text, focus order and states. Respect the existing framework and tokens; use CSS selectively.
- Check that interactions work: navigation, forms, empty states, and failure paths. Keep assets appropriately sized.
- Preserve user-approved product truth and behavior; do not add external services or dependencies just for decoration.

## 4. Verify and hand off

Inspect rendered results using the available browser/screenshot tool; inspect code, run project checks and test affected interactions when the environment allows. Iterate on concrete issues. When there is no browser or test runtime, clearly label what remains unverified; never claim visual or accessibility tests passed without evidence.

Deliver a concise design rationale, prioritized critique or implemented changes, what was tested, and open limitations. For a critique, use impact, evidence, suggested fix and confidence per finding. For new UI, retain design tokens/documentation only when useful or requested.

Source: https://github.com/pbakaus/impeccable and https://impeccable.style/ (Apache-2.0). Modified into a standalone personal skill; no native scripts or plugin features are included. See LICENSE and NOTICE.md.
