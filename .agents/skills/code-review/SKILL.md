---
name: code-review
description: 'Review a diff along two independent axes: repository standards and specification
  fidelity. Use for branch, pull-request, commit-range, or work-in-progress code reviews.'
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# Code Review

Review the same change twice: once for engineering standards and once for whether it implements the requested behavior. Keep the axes separate so clean code cannot hide the wrong feature and correct behavior cannot hide unsafe implementation.

Do not modify code unless the user explicitly asks for fixes.

## 1. Pin the comparison

Resolve a fixed point from the user’s ref, the pull request base, or the repository’s default branch. Ask only if several plausible bases would materially change the review.

Use a merge-base comparison such as `git diff <base>...HEAD` and record `git log <base>..HEAD --oneline`. Confirm the ref resolves and the diff is non-empty. Preserve unrelated user changes.

## 2. Locate intent

Find the best available specification in this order:

1. The linked issue or pull-request description, using the connected GitHub or tracker tools when authorized.
2. A path or requirements text supplied by the user.
3. A matching spec, plan, ADR, or design document in the repository.
4. The conversation that initiated the change.

If no specification exists, say so and review only observable correctness and standards; do not invent requirements.

## 3. Locate standards

Read applicable `AGENTS.md`, `CONTRIBUTING.md`, coding-standard files, package guidance, and nearby conventions. Repository rules override generic preferences. Add the heuristic smell baseline in [references/smells.md](references/smells.md), but label those findings as judgment calls rather than violations.

## 4. Run two independent passes

For a substantial review, use two parallel sub-agents when available: one receives the diff and standards sources; the other receives the diff and specification. For a small review or when parallel agents are unavailable, perform two isolated passes without carrying conclusions from one into the other.

### Standards pass

Look for correctness defects, security or privacy risks, data-loss paths, concurrency errors, missing failure handling, violated repository rules, maintainability regressions, and meaningful code smells. Skip style issues already enforced by tooling unless the configuration itself is wrong.

### Specification pass

Look for missing or partial requirements, behavior outside scope, incorrect interpretations, unhandled acceptance criteria, and tests that fail to prove required behavior. Quote or point to the requirement behind each finding.

## 5. Report

Lead with findings, not a summary. For each finding provide:

- severity (`critical`, `high`, `medium`, or `low`);
- file and precise location;
- the concrete failure scenario or violated requirement;
- why it matters;
- the smallest useful remediation.

Present `Standards` and `Specification` separately. Order findings by severity within each axis. Then list open questions and a short test-gap assessment. If no findings remain, state that explicitly and name any residual verification risk.
