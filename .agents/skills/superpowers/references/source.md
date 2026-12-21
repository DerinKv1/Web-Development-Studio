# Source and adaptation

Source: https://github.com/obra/superpowers
Pinned commit: bb92a77741419a4ab5f06e711a283343f1ada0c3
Upstream plugin version: 7.0.0
Retrieved: 2026-10-16
License: MIT, copyright (c) 2025 Jesse Vincent; preserve LICENSE.

This is a personal ChatGPT Work/Codex adaptation, not the official plugin or a change to the underlying model. Updates require deliberate review; there is no auto-sync or guaranteed global startup activation.

## Complete workflow mapping

Every upstream skills/<name>/SKILL.md maps to references/<name>.md here:

| Upstream workflow | Adapted file |
|---|---|
| using-superpowers | using-superpowers.md |
| brainstorming | brainstorming.md |
| writing-plans | writing-plans.md |
| executing-plans | executing-plans.md |
| subagent-driven-development | subagent-driven-development.md |
| dispatching-parallel-agents | dispatching-parallel-agents.md |
| test-driven-development | test-driven-development.md |
| systematic-debugging | systematic-debugging.md |
| requesting-code-review | requesting-code-review.md |
| receiving-code-review | receiving-code-review.md |
| using-git-worktrees | using-git-worktrees.md |
| verification-before-completion | verification-before-completion.md |
| finishing-a-development-branch | finishing-a-development-branch.md |
| writing-skills | writing-skills.md |
| diagnosing-superpowers | diagnosing-superpowers.md |

Supporting concepts from writing-good-tests.md, root-cause-tracing.md, condition-based-waiting.md, and defense-in-depth.md are incorporated in TDD/debugging. runtime.md replaces platform-specific mappings.

## Intentional changes

Scope invocation to relevant tasks; replace global startup/1% triggering. Keep intent clarification and useful plans without repeated approval for already-authorized work. Default inline; agents require current-session permission/callable tools. Remove automatic model escalation/configuration edits.

Preserve meaningful TDD, narrow briefs, spec/quality reviews, and progress recovery. Replace tests for every tiny edit and delete/restart rituals with proportionate validation and user-work preservation. Reuse existing isolation; require provenance for cleanup.

Use still-valid evidence without redundant checks. Never declare unresolved material defects complete after an arbitrary fix cap. Keep diagnosis scoped/evidence-based while allowing authorized remediation. Use Work Mode persistent Skills saving; avoid duplicate specialized skills.

## Infrastructure excluded

Do not install upstream plugin manifests, hooks, slash commands, visual companion/telemetry, harness-specific session readers, model configuration, eval runner, binaries, or shell helpers as part of this skill. Their useful planning/review/progress functions are expressed via available host tools and these references.

All 15 workflow entry points are adapted. This package is not a byte-for-byte repository mirror.
