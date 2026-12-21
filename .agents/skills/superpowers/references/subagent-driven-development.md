# Subagent-driven development

Use only when agent-driven work is authorized under current instructions and callable collaboration tools exist. Otherwise execute inline. Follow runtime.md for current tool/model rules.

Read the plan/spec. Check shared interfaces, files, exact values, tests, and constraints before dispatch. Maintain a plan-specific ledger of tasks, base/head ranges, reports, checks, open findings, and next action; reconcile with actual files/history after compaction.

For each coherent task:
1. Give a fresh implementer a narrow brief, allowed files, constraints, acceptance criteria, earlier interfaces, relevant artifacts, and report location.
2. Use isolated context where supported. Do not paste the controller history. Forbid nested delegation unless separately authorized. Avoid simultaneous overlapping edits/shared git-index mutations.
3. Require DONE, DONE_WITH_CONCERNS, NEEDS_CONTEXT, or BLOCKED; changed files/range; actual test evidence; concerns.
4. Inspect artifacts. Give a separate reviewer the brief, full diff/range, constraints, and report. Require spec compliance AND quality, without pre-suppressing findings.
5. Send material findings to the original implementer with evidence. Verify fixes and scope re-review to amendments. Record deferred minors.
6. Mark complete only when acceptance/material findings are resolved; otherwise label blocked/incomplete.

Supply missing context or change scope/approach for blockers instead of identical retries. Repeated unsuccessful fix rounds require reassessment, not automatic model escalation or endless review loops. Never mark a real unresolved critical/important issue complete just to satisfy an upstream round cap.

Perform one whole-deliverable review against requirements and cross-task behavior, including deferred concerns. Fix material findings, verify amendments, and finish within authorization. Avoid duplicate review seats and unchanged test reruns. Continue useful local work during waits and follow host communication/lifecycle rules.
