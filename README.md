# Web Development Studio | v1.4.3
## 1 — Codex first
Extract ZIP preserving hidden .codex and .agents directories. For a new repo, copy contents to repo root. For existing repo, **merge**, never overwrite existing AGENTS.md or .codex/config.toml without review. Keep templates as starter references, use project-specific PRD / DESIGN.md / specs when needed. Do not copy unrelated code. Open repo in Codex, trust only after inspection. Confirm current model picker has GPT-6.3 Astra, GPT-6.2 Sol, Luna and Terra, project config and agents are recognized; if not adjust model IDs to available equivalents in MODEL_POLICY; in cloud sessions without config support use manual routing. Cloud-first does not mean Codex CLI automatically runs remotely: choose hosted task/environment if available. 
Root config sets Astra medium (Fast/Standard) and max 3 concurrent threads; select high for Engineering or xhigh for critical work manually before the run when supported. Track classification itself does not change the active model setting. custom .codex/agents contain explicit specialist model and instructions. Existing settings and managed restrictions take precedence where applicable. Use only accessible tools and approved permissions; no unreviewed auto installation. Optional MCP example is not active. Verify configured servers with `codex mcp list` and authenticating as needed. Do not add secrets to repo. 
Start prompt (Codex): "AGENTS.md'yi oku. Bu görevi riske göre sınıflandır, repo preflight yap, uygun ajanları yalnızca bağımsız işlere ata. Plan, kabul kriteri ve kritik onay kapılarını göster. Scope izinli ise uygula; testleri gerçekten çalıştır ve Lead review ile teslim et."
## 2 — ChatGPT Projects
Create a Project manually named Web Development Studio. Copy text from PROJECT_INSTRUCTIONS.md into project instructions. Upload the markdown files at root (except README and Instructions if redundant) or upload CHATGPT_KNOWLEDGE.md as a single combined reference snapshot. Do not upload both forms: duplicated context. Upload selected template only when needed; ZIP is a transport container, not assumed searchable. ChatGPT Project files do not activate native Codex custom agents/model routing. In Codex place actual files in each repo; manual handoff to ChatGPT via GitHub/commit and HANDOFF.
## 3 — First run
Initialize brief (templates/PROJECT_BRIEF.md), select workflow, validate setup with read-only test: ask Lead for plan and roles/model without any edits. Then run one small task with actual model routing and inspect evidence; EVALUATION records usage if available. Review permissions before MCP connection or third-party installation.
## 4 — Source links
https://learn.chatgpt.com/docs/agent-configuration/subagents | https://learn.chatgpt.com/docs/models | https://agenticskills.io/workflows | https://skills.sh/
Snapshot 2026-12-21. Model/client availability, external tool licensing and compatibility may vary. This is an independent starter kit; not deployed, not installed, not an autonomous cross-tool bridge.

## Native skills in v1.3
Copy .agents/skills intact to the repo root. Open a fresh Codex session in the repository, run /skills or explicitly invoke $studio-design-resources; verify discovery for your actual client. `python scripts/validate_studio.py` verifies the package offline. SKILL_LOCK.json records the bundled snapshots; SKILLS.md records pending candidates and selective routing. Native plugin/connector access and commands are not installed by the ZIP.

## Agent contracts v1.3
`agents/<role_id>/AGENT.md` holds each role’s responsibilities, priority/conditional skills, activation triggers and outputs. AGENT_SKILL_ROUTING.md is the compact role directory; ROLE_SKILL_MAP.json is the validated routing data. The root AGENTS.md and custom-agent TOML refer to these. Lead selects only relevant skills in a task packet. All four additions are bundled; three are portable adaptations and do not install external CLI/MCP. The previously unaccepted architecture skill is not in this release.

Patch v1.3.1: Lead conditional skill Superpowers is explicitly registered in its role map and trigger rules. The existing bundled skill is unchanged.

## 5 — Antigravity
See ANTIGRAVITY_SETUP.md for Remote projects, model selection, native agents and runtime smoke tests; ANTIGRAVITY_MODEL_POLICY.md for routing and limits. Same repository supports both platforms. Native Antigravity role definitions use .agents/agents/; original .codex/ remains intact. Original v1.3.1 skill snapshots preserved; apple-design added in v1.4.1. Do not upload this ZIP over an existing product repo indiscriminately; merge in a reviewed branch.

Patch v1.4.1: Apple Design MIT plugin variant integrated; native role routing updated.

Patch v1.4.2: Antigravity updated for Gemini Neon, Carbon, Helium and Hydrogen, native Orchestrator and account-sensitive fallback; exact model resolution remains runtime-dependent. Codex configuration and all skill files unchanged.

Patch v1.4.3: Derin approved Neon High Lead and Helium Medium for all Antigravity workers (including management); no automatic model escalation. All Codex configuration and bundled skills unchanged.
