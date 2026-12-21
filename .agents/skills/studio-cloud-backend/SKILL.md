---
name: studio-cloud-backend
description: Choose and implement cloud-based backend, auth, database, AI features
  and preview deployment for either Development Studio. Use when matching architecture
  and tools to the stack or troubleshooting an integration; not for altering production
  systems without authorization.
---

# Cloud Backend and AI
Inspect repo stack, package versions, existing services and cost/scope. Use api-design-principles for API contracts, supabase-development for Supabase functionality, supabase-postgres-best-practices for SQL performance, security-best-practices for security gates. Do not force a provider.
- API: define schemas, error model, pagination, idempotency where relevant; one vertical slice and integration test.
- Data/auth: isolate tenants, deny-by-default, server-side authorization on each action, test RLS and permission boundaries with ordinary non-admin accounts. Existing provider first; if choosing new architecture, propose tradeoffs and verify official docs. For auth integrations consult provider documentation and the Vercel auth skill if installed.
- AI: if Vercel AI SDK is installed, load its native skill or official SDK docs; validate streaming, errors, model/context limits, tool parameters, auth, budgets and redaction. Never choose a model/provider only because a skill recommends it.
- DevOps: use GitHub/CI and preview-only by default; verify environment configuration without displaying secrets. Use Vercel CLI or connector and its native skills only if actually available, otherwise project-native hosting. Never enable a live MCP, paid plan or production deploy as a side effect.
- Read MCP_REGISTRY.md, use connected tool discovery for minimal necessary read scopes. If dependency is absent, provide a safe plan and log missing capability rather than assume it is connected.
Official sources: https://vercel.com/docs ; https://ai-sdk.dev/ ; https://supabase.com/docs ; https://developer.mozilla.org/ . Record observed test commands, migrations dry-run, rollback, and blocked checks.
