# Test-driven development

Use RED–GREEN–REFACTOR for substantive features, bug fixes, and refactors needing regression protection. Use the existing test runner and relevant tdd skill.

1. RED: write one minimal test for observable behavior with independently derived expected values.
2. Verify RED: run it; confirm failure is caused by missing/wrong behavior. Import errors, broken fixtures, and typos do not establish meaningful RED evidence.
3. GREEN: implement the minimum change that meets the contract.
4. Verify GREEN: run focused tests, relevant regression checks, and required repo checks; read failures and exit status.
5. REFACTOR: improve boundaries, names, or duplication while preserving behavior; rerun affected checks.

Before asserting, name a realistic production defect the test catches. Test public behavior, boundary payloads, state transitions, or meaningful side effects. Do not compute expected values using production logic.

Prefer real components. Mock expensive/external boundaries only when needed; understand replaced side effects and use realistic data shapes. Assert arguments/order when part of the contract. Keep test-only cleanup in test utilities. A test confirming a mock exists, a constant equals itself, or source contains a line adds no behavioral protection.

Mentally mutate a branch, validation, argument, or side effect; a relevant test should detect it. Scale broader checks to risk and repo requirements. Do not repeatedly run unchanged passing suites without reason.

Do not add new tests for simple reversible copy/style/configuration edits or throwaway prototypes unless meaningful behavior or repo requirements warrant them. Inspect/render or use existing checks.

If code already exists, preserve it and user edits. Add a regression test; where practical demonstrate failure against the pre-fix state in an isolated copy. State whether test-first evidence actually exists. Never delete working code to enforce upstream's “delete and restart” ritual or call an unobserved cycle verified.
