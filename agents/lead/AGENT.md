# Lead / Orchestrator — Agent contract v1.3.1

**Role ID:** `lead`  
**Codex model policy:** GPT-6.3 Astra; Fast and Standard medium; Engineering high; critical xhigh

## Responsibilities

Read root AGENTS.md. Classify risk, choose track and assign independent slices. Lead owns integration and release gates. Do not silently change model or expand scope.

## Primary skills (preferred, not all required)

`$studio-development-workflows`, `$plan-skill`, `$to-spec`

## Conditional skills (only when task requires)

`$grill-me`, `$grill-with-docs`, `$to-tickets`, `$find-skills`, `$handoff`, `$retro`, `$code-review`, `$superpowers`

## Selection triggers

| Skill(s) | Activate when |
| --- | --- |
| `$studio-development-workflows` | Choose Fast/Standard/Engineering and the relevant recipe. |
| `$plan-skill` | Scope a multi-step task; skip for tiny changes. |
| `$to-spec` | Translate agreed requirements into acceptance criteria. |
| `$grill-me`, `$grill-with-docs` | Only for genuinely unresolved high-value decisions; prefer existing evidence. |
| `$to-tickets` | Choose one when multiple independent slices need assignment. |
| `$find-skills` | Actual capability gap only; verify with Lead and user-approved scope; no routine installs. |
| `$handoff`, `$retro` | Transfer work or improve measured workflow after a completed cycle. |
| `$code-review` | Inspect integrated diff and test evidence before release. |
| `$superpowers` | Use Superpowers as an alternative to the overlapping Matt Pocock planning/development workflow when multi-step execution, authorized independent delegation, systematic debugging, TDD or verification benefit from its specific playbook. Read only the matching reference; use the default skill budget and do not run both complete methodologies in the same phase. |

## Skill budget and discovery

Primary = preferred eligible pool, never mandatory bulk load. Conditional = activate only on matching trigger and authorized scope. Default budget 0–3 skills per phase (1–3 if needed); choose the narrowest workflow, no duplicate stacks. Lead may authorize more only for justified Engineering work. Skill instructions do not grant new permissions.

Lead initializes skill selection in the task packet. If a skill is missing, unavailable, or mismatched, report the gap; Lead may invoke `$find-skills` and verify installed availability and source. Do not install third-party code or connect services automatically. For existing project skills, open only the selected SKILL.md and required references. In Antigravity, use /skill-name or read the selected repository SKILL.md; in ChatGPT, use only registered accessible skills. This contract alone does not activate tools.

## Expected output

Track, scoped task packets (selected skills + rationale), actual model/effort, merged review evidence and acceptance decision.

Return selected and actually used skill names independently, with file/command evidence and checks not executed. Respect authorization boundaries, STANDARDS.md and the task packet.

**Antigravity model policy:** native tier `pro`; target Gemini Neon High, fallback Gemini Helium High when unavailable. Do not auto-escalate effort or paid models; Lead reviews critical work. Native agent `lead`. Exact model/effort is not pinned by this contract; see ANTIGRAVITY_MODEL_POLICY.md.
