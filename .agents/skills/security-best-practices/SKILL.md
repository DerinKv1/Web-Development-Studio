---
name: security-best-practices
description: Review and improve secure-by-default application code, identify security
  weaknesses and produce prioritized findings. Use for explicit security reviews,
  secure implementation requests, authentication and authorization audits, or pre-release
  security checks in JavaScript, TypeScript, Python and Go web applications.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# Security Best Practices

Adapted for ChatGPT/Codex from [OpenAI's security-best-practices skill](https://github.com/openai/skills/blob/main/skills/.curated/security-best-practices/SKILL.md). Use the source and relevant official framework guidance when available; this is a self-contained procedural adaptation, not an installation of its upstream reference bundle.

## Review workflow

1. Identify actual framework versions, frontend/backend stack, deployment boundary, sensitive data, authentication model, roles and exposed endpoints. Read repository guidance and review only authorized code and configurations. Do not read or expose secret values, send code or data to third parties, perform active exploitation, or modify production without explicit authorization.
2. Trace input to trust boundaries and map ownership/tenant checks, sensitive reads and writes, external calls, and privileged actions. Prioritize evidence rather than inventing findings.
3. Target broken access control (server enforcement, object ownership, role escalation, tenant isolation), injection and untrusted HTML, unsafe redirects and SSRF, credentials and logging, session cookie flags appropriate to deployment, CSRF where applicable, CORS, unsafe file handling, abuse/rate limits, vulnerable dependencies, error disclosures and data minimization. For Supabase inspect RLS policies and service-role usage separately.
4. Check real framework documentation before prescribing version-specific controls. Where available, run safe read-only static or dependency checks using already-authorized tooling. Do not install tools or run remote scans without scope and authorization. Mark static-only conclusions and any untested controls clearly.
5. Report findings in a table: severity, confidence, location (file and line), evidence, realistic impact, specific remediation, and regression test. Separate confirmed faults from hypotheses and configuration-dependent issues; prioritize exploitable high-impact paths.
6. For secure implementation, write only scoped changes and test allowed and denied cases. For review-only requests, do not edit; recommend focused fixes in severity order. Preserve existing behavior and test each fix. Never declare a system secure solely because checks passed.

Return a concise scope, findings, verification evidence, unresolved risks and recommended next actions. Match the user's language.
