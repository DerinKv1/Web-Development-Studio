# Agent skill routing — v1.4.1
Primary = preferred eligible pool, never mandatory bulk load. Conditional = activate only on matching trigger and authorized scope. Default budget 0–3 skills per phase (1–3 if needed); choose the narrowest workflow, no duplicate stacks. Lead may authorize more only for justified Engineering work. Skill instructions do not grant new permissions.
Lead selects skills by actual task, not all assigned skills. Each agent has its own Markdown contract; Codex TOML and Antigravity Markdown mirror the same primary and conditional pool. New skills are project-local snapshots, not independently activated in ChatGPT Projects.
## Role map
| Role | Primary pool | Conditional pool | AGENT.md |
| --- | --- | --- | --- |
| lead | `$studio-development-workflows`, `$plan-skill`, `$to-spec` | `$grill-me`, `$grill-with-docs`, `$to-tickets`, `$find-skills`, `$handoff`, `$retro`, `$code-review`, `$superpowers` | [Role contract](agents/lead/AGENT.md) |
| ui_ux_designer | `$studio-design-resources`, `$frontend-design`, `$frontend-ui-engineering` | `$design-taste-frontend`, `$impeccable`, `$emil-design-eng`, `$better-icons`, `$shadcn`, `$web-design-guidelines`, `$prototype`, `$build-awwwards-quality-sites`, `$superdesign`, `$apple-design` | [Role contract](agents/ui_ux_designer/AGENT.md) |
| frontend_developer | `$frontend-ui-engineering`, `$webapp-testing`, `$web-design-guidelines` | `$frontend-design`, `$impeccable`, `$vercel-react-best-practices`, `$shadcn`, `$studio-design-resources`, `$emil-design-eng`, `$animate`, `$gsap-react`, `$tdd`, `$diagnosing-bugs`, `$audit-website`, `$apple-design` | [Role contract](agents/frontend_developer/AGENT.md) |
| backend_developer | `$studio-cloud-backend`, `$api-design-principles`, `$security-best-practices` | `$supabase-development`, `$supabase-postgres-best-practices`, `$tdd`, `$diagnosing-bugs`, `$differential-review` | [Role contract](agents/backend_developer/AGENT.md) |
| motion_designer | `$animate`, `$gsap-core`, `$react-three-fiber` | `$gsap-react`, `$gsap-timeline`, `$gsap-scrolltrigger`, `$gsap-performance`, `$impeccable`, `$emil-design-eng`, `$webapp-testing`, `$shadergradient`, `$liquid-glass-js`, `$liquid-logo`, `$apple-design` | [Role contract](agents/motion_designer/AGENT.md) |
| qa_engineer | `$webapp-testing`, `$code-review`, `$security-best-practices` | `$tdd`, `$diagnosing-bugs`, `$differential-review`, `$audit-website`, `$web-design-guidelines`, `$impeccable`, `$apple-design` | [Role contract](agents/qa_engineer/AGENT.md) |
| seo_performance | `$seo-audit`, `$ai-seo`, `$audit-website` | `$web-design-guidelines`, `$webapp-testing`, `$research` | [Role contract](agents/seo_performance/AGENT.md) |

## Triggers and outputs (ChatGPT knowledge). The same rules are in each separate role file.

### lead — Lead / Orchestrator
- `$studio-development-workflows`: Choose Fast/Standard/Engineering and the relevant recipe.
- `$plan-skill`: Scope a multi-step task; skip for tiny changes.
- `$to-spec`: Translate agreed requirements into acceptance criteria.
- `$grill-me`, `$grill-with-docs`: Only for genuinely unresolved high-value decisions; prefer existing evidence.
- `$to-tickets`: Choose one when multiple independent slices need assignment.
- `$find-skills`: Actual capability gap only; verify with Lead and user-approved scope; no routine installs.
- `$handoff`, `$retro`: Transfer work or improve measured workflow after a completed cycle.
- `$code-review`: Inspect integrated diff and test evidence before release.
- `$superpowers`: Use Superpowers as an alternative to the overlapping Matt Pocock planning/development workflow when multi-step execution, authorized independent delegation, systematic debugging, TDD or verification benefit from its specific playbook. Read only the matching reference; use the default skill budget and do not run both complete methodologies in the same phase.
Deliver: Track, scoped task packets (selected skills + rationale), actual model/effort, merged review evidence and acceptance decision.

### ui_ux_designer — UI/UX Designer
- `$studio-design-resources`: Research original references and permitted assets when brief needs them.
- `$frontend-design`, `$design-taste-frontend`: Choose one for a distinctive visual identity or marketing site.
- `$frontend-ui-engineering`: Use for task-centered product UX, states, accessibility and responsive behavior.
- `$impeccable`, `$emil-design-eng`: Choose one for critique/refinement/polish; use Impeccable for broader audit and iteration, Emil for narrow interaction details.
- `$better-icons`: Only for appropriate icon selection.
- `$shadcn`: Only if the chosen stack uses it.
- `$web-design-guidelines`, `$prototype`: Check accessibility or validate a proposed flow respectively.
- `$build-awwwards-quality-sites`: Only for explicitly ambitious marketing/portfolio design, with performance and accessibility.
- `$superdesign`: Optional concept ideation when available; no extra visual pipeline by default.
- `$apple-design`: Only for Apple/HIG-informed UX, native/cross-platform conventions, accessibility or Liquid Glass review; preserve original identity, verify current claims; choose instead of overlapping general design audit.
Deliver: Original DESIGN.md, design tokens, flows, responsive/error states, asset provenance and design acceptance checks.

### frontend_developer — Frontend Developer / Engineer
- `$frontend-ui-engineering`: Implement bounded UI aligned with approved design and accessible states.
- `$webapp-testing`, `$web-design-guidelines`: Choose relevant browser/quality checks for actual changed paths.
- `$frontend-design`, `$studio-design-resources`: Only if approved design direction or references are missing; ask Lead for material identity changes.
- `$impeccable`, `$emil-design-eng`: Choose one for specific review or visual refinement, never replace approved identity without scope.
- `$vercel-react-best-practices`, `$shadcn`: Use only when React or shadcn actually applies to this stack.
- `$animate`, `$gsap-react`: Choose a single relevant animation workflow when motion is required.
- `$tdd`, `$diagnosing-bugs`: Regression or reproducible bug, one workflow at a time.
- `$audit-website`: For a website-quality or launch-readiness task; passive/authorized and no unapproved paid scanning.
- `$apple-design`: Only for Apple/HIG-informed UX, native/cross-platform conventions, accessibility or Liquid Glass review; preserve original identity, verify current claims; choose instead of overlapping general design audit.
Deliver: Scoped source changes, preview and tested interactions, build/typecheck evidence, actual skills used and risks.

### backend_developer — Backend Developer / Engineer
- `$studio-cloud-backend`, `$api-design-principles`: Choose infrastructure/data contract or API contract workflow based on task.
- `$security-best-practices`: Review authorization, input validation and privacy relevant to changed backend.
- `$supabase-development`, `$supabase-postgres-best-practices`: Only if actual stack uses Supabase/Postgres; choose the narrower skill.
- `$tdd`, `$diagnosing-bugs`: Implementation with acceptance tests or reproducible failure.
- `$differential-review`: For authorized security-relevant diffs; escalate confirmed material risks to Lead.
Deliver: Scoped API/domain/db change, examples, positive/negative authorization tests, migration/rollback plan where needed.

### motion_designer — Motion Designer
- `$animate`: Purposeful state/feedback motion, interactions and reduced motion.
- `$gsap-core`, `$gsap-react`, `$gsap-timeline`, `$gsap-scrolltrigger`: When GSAP is already chosen, use only the matching module(s).
- `$react-three-fiber`: Only for a genuine 3D React scene.
- `$gsap-performance`: Profile measured GSAP rendering bottlenecks.
- `$impeccable`, `$emil-design-eng`: Targeted motion critique or fine interaction details, not duplicate pipelines.
- `$webapp-testing`: Verify fallback, reduced motion, screen sizes and controls.
- `$shadergradient`, `$liquid-glass-js`, `$liquid-logo`: Only for explicitly requested specialized visual effects; select one, preserve fallback and avoid duplicate motion stacks.
- `$apple-design`: Only for Apple/HIG-informed UX, native/cross-platform conventions, accessibility or Liquid Glass review; preserve original identity, verify current claims; choose instead of overlapping general design audit.
Deliver: Storyboard or scoped animations, reduced-motion fallback and observed performance/browser evidence.

### qa_engineer — QA & Security / QA Engineer
- `$webapp-testing`: Independent acceptance, interaction and regression checks.
- `$code-review`: Review actual diff and maintainability.
- `$security-best-practices`: Check secure behavior for relevant changes.
- `$tdd`, `$diagnosing-bugs`: Define regression test or reproduce and isolate bug; patch only if separately scoped.
- `$differential-review`: Authorized security-sensitive PR/commit/diff; evidence and remediation, no intrusive probes.
- `$audit-website`: Website readiness or public-route quality checks; manual/available tools only if scanner absent.
- `$web-design-guidelines`, `$impeccable`: Accessibility or visual quality checks, select only when relevant.
- `$apple-design`: Only for Apple/HIG-informed UX, native/cross-platform conventions, accessibility or Liquid Glass review; preserve original identity, verify current claims; choose instead of overlapping general design audit.
Deliver: Prioritized blockers with evidence (P0–P3), coverage limits, suggested remediation and retest results.

### seo_performance — SEO & Performance Specialist
- `$seo-audit`: Technical/on-page search issue; use actual URLs and evidence.
- `$ai-seo`: AI search visibility or GEO readiness; no promised rankings.
- `$audit-website`: Website-wide quality audit, bounded passive sample then fix/retest as authorized.
- `$web-design-guidelines`, `$webapp-testing`: Check relevant implementation/accessible content or rendered behaviors.
- `$research`: Only for source/market evidence gaps; exclude private data from web search.
Deliver: Prioritized SEO/GEO/performance findings, actual metrics or unknowns, route/source evidence and recheck.

## Discovery and constraints
If no bundled skill fits, Lead uses `$find-skills` to verify actual source, license, scope and runtime compatibility, then obtains any required approval before integrating. Existing installed skills can be used if accessible and within scope. New CLI/MCP access, billable operations and broader permissions are not authorized by role assignment.
Impeccable, Differential Review and Audit Website are portable adaptations. Native CLI/plugins/hosted MCP not installed; Anthropic Frontend Design preserves upstream skill body. Differential Review is defensive and read-only by default. The previously unaccepted improve-codebase-architecture skill is not included in v1.3.

Antigravity native identifiers and model tiers are in ROLE_SKILL_MAP.json. All role skill references are eligible pools, never auto-preload. Use /skill-name if available or open the selected SKILL.md directly.

Model preference is separate from native tier and skill pool: refer to ROLE_SKILL_MAP.json and ANTIGRAVITY_MODEL_POLICY.md.
