# WORKFLOWS — Çalıştırılabilir geliştirme reçeteleri
Ortak adımlar: intake → preflight (repo/branch/stack/tools/risks) → track seç → acceptance criteria → scope/task packet → implement/test → independent review (gerekliyse) → Lead integration → release gate → handoff.
## Fast Track (ufak değişiklik / düşük risk) — Codex Astra medium / Antigravity Neon High / Helium Medium, accessible fallback
Lead: brief ve kabul kriterleri (1–5 maddelik), doğrudan değişiklik; ihtiyaç varsa bir worker. Hedefli test ve smoke evidence. Teslim: diff/sonuç/eksik test. Scope büyürse Standard.
## Standard Track (MVP, kurumsal site, özellik) — Codex Astra medium / Antigravity Neon High / Helium Medium, accessible fallback
Grill Me/Grill with Docs → PRD/spec → UI & teknik yaklaşım → user approval of material decisions → To Tickets → parallel independent slices → TDD/implementation → QA → Lead review → preview. Her bağımsız slice end-to-end doğrulanabilir.
## Engineering Track (auth, prod data, AI agency, karmaşık simülasyon, SaaS) — Codex Astra high/xhigh / Antigravity Neon High / Helium Medium, accessible fallback
Standard + threat model, ADR, data contracts, integration/negative tests, migration plan, observability, performance evidence, rollback and release checklist. Ücretli/prod/critical gate durdur ve onay iste.
## Recipes
| Recipe | Trigger | Steps / skills / MCP | Exit evidence |
|---|---|---|---|
| Distinctive UI | brief var Figma yok | Refero/Godly/Inspo → özgün DESIGN.md → Taste veya Frontend Design (birini seç) → component selection → Emil veya Impeccable (uygun olanı seç) → browser | screenshot by breakpoint + token adherence |
| Design-to-Code | sahip olunan Figma | Figma design metadata → tokens/states → Frontend UI Engineering → preview → visual audit | design mapping, accessibility evidence |
| QA Loop | UI değişikliği/bug | Playwright + DevTools → repro → TDD regression → fix → rerun → audit-website (opsiyonel) | failed-before/passed-after or equivalent, console/network |
| Disciplined Development | özellik/bug | Matt workflow veya Lead conditional $superpowers (birini seç; sadece gereken playbook) → test → review → verify | diff + checks |
| Full-stack SaaS | ürün/MVP | PRD → API/data/auth → vertical slice → GitHub → Vercel preview/Supabase dev → Sentry (ops.) | integration + access checks |
| Database & Backend | API/migration | schema/contracts → test → staged migration → rollback → negative authorization tests | migration dry-run/test and restore plan |
| Security Review | critical paths | Security Best Practices → threat model; yetkili diff için differential-review; Snyk yalnız erişim/izin doğrulanırsa → prioritized findings | finding severity, file:line, remediation, retest |
| CI repair | failing PR | GH Fix CI or logs → diagnose → minimal change → rerun | failing check and new observed result |
| Production Debug | incident | read-only logs/Sentry + GitHub → root cause → regression test → staged PR | redacted evidence, no direct prod mutation |
| SEO / GEO | public website | technical crawl, metadata, schema, sitemap, crawlability, source/claim clarity, PageSpeed baseline → prioritized fixes → recheck | measured changes; no ranking promise |
| Antigravity handoff | specialized environment | task packet + branch/scope/commit base → external agent (if available) → evidence → Lead merge review | actual return, not simulated |
| Motion/3D | narrative or sim | storyboard + use-case → GSAP/Motion OR R3F/Spline → reduced motion/fallback → device test | video/screenshots + frame/perf notes |
AgenticSkills reference: https://agenticskills.io/workflows (adapted; not automatically installed or executed).

## Native recipes v1.3
Invoke $studio-development-workflows for a scoped feature; $studio-design-resources for reference lookup; $studio-cloud-backend for backend/SaaS integration. Use native bundled skill paths from SKILLS.md; preserve the existing tracks, model policy, and release checks. AgenticSkills workflow sources: https://agenticskills.io/workflows/distinctive-ui ; https://agenticskills.io/workflows/web-app-qa-loop ; https://agenticskills.io/workflows/disciplined-development ; https://agenticskills.io/workflows/fullstack-saas . Adapt recipes rather than run their third-party installation commands verbatim.

## Role skill selection gate
Before each phase Lead consults AGENT_SKILL_ROUTING.md, sets the actual selected skill names and triggers in TASK_PACKET.md, and avoids redundant skill stacks. For new UI use frontend-design or the targeted Taste/frontend engineering route; for refinement choose impeccable or Emil as appropriate; for authorized sensitive diffs use differential-review; for public-site QA/audit use audit-website with available tools. Record actual usage in EVALUATION.md and verify rather than assume.

Platform adapter: follow the active platform model policy and report actual runtime/model. No mandatory duplicate skill workflow.

Apple/HIG review recipe: confirm platform/brief → select $apple-design → targeted original UI audit (hierarchy, controls, typography, contrast, states, motion) → scoped recommendations → preview/keyboard/contrast evidence; no duplicate full design audit.

Antigravity: native Orchestrator plans/executes inside the main session. Avoid repeating planning and assignment for the same slice. See ANTIGRAVITY_MODEL_POLICY.md and actual model selector.
