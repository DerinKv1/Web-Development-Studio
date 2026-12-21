---
name: research
description: Investigate a question against high-trust primary sources and capture
  the findings as a Markdown file in the repo. Use when the user wants a topic researched,
  docs or API facts gathered, or reading legwork delegated to a background agent.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

## ChatGPT / Codex compatibility

Use available skills by name (load their SKILL.md directly if needed); slash commands and a separate Skill tool are not required. Use the connected GitHub tools or other authorized connectors when CLI equivalents are unavailable. If an operation is unsupported, explain the gap rather than claiming success. Keep external writes, destructive changes, credentials, and delegation within the user's authorized scope; do not disclose credentials or run unreviewed commands. If a local file is requested as a user-facing deliverable, follow the platform's file-saving rules.

Spin up a **background agent** to do the research, so you keep working while it reads. Start it with a fresh context window.

Its job:

1. Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs), not a secondary write-up of them. Follow every claim back to the source that owns it.
2. Write the findings to a single Markdown file, citing each claim's source.
3. Save it where the repo already keeps such notes; match the existing convention, and if there is none, put it somewhere sensible and say where.
