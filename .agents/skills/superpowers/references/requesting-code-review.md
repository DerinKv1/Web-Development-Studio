# Requesting code review

Review requirements first, then implementation quality. Use code-review when available. An author review is self-review, not independent review.

Provide problem, spec/acceptance criteria, exact constraints, full relevant diff/files or base/head range, test evidence, and concerns. Record base before implementation; HEAD~1 drops earlier commits in multi-commit tasks. Include relevant uncommitted/new files.

When delegation is authorized, give a reviewer isolated task-local artifacts without telling it to suppress suspected findings. Otherwise perform a distinct self-review. A code fix request does not automatically authorize external GitHub reviews/comments.

Review contract:
1. Spec: missing behavior, unintended scope, wrong exact values, broken interfaces.
2. Quality: correctness, error paths, state, relevant concurrency/security, maintainability, test strength.
3. Evidence: concrete file/line or reproduction per finding; separate verified defects, plausible risks, and unavailable evidence.
4. Severity by user impact: critical is dangerous/fundamentally broken; important is materially incorrect; minor is limited polish/maintenance. Spec silence does not make a real defect minor.

Return assessment, actionable findings, and validation limits. Fix material findings, dispute unsupported ones with evidence, and verify amendments. Do not perform redundant reviews/checks solely because two skills overlap.
