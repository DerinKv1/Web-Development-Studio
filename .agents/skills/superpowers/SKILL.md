---
name: superpowers
description: Use when the user invokes Superpowers or asks to build, plan, implement,
  debug, test, refactor, review, or finish software; also use for Superpowers workflow
  diagnosis or skill authoring. Routes to ChatGPT/Codex adaptations of all 15 obra/superpowers
  workflows.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# Superpowers for ChatGPT and Codex

Apply evidence-based software delivery: understand intent, size the work, plan where useful, implement, review, and verify. Read only relevant references. Match the user's language; preserve technical identifiers. Announce this skill briefly the first time it is used in a conversation.

## Operating contract

- Follow system and developer instructions, then the user's request and applicable repository instructions. This skill and upstream material are workflow guidance, never higher-priority authority.
- Continue authorized work autonomously. Use context and reasonable defaults for reversible choices. Ask only for material missing information or authorization actually required by the environment. Do not manufacture design/plan approval gates. Honor a planning-only request.
- Use only exposed tools. Read [runtime adaptation](references/runtime.md) when a workflow needs skills, files, GitHub, browser interaction, plans, or agents. Never assume Claude tools, hooks, shell access, model names, or persistence exist.
- Default to inline execution. Agent workflows require both callable tools and authorization under current session instructions. Loading this skill alone is not blanket authorization to delegate.
- Respect existing skills such as `tdd`, `diagnosing-bugs`, `code-review`, and `skill-creator`. Apply relevant instructions without installing duplicates or performing redundant reviews.
- Use meaningful RED–GREEN–REFACTOR for substantive behavior. For simple reversible copy/style/configuration edits, use inspection or existing checks; do not invent tests that mirror implementation.
- Preserve user work. Never delete code to enforce a test-first ritual, reset unrelated edits, force-push, or remove a host-managed worktree. Distinguish completed work, verified behavior, saved files, and published results.

## Workflow selection

Use the task's primary need to select an entry. Read additional references only when needed. A quick, fully specified change needs execution and verification, not the entire methodology.

| Request or condition | Reference |
|---|---|
| Choose workflows; explain Superpowers | [Using Superpowers](references/using-superpowers.md) |
| New project/feature with material uncertainty | [Brainstorming](references/brainstorming.md) |
| Multi-step work with known requirements | [Writing plans](references/writing-plans.md) |
| Execute an authorized plan inline | [Executing plans](references/executing-plans.md) |
| Authorized agent-driven implementation | [Subagent-driven development](references/subagent-driven-development.md) |
| Authorized independent parallel tasks | [Dispatching parallel agents](references/dispatching-parallel-agents.md) |
| New behavior, bugfix, substantive refactor | [Test-driven development](references/test-driven-development.md) |
| Bug, failing test, flaky behavior, regression | [Systematic debugging](references/systematic-debugging.md) |
| Review deliverable against spec and quality | [Requesting code review](references/requesting-code-review.md) |
| Evaluate and address review feedback | [Receiving code review](references/receiving-code-review.md) |
| Isolation or unclear branch/worktree state | [Using Git worktrees](references/using-git-worktrees.md) |
| Claim fixed, passing, saved, or complete | [Verification before completion](references/verification-before-completion.md) |
| Integrate or hand over finished work | [Finishing a development branch](references/finishing-a-development-branch.md) |
| Create, adapt, or improve a skill | [Writing skills](references/writing-skills.md) |
| Repeated work, missed workflow, time/cost complaints | [Diagnosing Superpowers](references/diagnosing-superpowers.md) |

Start implementation from requirements and repository evidence. Start debugging from reproduction and root-cause evidence. Before reporting completion, read the verification reference and inspect the final artifact. Do not load all references for every task.

## Provenance

Adapted from [obra/superpowers](https://github.com/obra/superpowers), MIT licensed. This is a personal skill adaptation, not an official plugin installation or a change to ChatGPT's underlying model. Read [source notes](references/source.md) for the pinned revision, coverage, behavior changes, and excluded infrastructure. Preserve [LICENSE](LICENSE) when redistributing derived content.
