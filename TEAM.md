# Web Development Studio — Team
Lead (root) GPT-6.3 Astra (Fast/Standard medium; Engineering high; critical xhigh); Derin Product Owner. Lead owns integration and release decision. Codex model sütunu aşağıdadır; Antigravity model eşleştirmesi ANTIGRAVITY_MODEL_POLICY.md.
| Role ID | Rol | Model / effort | Sorumluluk ve teslim |
| --- | --- | --- | --- |
| ui_ux_designer | UI/UX Designer | gpt-6.1-terra / medium | Design direction, reference research, design tokens, flows and accessible states; deliver DESIGN.md or written design proposal, responsive states and asset provenance. Do not copy proprietary designs. Read DESIGN_RESOURCES.md and SKILLS.md; use Figma/Refero if available. Never implement unless scoped. |
| frontend_developer | Frontend Developer | gpt-6-luna / medium | Implement bounded page/components against approved DESIGN.md; inspect package scripts, reusable components, tokens and dependencies. Own assigned TSX/CSS paths only. Use responsive/accessibility checks, typecheck and preview; report command output and files. |
| backend_developer | Backend Developer | gpt-6-luna / medium | Implement scoped form/API/CMS/auth/data contract; validate server-side input and authorization. Use dev DB only. Provide request/response examples, integration and negative test results; flag schema/security changes to Lead. |
| motion_designer | Motion Designer | gpt-6.1-terra / medium | Produce storyboard, hero/interactions/3D with one suitable engine, static fallback, reduced-motion handling and resource cleanup. Use GSAP/Motion/R3F/Spline only when justified. Deliver scene or scoped change, viewport and performance evidence. |
| seo_performance | SEO & Performance Specialist | gpt-6-luna / medium | Audit public pages for metadata, indexing, canonical, structured data, content/source clarity, performance baseline. Report prioritized findings and actual metrics; implement only ticket scope. No ranking claims or paid tools without approval. |
| qa_engineer | QA Engineer | gpt-6-luna / medium | Independently compare acceptance criteria to actual preview/build. Run targeted tests, browser interactions at desktop/mobile, keyboard, console/network, reduced motion, and security smoke. Lead with blockers and evidence; do not edit unless task specifically authorizes a fix. |

Every role receives TASK_PACKET.md fields; do not open child agents. Lead checks independent review before elevated release. See MODEL_POLICY.md.

## Role contracts and skill policy
Every role has a dedicated `agents/<role_id>/AGENT.md`. Exact primary/conditional pools and triggers are in [AGENT_SKILL_ROUTING.md](AGENT_SKILL_ROUTING.md); each executable Codex and Antigravity custom-agent configuration mirrors its own pools. Lead/root contract is [agents/lead/AGENT.md](agents/lead/AGENT.md), not an extra spawned agent. Assign only matching skills in TASK_PACKET.md.

Antigravity targets: Lead Neon High/Orchestrator; all management and specialists Helium Medium with Hydrogen Medium fallback; native tier pro/flash only. See current model policy and actual client support.
