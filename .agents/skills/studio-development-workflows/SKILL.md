---
name: studio-development-workflows
description: Select and run a Development Studio recipe (UI design-to-code, SaaS vertical
  slice, disciplined development, QA loop, or motion). Use for planning or executing
  a scoped feature when a repeatable multi-stage workflow improves outcome. Not for
  tiny isolated edits.
---

# Studio Development Workflows
Pick one recipe matching WORKFLOWS.md and task risk; retain Lead track, model policy, approvals and acceptance gates. Do not stack overlapping processes.
- Distinctive UI: studio-design-resources, one of design-taste-frontend (marketing) or frontend-ui-engineering (product), then emil-design-eng for interaction review and animate only where motion serves a purpose. Use shadcn/registry when applicable. Verify actual screenshots at mobile and desktop and accessible states.
- Design-to-code: owned/authorized Figma or provided design, tokens/states -> component implementation -> visual/accessibility check. Use studio-design-resources only if gaps remain. Do not create a clone of proprietary UI.
- QA: reproduce with webapp-testing, use diagnosing-bugs or tdd for the failing scenario, fix minimally, rerun exact case and adjacent checks; audit specific accessibility/performance or SEO risks. Record failed-before/passed-after or explain missing evidence.
- Disciplined development: choose Matt Pocock skills (plan-skill or to-spec, to-tickets if multiple slices, implement-spec/tdd, code-review, handoff) OR Superpowers; never automatically run both. If requirements are settled, skip interview. Do not create external tickets unless authorized.
- Full-stack SaaS: use studio-cloud-backend for architecture/auth/API/data and preview; build a single vertical slice first; verify tenant separation, failure paths, migrations and rollback. Use mcp-builder only for MCP development, not merely connecting an existing MCP.
- Motion: storyboard, choose the existing runtime (CSS/Motion/GSAP/R3F), use animate and the relevant GSAP skills only as needed, test reduced motion and real target-device budget.
Source recipes: https://agenticskills.io/workflows/distinctive-ui ; https://agenticskills.io/workflows/web-app-qa-loop ; https://agenticskills.io/workflows/disciplined-development ; https://agenticskills.io/workflows/fullstack-saas .
Return track, selected skill names and tools actually used, acceptance evidence, blocked steps and handoff. For tools not present, use the existing project runner or approved connector; mark unavailable honestly.
