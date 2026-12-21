---
name: grill-with-docs
description: A relentless interview to sharpen a plan or design, which also creates
  docs (ADR's and glossary) as we go.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

## ChatGPT / Codex compatibility

Use available skills by name (load their SKILL.md directly if needed); slash commands and a separate Skill tool are not required. Use the connected GitHub tools or other authorized connectors when CLI equivalents are unavailable. If an operation is unsupported, explain the gap rather than claiming success. Keep external writes, destructive changes, credentials, and delegation within the user's authorized scope; do not disclose credentials or run unreviewed commands. If a local file is requested as a user-facing deliverable, follow the platform's file-saving rules.

Invoke this skill only when the user explicitly requests it.

Use the **grilling** and **domain-modeling** skills together. Ask the user a round of questions at a time, recommend answers, and wait for their decisions. Update the project glossary and ADRs as decisions crystallize; where no project workspace is available, offer a draft instead of claiming files were updated.
