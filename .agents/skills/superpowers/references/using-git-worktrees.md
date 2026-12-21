# Using Git worktrees

Inspect before creating isolation. Preserve unrelated changes and host-managed state.

Use read-only commands appropriate to the installed git:
- git status --short
- git branch --show-current
- git rev-parse --show-toplevel
- git rev-parse --absolute-git-dir
- git rev-parse --path-format=absolute --git-common-dir
- git rev-parse --show-superproject-working-tree
- git worktree list --porcelain

Compare resolved git/common paths. Reuse an existing linked worktree. Interpret submodules separately. An empty branch means detached HEAD, not permission to replace the workspace. If not a repo, do not fabricate branch state.

Honor user preferences and native host tools. Create isolation when useful within authorization; a small edit may remain in place. In persistent Skills repos follow skill-creator's actual save procedure rather than forcing another branch.

For manual worktrees, check branch/path availability and ignore any project-local worktree directory before creation. Avoid gratuitous ignore-file changes; use a suitable external location when better.

Run only necessary setup using the existing package manager/lockfile. Inspect relevant scripts and record an appropriate baseline. Distinguish pre-existing failures from new failures; do not overwrite lockfiles speculatively.

Track the exact worktree this task created. A directory name is not ownership evidence. Never remove pre-existing/host-created worktrees, force removal containing user files, or reset unrelated changes. If creation is blocked, report the limitation and safely continue in place when possible.
