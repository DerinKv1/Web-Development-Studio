---
name: api-design-principles
description: Design or review maintainable REST and GraphQL API contracts, endpoint
  naming, request and response schemas, pagination, error semantics, versioning and
  compatibility. Use when planning an API, reviewing API specifications, defining
  frontend-backend contracts or refactoring an existing interface.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# API Design Principles

Adapted for ChatGPT/Codex from [wshobson/agents API design principles](https://github.com/wshobson/agents/blob/main/plugins/backend-development/skills/api-design-principles/SKILL.md). Consult the repository and current framework documentation for implementation details.

## Contract workflow

1. Identify clients, user journeys, domain vocabulary, data sensitivity, existing contracts, constraints and authorization roles. Ask only questions that change the contract. Prefer extending existing conventions rather than imposing a new protocol.
2. Define resources and ownership boundaries. For REST, name resources consistently, choose correct HTTP methods and status semantics, and avoid endpoints that mirror storage implementation. For GraphQL, select explicit domain types, queries and mutations and define resolver authorization, pagination and query cost limits.
3. For each operation, define purpose, method/path or type, required authorization, input schema/validation, success schema, errors, idempotency and side effects. Specify filtering, sorting, cursor or offset pagination with a stable sort and bounded size, timestamps, IDs, and concurrency rules as required.
4. Design uniform errors with machine-readable codes, no sensitive internals, and correlation where needed. Specify retries and rate limits. Consider caching/conditional requests only when justified. Specify compatibility and versioning before making breaking contract changes.
5. Produce example inputs and outputs and an OpenAPI or GraphQL schema when useful. Validate examples against the schema and align frontend types, server handlers and database ownership checks. Separate API contract from persistence schema.
6. Review edge cases: invalid input, unauthenticated/unauthorized calls, cross-tenant access, missing resource, conflicts, retries, duplicate requests and large collections. Define integration tests for success and failure before implementation; coordinate with tdd and security-best-practices when available.
7. Summarize decisions, alternatives, tradeoffs, unresolved constraints and acceptance tests. Avoid designing unused endpoints or choosing GraphQL solely for novelty.

Use mock examples without private data. Do not call write endpoints or alter deployed APIs unless the user requests such action.
