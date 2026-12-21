# Dispatching parallel agents

Parallelize only when permitted and tasks are demonstrably independent. Several failing tests do not establish separate root causes.

Group by subsystem, dependency, shared state, and file ownership. Keep related failures together until evidence separates them. Avoid concurrent mutations to shared files, databases, ports, git index, and fixtures.

Give each agent one domain, raw relevant artifacts/errors, acceptance criteria, allowed files, constraints, and report contract. Use isolated task context. Omit your diagnosis when independent discovery matters. Require findings, changes, actual validation, and concerns.

Dispatch independent tasks concurrently through available tools. Keep shared-index commits/integration under one coordinator. Workers must not reset or overwrite one another. Use separate worktrees only when supported by the integration strategy.

Do non-conflicting local work while agents run. Inspect all results; reconcile interfaces/file ownership and verify combined behavior. Success reports do not prove successful integration.

If unavailable or unauthorized, execute sequentially inline. Batching independent read-only tool calls is distinct from spawning agents and may still be supported.
