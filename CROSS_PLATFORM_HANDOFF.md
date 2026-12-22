# Cross-platform handoff — Codex / Antigravity
GitHub repository and commit SHA are shared source of truth. No automatic inter-agent message bridge is assumed.
1. Lead assigns task ID, owner and explicit non-overlapping write paths in templates/TASK_PACKET.md. Record base SHA and branch. Use separate branches/worktrees per platform/session; no concurrent edits to same path.
2. Outgoing agent runs checks, reports actual model/skills/tools and completes templates/HANDOFF.md. Include target platform, commit SHA/diff, PR link if available, decisions, test evidence, failed/skipped checks, blockers and next action. No credentials.
3. Only authorized commit/push; no force push or automatic merge. If not authorized, transfer diff or artifact and report commit pending.
4. Incoming agent checks repo/branch/base SHA, fetches authorized changes, compares diff and acceptance criteria, acknowledges ownership before edits. Stop on stale base/conflict. Read role contract and active platform model policy.
5. Lead reviews integration, tests and release gates. Close owner assignment and log decisions/evaluation. Production changes and paid provisioning require separate approval.
