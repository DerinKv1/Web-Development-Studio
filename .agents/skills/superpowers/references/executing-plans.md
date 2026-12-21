# Executing plans

Read the plan, source requirements, repository instructions, current diff, and branch state. Check shared interfaces agree. Reuse existing isolation; read the worktree reference if needed. Resolve routine plan defects against requirements and record material deviations.

For long tasks, keep a plan-specific progress record with task identity, changed files/commit ranges, checks, open findings, and next action. Persist expensive-to-reproduce work as the host requires. After compaction reconcile it with files and git history; do not repeat completed work from memory alone.

For each task:
1. Read its exact requirements and prerequisite outputs.
2. Mark in progress.
3. Use meaningful failing tests for substantive behavior; inspection/existing checks for low-impact edits.
4. Implement the smallest coherent change.
5. Run checks, read outputs and exit codes, and compare with acceptance criteria.
6. Investigate unexpected failure systematically. Correct defective plan details against source requirements and record why.
7. Mark complete only with evidence; carry unresolved concerns forward.

Continue all authorized tasks without “should I continue?” prompts. Communicate progress under host rules. Pause dependent work only for a real blocker or required authorization; continue useful independent work.

Finally review the full deliverable against requirements and quality. Use a reviewer only when authorized; otherwise perform and label self-review. Fix material findings, verify amended paths, and apply verification/finishing references. Preserve useful records and user work instead of automatically deleting a workspace.
