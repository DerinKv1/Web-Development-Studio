---
name: supabase-development
description: Build, review, secure, migrate, and troubleshoot Supabase applications
  and PostgreSQL databases. Use for Supabase Database, Auth, RLS, Storage, Realtime,
  Edge Functions, Vectors, Cron, Queues, CLI, MCP, client libraries, migrations, schema
  design, query performance, connection pooling, locking, and production diagnostics.
---

> Studio scope: follow root AGENTS.md, the task packet and existing project constraints first. Use only the relevant parts of this skill. Commands are examples, not automatic actions: use checked, existing or pinned tools, inspect scripts/registry diffs before execution, and never grant new permissions, transmit private data, overwrite unrelated files, deploy production or install dependencies without the applicable authorization. Prefer platform-native tools when available.

# Supabase development

Use current Supabase and PostgreSQL guidance, preserve migration history, and treat authorization and production writes as high-risk surfaces.

## Start with context

1. Inspect the repository, package manager, Supabase directory, `config.toml`, migrations, declarative schemas, generated types, environment-variable names, and existing test commands.
2. Determine whether the target is local, preview, staging, or production. Resolve the exact project and schema before any connected operation.
3. Prefer an available Supabase connector or MCP integration for project-aware reads. Use the CLI or SQL only when appropriate for the repository and environment.
4. Verify volatile behavior against current official Supabase documentation and changelog. For PostgreSQL semantics, prefer current PostgreSQL documentation.
5. Establish a baseline: reproduce the error, inspect relevant logs or query plans, and record pre-existing failures before editing.

## Safety boundaries

- Never expose or commit service-role keys, secret keys, database passwords, refresh tokens, or personal access tokens.
- Use publishable keys in public clients. Treat any `NEXT_PUBLIC_` variable as browser-visible.
- Begin with read-only inspection. Before modifying a remote database, confirm the project, environment, exact SQL or migration, rollback path, and expected impact.
- Require explicit user approval for production schema/data changes, destructive SQL, user/session revocation, storage deletion, or security-policy changes.
- Do not disable RLS, add `SECURITY DEFINER`, broaden grants, or use a privileged key merely to make an error disappear.
- Preserve unrelated migrations and user changes. Never rewrite applied migration history unless the user explicitly requests a recovery procedure and understands the consequences.

## Documentation and command discovery

- Prefer connected Supabase documentation search when available.
- Otherwise use official Supabase documentation, changelog, CLI help, and GitHub releases. Technical lookups should rely on primary sources.
- Discover CLI commands with `supabase --help` and nested `--help`; do not guess flags or minimum versions.
- Verify SDK and SSR integration APIs for the installed package version before changing authentication code.

## Schema workflow

### Declarative projects

If `supabase/schemas/` exists or `schema_paths` is configured, edit the desired schema state, generate the migration with the project's documented workflow, review the diff, run advisors, and test from a clean local database.

### Imperative migration projects

Create a new migration using the installed CLI's supported command and naming format. Iterate locally, review the SQL, apply it to a disposable environment, run advisors and tests, then promote through the project's normal deployment flow.

Never use a remote production database as the first place to test a migration.

## Security review

- Enable RLS for every table exposed through the Data API and write policies for the real tenant or ownership model.
- Do not use user-editable metadata for authorization. Use trusted app metadata or database-backed authorization state.
- Remember that `TO authenticated` proves role membership, not row ownership.
- UPDATE policies generally need both row visibility and `WITH CHECK` constraints.
- Views, functions, storage objects, and RPCs require separate privilege analysis.
- Prefer `security_invoker`; tightly constrain any unavoidable `security_definer` function, revoke default public execution where appropriate, and set a safe search path.
- Validate behavior as anon, authenticated users from different tenants, the owner, and privileged server code.

## PostgreSQL reference library

Load only the rule files relevant to the task:

| Area | Files |
|---|---|
| Query performance | `references/query-*.md` |
| Connections | `references/conn-*.md` |
| Security and RLS | `references/security-*.md` |
| Schema design | `references/schema-*.md` |
| Locking and concurrency | `references/lock-*.md` |
| Data access patterns | `references/data-*.md` |
| Monitoring | `references/monitor-*.md` |
| Advanced features | `references/advanced-*.md` |

Use `references/_sections.md` as the category index. Treat examples as guidance and verify version-dependent SQL against current official documentation.

## Diagnose methodically

1. Capture the exact error, request, role, user/tenant, environment, and timestamp.
2. Check recent migrations, RLS policies, grants, schema exposure, token freshness, service logs, and relevant database logs.
3. For slow SQL, collect `EXPLAIN (ANALYZE, BUFFERS)` only in a safe environment or with production-safe precautions; inspect row estimates, scans, joins, locks, and I/O before proposing an index.
4. Change one causal factor at a time and rerun the same reproduction.
5. If two or three attempts fail, stop retrying and revisit the diagnosis and documentation.

## Verify and report

Run the repository's formatting, type checks, tests, local migration reset or equivalent, RLS tests, advisors, and focused queries as applicable. Report:

- files and database objects changed;
- environment actually tested;
- commands and checks that passed or failed;
- security and data-impact considerations;
- rollback or recovery path;
- anything not verified.

Never claim a remote change succeeded from generated SQL alone.
