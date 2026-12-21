# Writing skills

Use the current environment's skill-creator for initialization, metadata, validation, and persistence. Do not copy Claude paths/hooks.

Identify realistic prompts, expected outcomes, current failures, required tools, and capability limits. Reuse existing skills instead of near-duplicates. Keep project-specific facts in project instructions.

Use a lowercase hyphenated name and precise trigger description, YAML name/description, and supported UI metadata. Keep SKILL.md concise with directly linked heavy references. Bundle scripts only for reusable deterministic work; inspect and run them with controlled inputs.

Where practical establish a baseline before changing behavior. For adaptations test tool assumptions, authorization, reference resolution, sizing, and completion evidence. Evaluate consuming-agent behavior rather than grepping prose.

When skill-creator calls for independent forward-testing and tools permit, use a fresh-context agent with a user-like task and skill path. Give raw inputs, not the desired reasoning/suspected fix/expected answer. Inspect outputs and artifacts. One trial does not prove broad reliability or improvement without comparable baseline evidence.

Use pressure scenarios proportionately for discipline rules; check preservation of user work and truthful validation claims. Use structural templates for missing fields and observable conditions for conditional behavior.

Run the provided structural validator and check metadata/resources/links. Structural checks do not replace behavioral evaluation. Keep temporary fixtures/logs outside the installed skill.

Create in the host's persistent Skills workspace; stage only the skill, commit, and push as required. Preserve license/provenance. If push fails, retain files and report failure without claiming installation. Do not return unsolicited ZIPs or link installed skill files when host rules forbid it.
