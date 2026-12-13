---
name: implementation-plan
description: Write a standalone Markdown implementation plan for a requested code change, with ordered steps and a small code example per step. Use when the user asks for a coding plan, including a plan before implementation. Avoid triggering for routine progress updates, general advice or unrelated planning.
---

# Implementation plan

Inspect the applicable repository guidance, the closest existing implementation and its tests. Trace enough of the current behavior to identify the smallest set of edits. Reuse existing names, shared constants, helpers, fixtures and test patterns.

Save a self-contained Markdown file in the requested location. Otherwise follow the project's planning convention or use a descriptive filename such as `fix-empty-results-plan.md` in the workspace. Preserve unrelated files and existing user edits.

- Start with the intended behavior in one sentence. List only the necessary changes in dependency order. Omit unchanged components, non-goals, unrelated cleanup and generic checklists.
- For each numbered step, identify the file and function or test, describe the concrete edit, and show a small fenced code example in the relevant language. Prefer a few lines that illustrate the exact change. Clearly identify proposed symbols and avoid invented existing APIs.
- For bugs, show a regression test that demonstrates the failure before the fix. Follow the repository's testing conventions. Include relevant verification commands alongside the change they check. Distinguish expected results from executed checks.
- When a decision affects implementation, explain it briefly where it matters. Avoid speculative alternatives unless requested.

For example, in a project where the first item can be zero, a minimal plan could read as follows.

## Preserve a zero-valued first result

1. Add a regression case in `first.test.ts` for a valid zero.

   ```ts
   expect(first([0, 3])).toBe(0);
   ```

2. In `first.ts`, apply the fallback only when the first item is missing.

   ```ts
   return values[0] ?? null;
   ```

Adapt the example to the actual repository. Verify the saved file has a working link and a relevant code sample in every step. Link the Markdown file in the reply. A request for a plan alone authorizes writing the plan, not implementing or publishing the proposed changes.
