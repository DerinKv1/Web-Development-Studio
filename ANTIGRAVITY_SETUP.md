# Web Development Studio — Antigravity setup v1.4.3
## Scope
Portable dual-platform starter kit. Contains 7 role contracts, 7 native Antigravity Markdown agents (Lead + workers), original Codex config and 49 packaged skills. No duplicated skill tree, MCP credentials or application dependencies are installed.
## Existing GitHub repo (recommended)
1. Create a review branch from current main. Extract this ZIP preserving dot folders. Merge files into repo root, not a nested folder. For a clean v1.3.1 template, replace the package files with the v1.4.3 versions; inspect diff and any user-specific changes before merge. For a product repo, merge selectively and do not overwrite product instructions or logs. Never delete .codex.
2. On pristine template branch run: `python3 scripts/validate_studio.py` (Python 3.11+). It verifies this exact snapshot, not an evolving application. Check diff, then authorized PR/merge; refresh published Codex environment if necessary. Use Git (not browser bulk upload) to preserve dot directories. 
3. In updated Antigravity App select Remote, New Project, Add Resource, GitHub; authorize and select the target private repository. Choose project, check out intended branch, confirm actual commit. If Remote unavailable, don't silently run a local heavy workload; update client/check account entitlement.
4. Verify AGENTS.md and workspace skills / native agents are discovered. Select Lead or use main agent with Lead contract. Choose eligible Gemini Neon High or Orchestrator; Free/Plus fallback Helium High; do not assume the frontmatter overrides primary model picker. Use /agents or customization panel where available. Verify role discovery and a harmless subagent call; if unsupported use sequential role instructions.
5. No project dependencies yet. Use /env-setup when developing a real app (where available); do not configure generic startup or blanket install scripts. Use actual app's lockfile/runtime and relevant preview. 
6. Review Plugins / MCP only for a task need. No automatic auth; remote network secrets via approved UI, never commit credentials. Use project-scoped access and verify read-only capability first.
## First prompt (read-only)
Read AGENTS.md and ANTIGRAVITY_MODEL_POLICY.md. Confirm Remote runtime, repository and branch. Run python3 scripts/validate_studio.py only in the pristine template. Inspect actual native skills and custom agent discovery; report actual model and tier. Invoke one read-only native flash-tier specialist (Helium target) for an independent scoped check if supported and report actual invocation/model evidence; otherwise report unsupported and use role fallback. Do not modify files, install packages, push or deploy. Separate offline pass from live model, agents, skills, and MCP checks.
## Official references
- https://antigravity.google/docs/remote-agents/
- https://antigravity.google/docs/skills/
- https://antigravity.google/docs/rules/
- https://antigravity.google/docs/subagents/
- https://antigravity.google/docs/mcp/

Review Settings > Models > Orchestrator Settings if available: planner Neon High, executor Helium Medium; for Free/Plus direct Helium High for Lead; workers Medium. See model policy. Do not claim exact worker model from a tier name.
