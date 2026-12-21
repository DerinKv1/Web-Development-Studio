---
name: webapp-testing
description: Test and diagnose local or deployed web applications with the project's
  own test runner, browser automation, screenshots, console logs, and network evidence.
  Use when asked to verify a web UI, reproduce an interaction bug, run end-to-end
  tests, inspect browser behavior, or confirm that a frontend change works.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# Web application testing

Produce evidence about behavior, not just a visual impression. Start with the smallest safe test that can confirm or falsify the user's claim.

## Choose the test surface

1. Inspect the project for its package manager, scripts, test framework, dev-server command, and existing Playwright/Cypress configuration.
2. Run existing focused tests first. Do not install another framework when the repository already has an appropriate one.
3. For direct browser interaction, use the browser-control capability available in the current ChatGPT/Codex environment. Reuse an existing explicit target tab when possible; do not probe unrelated signed-in sessions.
4. If the project already uses Playwright or a repeatable script is part of the deliverable, use the repository's runner. The bundled Python examples are patterns, not a requirement.
5. Use `scripts/with_server.py` only when its behavior fits the project and after checking its arguments. Otherwise start the documented dev server with the normal project command and keep it in a managed session.

## Reconnaissance before action

- Confirm the target URL, expected behavior, viewport, authentication state, and reproducible steps.
- Inspect the rendered structure or accessibility tree before choosing selectors.
- Prefer role, label, and visible-name selectors over brittle CSS paths.
- Capture relevant console errors, failed requests, status codes, and screenshots.
- Separate a product defect from test flakiness, stale state, missing data, or environment failure.

## Test loop

1. Establish a baseline and record pre-existing failures.
2. Reproduce one scenario with deterministic inputs.
3. Collect the smallest evidence set that explains the result.
4. If implementing a fix is within scope, change only the responsible code and rerun the same scenario.
5. Run nearby regression tests and the project's required checks.
6. Report the exact scenario, environment, expected result, actual result, evidence, and remaining uncertainty.

## Safety and reliability

- Do not enter credentials unless the user explicitly authorizes the login flow and the browser-auth guidance permits it.
- Do not trigger purchases, messages, deletions, publishing, or other consequential actions merely to test a UI.
- Avoid fixed sleeps; wait for observable state.
- Keep screenshots and logs free of secrets and personal data.
- Never claim a page rendered or a test passed without direct evidence.

See `examples/` for Playwright patterns and `scripts/with_server.py` for coordinating local servers.
