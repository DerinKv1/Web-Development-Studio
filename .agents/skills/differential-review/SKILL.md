---
name: differential-review
description: Defensive security-focused review of code changes in a user-owned or
  authorized repository. Use for PRs, commits, diffs, security regressions, high-risk
  changes, dependency impact, and missing test coverage; produce evidence-backed prioritized
  remediation with explicit coverage limits.
---

# Differential security review (portable edition)

Based on the Trail of Bits Differential Review workflow, authored by Omar Inuwa. This edition focuses on authorized, defensive, read-only code review and has no plugin agents or executable dependencies.

## Scope

Review only the user's code or explicitly authorized repository. Establish the target change, baseline and requested depth; a supplied diff may be sufficient for triage. Do not change branches, deploy, alter access controls, run live probes, or send repository code to third-party tools as part of a review. Do not expose credentials or sensitive values. Report potential security impact and remediation without operational exploit instructions.

## Workflow

1. Establish baseline: inspect applicable project instructions, architecture and intended behavior, authorization boundaries, invariant rules, tests, and changed paths. If history is unavailable, record that limitation.
2. Prioritize by risk, not diff size. Focus on identity and permission checks, sensitive data handling, inputs and validation, state transitions, external integrations, dependency changes, error handling and configuration. Review refactors for changed invariants. Label low-risk formatting and documentation separately.
3. Compare behavior before and after. Use available read-only history and diff inspection to understand removed or replaced checks. Trace affected callers, interfaces, and critical data paths; estimate blast radius based on actual references, with uncertainty about dynamic callers.
4. Check existing tests against changed behavior. Identify missed negative, permission-boundary, failure and edge-case tests. Use the existing trusted local test suite if the user requested execution and the environment supports it; do not install or run untrusted analysis tools automatically.
5. If trusted static analysis or dependency scan results are already available, correlate them with the diff; distinguish false positives, confirmed issues, and unverified hypotheses. Do not claim a comprehensive security audit from diff review alone.
6. Recommend the smallest safe corrective change and regression test for each finding. For material risk, escalate to the security lead before release. Apply patches only when separately requested and preserve original behavior.

Scale depth: small changes can receive full relevant dependency tracing; medium reviews prioritize high-risk paths; large reviews sample explicitly defined critical paths. Time or tool limitations must be transparent.

## Output

Return scope and baseline, review depth, findings ordered by severity, affected file and line or diff hunk, evidence, impact, suggested fix, regression test, and confidence. Include inspected files, skipped/blocked checks, test results and a release recommendation that distinguishes confirmed blockers from open risks. Write a Markdown report if the user requests one or project instructions require it.

Source: https://github.com/trailofbits/skills/tree/main/plugins/differential-review (CC BY-SA 4.0). Modified from the original workflow to be standalone, read-only by default, and remediation-focused. See LICENSE.
