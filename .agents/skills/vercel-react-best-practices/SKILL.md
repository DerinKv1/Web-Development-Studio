---
name: vercel-react-best-practices
description: Optimize React and Next.js applications by identifying avoidable request
  waterfalls, excessive JavaScript bundles, inefficient server and client rendering,
  and redundant data fetches. Use for React/Next.js implementation, performance review,
  profiling, optimization and refactoring.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# React Best Practices

Adapted for ChatGPT/Codex from [Vercel Engineering's React best practices](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md). This skill implements a compact workflow; consult upstream rule files for detailed examples when accessible and verify guidance against installed React/Next.js versions.

## Performance workflow

1. Inspect package versions, routing mode, server/client boundaries, data flow and existing performance tests. Establish the user's target (load time, interaction latency, render cost or network usage). Record baseline measurements from available profiling, production builds, browser traces or network timings; label estimates.
2. Prioritize independent async requests running concurrently, deferring unneeded requests, request deduplication, and streaming expensive content where appropriate. Preserve real dependencies; avoid parallelizing requests with ordering requirements.
3. Inspect bundle output for heavyweight dependencies, barrel exports, unnecessarily client-side modules and third-party scripts. Consider dynamic imports for heavy noncritical features and keep client boundaries narrow, without harming accessibility or causing loading flashes.
4. On servers, avoid overfetching, excessive serialization, repeated reads and unsafe cross-user caches. Use framework-compatible request caching only with explicit scope and invalidation appropriate to sensitive or tenant-scoped data.
5. In client code, minimize redundant fetches, subscriptions, event listeners and state. Prefer deriving values directly during render where inexpensive; use memoization only for demonstrated expensive work or stable identity requirements. Maintain correctness, accessibility and error/loading behavior.
6. For long lists or intensive rendering, measure before selecting virtualization, deferred updates, efficient lookups or moving work off the critical path. Avoid speculative micro-optimizations and version-incompatible APIs.
7. Apply focused changes, preserve UX, and measure again using same conditions. Run applicable type checks, builds, unit/integration tests and webapp-testing. Report before/after numbers only when observed, along with remaining limitations.

Return a prioritized bottleneck list with evidence, affected files, change, tradeoffs and verification. Separate React-wide rules from Next-specific rules.
