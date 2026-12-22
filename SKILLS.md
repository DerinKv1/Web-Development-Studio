# SKILLS — Native cross-platform integration v1.4.1
Each listed **bundled** skill has a real .agents/skills/<name>/SKILL.md plus selected supporting files. Codex and Antigravity discover repo skills; explicitly use $skill-name (Codex) or /skill-name (Antigravity) or read the project file when name duplicates a user/global skill. Only activate 1–3 relevant skills per task phase (more only for justified Engineering work); avoid redundant planning, design or motion stacks. Do not preload every SKILL.md or supporting file. See SKILL_LOCK.json for provenance and file checksums, and run scripts/validate_studio.py for integrity. Installation here is project-local; not a live ChatGPT Project/custom-agent or global install.
## Bundled (actual native project files)
- `$apple-design` — MIT plugin variant; Apple/HIG UX review, platform conventions, accessibility and Liquid Glass; no Apple full-text HIG bundle.
- `$ai-seo` — verified upstream/plugin adaptation
- `$animate` — verified upstream/plugin adaptation
- `$api-design-principles` — existing user skill / studio workflow
- `$better-icons` — existing user skill / studio workflow
- `$build-awwwards-quality-sites` — verified upstream/plugin adaptation
- `$code-review` — existing user skill / studio workflow
- `$design-taste-frontend` — verified upstream/plugin adaptation
- `$diagnosing-bugs` — existing user skill / studio workflow
- `$emil-design-eng` — verified upstream/plugin adaptation
- `$find-skills` — existing user skill / studio workflow
- `$frontend-ui-engineering` — verified upstream/plugin adaptation
- `$grill-me` — existing user skill / studio workflow
- `$grill-with-docs` — existing user skill / studio workflow
- `$gsap-core` — verified upstream/plugin adaptation
- `$gsap-performance` — verified upstream/plugin adaptation
- `$gsap-react` — verified upstream/plugin adaptation
- `$gsap-scrolltrigger` — verified upstream/plugin adaptation
- `$gsap-timeline` — verified upstream/plugin adaptation
- `$handoff` — existing user skill / studio workflow
- `$implement-spec` — existing user skill / studio workflow
- `$liquid-glass-js` — existing user skill / studio workflow
- `$liquid-logo` — existing user skill / studio workflow
- `$plan-skill` — existing user skill / studio workflow
- `$prototype` — existing user skill / studio workflow
- `$react-three-fiber` — existing user skill / studio workflow
- `$research` — existing user skill / studio workflow
- `$retro` — existing user skill / studio workflow
- `$security-best-practices` — existing user skill / studio workflow
- `$seo-audit` — verified upstream/plugin adaptation
- `$shadcn` — verified upstream/plugin adaptation
- `$shadergradient` — existing user skill / studio workflow
- `$studio-cloud-backend` — existing user skill / studio workflow
- `$studio-design-resources` — existing user skill / studio workflow
- `$studio-development-workflows` — existing user skill / studio workflow
- `$supabase-development` — existing user skill / studio workflow
- `$supabase-postgres-best-practices` — verified upstream/plugin adaptation
- `$superdesign` — existing user skill / studio workflow
- `$superpowers` — existing user skill / studio workflow
- `$tdd` — existing user skill / studio workflow
- `$to-spec` — existing user skill / studio workflow
- `$to-tickets` — existing user skill / studio workflow
- `$vercel-react-best-practices` — existing user skill / studio workflow
- `$web-design-guidelines` — existing user skill / studio workflow
- `$webapp-testing` — existing user skill / studio workflow

- `$audit-website` — MIT; standalone audit workflow; scanner/MCP optional and not installed.
- `$differential-review` — CC BY-SA 4.0; defensive authorized diff-review adaptation, no plugin agents/executable dependencies.
- `$frontend-design` — Apache-2.0; upstream skill body retained; normalized personal-skill metadata.
- `$impeccable` — Apache-2.0; standalone portable workflow; no native CLI, hooks, extension or live picker.

## Role-based selection
Read [AGENT_SKILL_ROUTING.md](AGENT_SKILL_ROUTING.md) for exact primary and conditional pools, thresholds, trigger conditions and role contracts. Lead supplies selected names in each task packet. Use the smallest relevant set; do not preload all skills. Skills not present in SKILL_LOCK.json are not bundled: only actual available runtime tools may be used.
    
## Runtime plugin skills and discovery candidates (external unless bundled)
Native Vercel skills, Figma and OpenSEO are optional if the actual runtime provides them. The four additions are bundled; Impeccable, Differential Review and Audit Website are portable standalone adaptations. The source plugins, Impeccable native CLI/hooks, scanner CLI/MCP and full Trail of Bits collection are NOT installed. Anthropic Frontend Design is the upstream body with normalized metadata. Previously unaccepted improve-codebase-architecture is excluded (not an installation candidate). Use codebase-design/domain-modeling for architecture work when bundled or available. No automatic installation of unknown tools.

## Prior discovery catalog — historical leads
Prioritize the smallest relevant skill set; catalog status is a discovery snapshot, not proof of installation or full compatibility. Verify exact version, SKILL.md, scripts, permissions, license, provider/client support; do not execute unreviewed installations. If unavailable, use equivalent documented workflow and report. No blanket installs.
| Category | Skill names | Trigger | Discovery status | Source |
| --- | --- | --- | --- | --- |
| Core | grill-me / grill-with-docs | requirements, ADR | available in previous catalog | https://github.com/mattpocock/skills |
| Core | plan-skill / to-spec / to-tickets | scope/tickets | available in previous catalog | https://github.com/mattpocock/skills |
| Core | implement-spec / tdd / diagnosing-bugs / code-review / handoff / retro | execute/review/handoff | available in previous catalog | https://github.com/mattpocock/skills |
| Core | setup-matt-pocock-skills / wayfinder / prototype / domain-modeling / codebase-design | domain & big tasks; setup once | available in previous catalog | https://github.com/mattpocock/skills |
| Core | superpowers | alternative development loop, not duplicate | available in previous catalog | https://github.com/obra/superpowers |
| Core | task-master | optional complex backlog | available in previous catalog | https://github.com/eyaltoledano/claude-task-master |
| Core | find-skills | discover only for real gap | available in previous catalog | https://github.com/vercel-labs/skills |
| UI | design-taste-frontend / high-end-visual-design | landing/portfolio not operational dashboard | available in previous catalog | https://github.com/Leonxlnx/taste-skill |
| UI | impeccable / frontend-ui-engineering | product UI / visual audit | bundled in v1.3 | https://impeccable.style/ |
| UI | figma-generate-design / figma-design-to-code / figma-generate-library | Figma design | available in previous catalog | https://developers.figma.com/docs/figma-mcp-server/ |
| UI | web-design-guidelines / vercel-react-best-practices | a11y, UX and React quality | available in previous catalog | https://github.com/vercel-labs/agent-skills |
| UI | superdesign / better-icons / diagram-design | design support / icons / diagrams | available in previous catalog | https://skills.sh/ |
| UI | frontend-design | alternative design direction | bundled in v1.3 | https://github.com/anthropics/skills |
| UI | build-awwwards-quality-sites | motion-rich marketing | candidate | https://github.com/MengTo/Skills |
| UI | emil-design-eng / animate | interaction detail; appropriate motion | candidate | https://github.com/emilkowalski/skills |
| UI | shadcn | component standard / registry | candidate | https://agenticskills.io/skills/shadcn |
| UI | 21st skill | component lookup | candidate | https://21st.dev/mcp |
| Motion | react-three-fiber / shadergradient / liquid-glass-js / liquid-logo | specialized effects only | available in previous catalog | https://github.com/pmndrs/react-three-fiber |
| Motion | gsap-core / gsap-timeline / gsap-scrolltrigger / gsap-react / gsap-performance | motion engine | candidate | https://github.com/greensock/gsap-skills |
| Backend | api-design-principles / supabase-development / supabase-postgres-best-practices | contracts/data | available in previous catalog | https://github.com/supabase/agent-skills |
| Backend | vercel:create-a-backend / auth / vercel-functions | Vercel-specific backend | available in previous catalog | https://vercel.com/docs |
| AI | ai-sdk / build-agents / workflow / mcp-builder / ai-application-security | LLM, tools, governance | available in previous catalog | https://ai-sdk.dev/ |
| DevOps | vercel:deployments-cicd / vercel-cli / env-vars / verification / vercel-sandbox | preview, debug | available in previous catalog | https://vercel.com/docs |
| DevOps | github-actions-templates / gh-fix-ci | CI workflows/repair | candidate | https://github.com/wshobson/agents |
| Quality | webapp-testing / security-best-practices / vibe-code-security-reviewer | test/security | available in previous catalog | https://github.com/openai/skills |
| Quality | differential-review | authorized security-sensitive diff review | bundled portable adaptation in v1.3; static-analysis not bundled | https://github.com/trailofbits/skills |
| Quality | audit-website | bounded website audit; existing optional scanner | bundled portable adaptation in v1.3 | https://github.com/squirrelscan/skills |
| Quality | Addy Osmani agent skills | select gaps only | candidate | https://github.com/addyosmani/agent-skills |
| SEO | openseo:seo-audit / ai-visibility-audit | data-backed reports | available in previous catalog | https://agenticskills.io/ |
| SEO | seo-audit / ai-seo | implementation SEO/GEO | candidate | https://github.com/coreyhaines31/marketingskills |
| Research | research / planning-with-files / graphify | research/context; graphify experimental | mixed / candidate | https://agenticskills.io/category/agents |
| Discovery | skills.sh / AgenticSkills / official MCP registry | assess new capability | reference | https://skills.sh/ ; https://agenticskills.io/ ; https://registry.modelcontextprotocol.io/ |

Role routing: Lead/PM Core; designer UI; frontend UI + Quality; backend Backend + Quality; motion Motion; SEO SEO; Architect Core/Backend; AI AI; DevOps DevOps; QA Quality. Record validation/install status per repository.

Lead v1.3.1 routing: `$superpowers` is an explicit conditional skill in both studios. See the Lead role contract and routing map for selection logic.

Original v1.3.1 skill snapshots remain byte-for-byte; apple-design is added in v1.4.1. A skill may document tool-specific functionality; check actual tool access and adapt safely, never claim unavailable checks succeeded.
