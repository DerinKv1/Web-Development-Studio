---
name: web-design-guidelines
description: Review web interfaces and UI code for accessibility, responsive behavior,
  usable forms, interaction feedback and design-system consistency. Use when asked
  to audit a UI, check accessibility, review UX or inspect web interface quality before
  release.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# Web Design Guidelines

Adapted for ChatGPT/Codex from [Vercel's Web Design Guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md). This is a compact self-contained review workflow, not a verbatim copy of its pinned guidelines. Consult the upstream guidelines and applicable WCAG criteria and current framework guidance when accessible.

## Audit workflow

1. Identify the exact pages, components, target devices and key user journeys. Read repository design-system instructions. Review source code and, when available and authorized, inspect the running application on desktop and mobile.
2. Inspect semantic elements, accessible names, landmarks, heading hierarchy, alternative text, explicit labels, error descriptions, keyboard navigation, logical focus order, visible focus, dialogs with focus containment and restoration, and status announcements. Identify contrast and reliance on color; use measured contrast when possible and mark unknowns.
3. Inspect responsive breakpoints, reflow, touch targets, overflow, long text, loading and empty states, meaningful button/links, disabled and error states, confirmation of dangerous actions, and prevention of accidental duplicate submission.
4. Check interactions for useful feedback, reduced-motion support, understandable labels, consistent spacing and typography, clear navigation, and avoidance of accessibility-regressing custom controls. Do not confuse subjective style preferences with measurable usability defects.
5. Test critical flows with keyboard only, screen-size changes, zoom and reduced motion; run accessible tooling if already available. Do not claim full WCAG compliance from automated tests alone. Use webapp-testing for reproducible evidence.
6. Present findings by severity and affected user journey. Reference file:line or exact page/component, evidence, impact, applicable rule when known, suggested fix and retest steps. Separate verified issues from untested hypotheses.
7. For audit requests, do not change files without user authorization. For requested fixes, keep design intent, preserve behavior, and rerun relevant checks before reporting success.

Provide top-priority actionable findings first. Distinguish accessibility from visual taste.
