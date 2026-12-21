---
name: handoff
description: Compact the current conversation into a handoff document for another
  agent to pick up.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

## ChatGPT / Codex compatibility

Use available skills by name (load their SKILL.md directly if needed); slash commands and a separate Skill tool are not required. Use the connected GitHub tools or other authorized connectors when CLI equivalents are unavailable. If an operation is unsupported, explain the gap rather than claiming success. Keep external writes, destructive changes, credentials, and delegation within the user's authorized scope; do not disclose credentials or run unreviewed commands. If a local file is requested as a user-facing deliverable, follow the platform's file-saving rules.

Invoke this skill only when the user explicitly requests it.

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save the handoff in the user's requested destination; otherwise use the platform's authorized file library for a user-facing document or a shared task workspace for agent-to-agent transfer.

Start the document with the date and time you wrote it, and tell the next agent that every claim was true then but may have moved on: check any state (branches, PRs, issues) before acting on it.

Include a "suggested skills" section in the document, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.
