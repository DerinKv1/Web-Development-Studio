---
name: tdd
description: Test-driven development with a red-green-refactor loop. Use when the
  user requests test-first work, red-green-refactor, regression tests, or integration
  tests.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# Test-Driven Development

Develop one observable behavior at a time through a red → green → review loop. Read repository guidance, relevant glossaries, ADRs, and existing test conventions first.

## Choose the seam

A seam is the public interface where behavior can be exercised without reaching into implementation details. Before writing a test, identify the proposed seam and briefly state what it catches and misses. Ask the user only when the choice is materially ambiguous or would commit the codebase to a significant interface; otherwise proceed with the best existing public seam.

If the interface itself needs redesign, consult `$codebase-design` before adding tests.

## Write tests that survive refactors

A durable test:

- verifies behavior a caller or user cares about through a public interface;
- reads like a small specification;
- uses expected values from an independent source of truth;
- remains valid when internals change;
- keeps setup proportional to the behavior under test.

See [references/tests.md](references/tests.md) for examples and [references/mocking.md](references/mocking.md) for boundary guidance.

Avoid tests that mock internal collaborators, call private methods, assert incidental call counts, query around the public interface, recompute the expected value with the production algorithm, or snapshot unstable implementation detail.

## Run the loop

For each vertical slice:

1. Write one focused test for one behavior at the chosen seam.
2. Run it and confirm it fails for the intended reason. A syntax error or unrelated failure is not a valid red state.
3. Write only enough production code to make that test pass.
4. Run the focused test again, then the nearest relevant suite.
5. Refactor only while tests remain green; do not add speculative behavior.
6. Repeat with the next behavior informed by the previous cycle.

Prefer tracer-bullet vertical slices over writing every test first and implementing everything afterward.

## Completion

Run the project’s relevant type checks, linters, and test suite. Report the seam tested, the red and green commands, important behavior covered, and any deliberately untested risk. Never claim a red-green cycle without having observed both states.
