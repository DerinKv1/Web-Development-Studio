# MCP Registry — Candidate registry
P0 common candidate; P1 if needed; P2 optional. No server in this table is automatically installed. Only enable necessary tools. Parent permissions inherited; configure actual least-privilege scope (not merely prompt instructions). Use remote/official endpoints where verified. Inspect current docs, authentication, tool list, telemetry, cost, write scopes and revocation before enabling. No keys in repo. Approve any MCP that sends private code/data; read-only is default. For each enabled MCP log version, endpoint, auth method (no secret), scope, approved environment, owner, test result and revocation.
| MCP | Tier | Use | Guardrail | Source |
| --- | --- | --- | --- | --- |
| GitHub | P0 | Repo/PR/issues; read default | OAuth/scoped; changes with authorization | https://github.com/github/github-mcp-server |
| Context7 | P0 | Library docs | read; verify versions | https://github.com/upstash/context7 |
| Playwright | P0 | browser interactions/tests | test accounts, staging only | https://github.com/microsoft/playwright-mcp |
| Chrome DevTools | P0 | console/network/perf | redact data; telemetry review | https://github.com/ChromeDevTools/chrome-devtools-mcp |
| Vercel | P1 | preview/build logs | prod deploy separate approval | https://vercel.com/docs/mcp |
| Figma | P1 | owned design context/tokens | read unless edit authorized | https://developers.figma.com/docs/figma-mcp-server/ |
| Refero | P1 | design reference | read only; no copying | https://refero.design/mcp |
| Inspo | P1 | visual reference | read-only; third-party designs | https://inspomcp.dev/ |
| 21st | P1 | component lookup | inspect source/license before adding | https://21st.dev/mcp |
| shadcn/Aceternity | P1 | registry lookup | approved dependency changes | https://ui.aceternity.com/installation |
| Supabase | P1 | database schema/auth/dev | restrict to dev; prod read approval | https://supabase.com/docs/guides/getting-started/mcp |
| Sentry | P1 | errors/logs | read, redact secrets/PII | https://mcp.sentry.dev/ |
| Snyk | P2 | dependency scan | review credentials and cost | https://docs.snyk.io/ |
| E2B | P2 | cloud sandbox | no secrets, budget approval | https://e2b.dev/ |
| DeepWiki | P2 | public code docs | no private source upload | https://deepwiki.com/ |
| Repomix | P2 | code context packaging | exclude secrets; local/cloud sandbox | https://repomix.com/ |
| Magic UI | P2 | components | read registry | https://magicui.design/docs/mcp |
| Spline | P2 | 3D files | hosted preferred; edits scoped | https://docs.spline.design/generate/spline-mcp-server |
| Blender | P2 | 3D assets | remote GPU if needed; review scripts | https://github.com/ahujasid/blender-mcp |
| OriginKit | P2 | animated UI | inspect source | https://github.com/vellum-ai/originkit |
| React Bits Pro | P2 | premium UI | license approval | https://pro.reactbits.dev/docs/mcp |
| Jiro | P2 | design prompts | plan/OAuth approval | https://jiro.build/mcp |
| Stripe | P2 | payments | test mode; financial actions separately approved | https://docs.stripe.com/mcp |
| Cloudflare | P2 | edge infra | staging; writes separate approval | https://developers.cloudflare.com/agents/model-context-protocol/ |
| Excalidraw | P2 | diagrams | no secrets in diagram | https://agenticskills.io/mcp/category/design |
| Task Master | P2 | backlog | GitHub issues canonical; no duplicate tracking | https://github.com/eyaltoledano/claude-task-master |
| GA4 / GSC | P2 | SEO/analytics | read-only, own account | https://agenticskills.io/mcp |
| OpenAI Docs MCP | P1 | Codex/OpenAI docs | read-only | https://developers.openai.com/learn/docs-mcp |

## AgenticSkills discovery integration
Search https://agenticskills.io/mcp and https://registry.modelcontextprotocol.io/ only for a confirmed missing capability. For a named server, follow its publisher docs and confirm transport, actual read/write scopes, auth, costs, data transfer and installation source. Existing accessible connectors are preferred; example config is inactive. Workflow recipe mappings: Distinctive UI -> reference lookup (Inspo/Refero if available) plus browser; QA Loop -> browser/DevTools + GitHub; SaaS -> GitHub + selected dev DB/preview host + optional Sentry. These integrations are task routing, not an enabled remote MCP connection.

## Antigravity connector setup
Use the actual client Marketplace / MCP management surface; remote availability differs from local MCP. Prefer approved built-in browser for preview and authorized GitHub resource connection. Do not import Codex TOML or secrets into Antigravity. Enable only required servers, confirm actual tools/read scope with a harmless test, record result and revoke path. No MCP installed or authenticated by this bundle. Official: https://antigravity.google/docs/remote-agents/ and https://antigravity.google/docs/mcp/ .
