# Writing plans

Inspect the actual repository and requirements before naming files, interfaces, dependencies, or commands. Plan decisions an implementer cannot infer.

Record goal, source requirements/spec, approach, stack, global constraints, and material risks. Break work into reviewable tasks with dependencies. Each task specifies exact files/responsibilities, consumed/produced interfaces, observable acceptance criteria, implementation steps, and verification commands with expected outcomes. Use RED–GREEN–REFACTOR where it provides meaningful behavioral protection.

Prefer signatures, exact required values, and essential algorithms over prewriting the whole implementation. Replace “handle edge cases” with a specific input and expected result. Group setup with the feature it supports; split at meaningful delivery boundaries.

Self-review requirement coverage, producer/consumer types and names, invalid/empty inputs, relevant permission/timeout behavior, and whether tests observe the contract rather than mocks or source text. Keep the plan proportional.

Use repo conventions or docs/superpowers/plans/YYYY-MM-DD-topic.md for a project; use a checklist for smaller work. Preserve the user's execution preference. Default inline when none was requested. If implementation is authorized, proceed without an extra method-selection approval gate; if planning-only, hand over the plan.
