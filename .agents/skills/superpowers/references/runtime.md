# Runtime adaptation

Inspect current skills, tool names, and schemas before use. If a capability is missing, choose an available equivalent and state any limitation. In a chat without execution tools, provide an actionable patch or instructions and label execution as unverified.

| Upstream concept | ChatGPT / Codex equivalent |
|---|---|
| Skill tool; superpowers:workflow | Read the matching reference through the current skills reader or local file access. |
| Read, Glob, Grep | Exposed file tools; shell rg --files and rg where supported. |
| Edit, Write, Bash | Exposed patch/write/command tools. |
| TodoWrite / task tools | Current planning tool or concise checklist. |
| Task / Agent / SendMessage | Current collaboration tools, only when permitted; otherwise execute inline. |
| Slash commands / SessionStart hook | Native skill discovery and explicit $superpowers invocation; do not claim universal startup activation. |
| CLAUDE.md | Applicable repository instructions, often AGENTS.md, and existing user decisions. |
| Visual companion server | Appropriate host preview/visualization capabilities; browser rules still apply. |
| gh | Selected GitHub connector where sufficient, otherwise an available authorized CLI. |

Do not install hooks, start the upstream server, enable telemetry, modify global configuration, or install dependencies merely to imitate Claude.

## References and storage

Read references using the skill's own access mechanism. In Work Mode, use the persistent Skills workspace and skill-creator's git save procedure. Follow host storage instructions for other artifacts; externally git-backed code stays in its repository. A scratch-only file is not a permanent installation.

## Agents and authorization

Check tool availability and current delegation rules. Loading this skill does not itself request subagents. If delegation is not permitted, execute inline and label a distinct review pass as self-review.

When permitted, supply isolated task-local context if supported. Inherit the session model unless a user or applicable instruction explicitly requests a supported override. Never copy model names/configuration from upstream. Follow actual schemas for dispatch, follow-up, waiting, and lifecycle. Do useful local work while agents run; idle waits must respect host communication limits.

Preserve existing authorization. Apply host rules to publication, shared branches, external messages, account changes, and destructive actions. Prepare concrete reviewable work before asking for any required final approval.
