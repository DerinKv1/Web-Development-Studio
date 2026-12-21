# Systematic debugging

Find the failing boundary/root cause before changing production behavior. Use diagnosing-bugs when available.

## Investigate
Read relevant errors and stack traces. Record reproduction, expected/actual behavior, and environment. Reproduce or gather observations characterizing intermittence. Inspect recent diffs, versions, config, and working cases.

For multiple components, trace inputs, outputs, and config at each boundary. Add targeted instrumentation that resolves uncertainty. Log only necessary non-sensitive data; never dump credentials or all environment variables. Trace bad values backward through callers to their original producer.

## Compare
Find a working example and compare exact input, state, version, timing, and side effects. Read the relevant implementation/primary documentation sufficiently to understand the pattern before adapting it.

## Hypothesize
State X causes Y because evidence Z. Choose the smallest experiment that could disprove it; change one variable. Revise failed hypotheses rather than stacking speculative fixes. Record meaningful failed attempts.

## Fix
Add meaningful reproduction/regression protection where warranted. Fix the source, run the original reproduction and relevant checks, and remove unnecessary temporary instrumentation.

After several failed attempts, especially three proposed root-cause fixes, reassess assumptions, coupling, state, and architecture before patching again. Explain material scope changes. Three failed guesses do not alone prove architecture is wrong.

## Supporting techniques
- Root-cause tracing: find the earliest violated contract, rather than hiding a broken producer with a late null check.
- Defense in depth: validate external data at entry, business invariants at the owning module, and destructive operations at their boundary; each layer needs a distinct reason.
- Condition-based waiting: await the real event/state with a bounded timeout and diagnostics. Replace guessed sleeps; use controlled clocks for actual debounce/throttle tests.
- Pollution isolation: use a fresh test workspace and narrow by groups/bisection; inspect ordering/cleanup. Do not run destructive polluter helpers against real user state.

Distinguish an external/environmental cause from an application defect. Report evidence, experiments, and remaining uncertainty.
