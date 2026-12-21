---
name: diagnosing-bugs
description: Disciplined diagnosis for hard bugs, failures, and performance regressions.
  Use when the user asks to diagnose or debug broken, failing, flaky, or slow behavior.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# Diagnosing Bugs

Find causes through evidence, not intuition. Unless the user also asks for a fix, stop after establishing the root cause and recommended remedy.

Read relevant repository guidance, glossaries, ADRs, and test conventions before changing or instrumenting code.

## Protect sensitive data

Redact secrets, tokens, personal data, cookies, and authorization headers from commands, logs, traces, screenshots, and quoted output. Prefer environment variables over literal credentials. If redacted evidence is insufficient, say what additional artifact or access is needed.

## 1. Build a tight feedback loop

Create one command or repeatable action that exercises the exact symptom and can distinguish failure from success. Prefer, in order:

1. A focused unit, integration, or end-to-end test.
2. A curl or HTTP script against a development server.
3. A CLI invocation with a fixture and known-good output.
4. A Playwright or browser automation assertion over DOM, console, or network behavior.
5. A replayable trace, request, event, or payload.
6. A small throwaway harness around the affected code path.
7. A seeded property or fuzz loop.
8. An automated bisection or old-versus-new differential check.

Tighten the loop until it is specific, deterministic, fast, and unattended. For flaky bugs, increase the reproduction rate with repetition, parallelism, fixed seeds, controlled time, or deliberate timing pressure.

Before proceeding, name the exact command and show that it has reproduced the user's symptom at least once. If no viable loop can be built, list what was attempted and request the smallest missing artifact or access needed; do not invent a root cause.

## 2. Reproduce and minimize

Confirm that the loop captures the reported bug rather than a nearby failure. Reduce inputs, configuration, data, callers, and steps one at a time, rerunning after every reduction. The minimal reproduction is complete when every remaining element is necessary.

## 3. Form falsifiable hypotheses

Produce three to five ranked hypotheses. For each, state a prediction in this form:

> If X is the cause, changing or observing Y should produce Z.

Share the ranked list as a short checkpoint when domain knowledge could materially change the order. Continue with the strongest evidence-based ranking if the user is unavailable.

## 4. Instrument selectively

Test one prediction at a time. Prefer debugger or REPL inspection, then targeted boundary logs. Never add broad logging merely to search it later. Give temporary instrumentation a unique prefix such as `[DEBUG-a4f2]` so it can be removed reliably.

For performance regressions, establish a measured baseline and use profiling, query plans, or bisection. Measure before changing code.

## 5. Establish the cause

The diagnosis is complete only when one hypothesis explains the minimized reproduction and a controlled probe changes the outcome as predicted. Report:

- the root cause and the evidence proving it;
- the affected path and blast radius;
- the smallest safe remedy;
- any uncertainty or missing production evidence.

If the user requested a fix, turn the minimized reproduction into a failing regression test at the correct public seam, apply the smallest fix, and rerun both the regression test and the original reproduction.

## 6. Clean up

Before completion, remove temporary instrumentation and throwaway harnesses unless the user wants them retained. Verify that no redacted or secret-bearing artifact was committed. State which command now passes, or why the task stopped at diagnosis.
