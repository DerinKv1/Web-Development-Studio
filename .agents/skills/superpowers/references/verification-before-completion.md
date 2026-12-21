# Verification before completion

Make claims only as strong as evidence on the final relevant artifact.

Identify the check proving each claim; run it on current files or use still-valid evidence when nothing affecting the result changed. Read output, exit code, warnings, and failures. Compare to requirements. A still-running process has not passed.

| Claim | Required evidence |
|---|---|
| Focused tests pass | Completed run and named scope without failures there |
| Full suite passes | Actual completed full-suite command/result |
| Build succeeds | Successful build on final relevant code |
| Bug fixed | Original reproduction/regression now passes |
| Test catches regression | Observed meaningful failure then success |
| Requirements met | Requirement/artifact check and relevant execution evidence |
| Agent completed | Inspected deliverable plus verification, beyond its report |
| Work Mode skill saved | Validation plus successful intended git push |
| Installed/active | Supported discovery/install result; local files do not prove global activation |

Check the full intended diff, new files, scope, and acceptance criteria. Distinguish frontmatter validation from behavioral evaluation, lint from build, and build from end-to-end behavior.

Do not rerun an expensive unchanged check merely to have output in the final message. Rerun when edits, environment changes, failures, or unresolved concerns invalidate evidence. Report existing failures/unavailable checks accurately. Never imply publication because local work finished.
