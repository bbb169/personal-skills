---
name: follow-codebase-patterns
description: Implement a focused feature or bug fix in an existing codebase when consistency with nearby code and tests matters. Use for code changes, especially when extending an established pattern.
---

# Follow codebase patterns

1. Read the applicable project guidance and locate the closest working example by behavior. Trace its caller, implementation and tests. Check the current diff so user edits remain intact.
2. Identify what the existing framework already handles. Reuse the same binding, data access, error handling and state ownership when they fit. For example, a standard Ant Design control inside a named Form.Item normally gets its value and change handler from the form.
3. Use existing tests and checks to pin down the behavior. For a bug, reproduce the failure where feasible. Add or expand tests only when the user explicitly asks. Match nearby test names, fixtures and parameterization. Use existing constants when their meaning matches.
4. Make the smallest coherent edit. Avoid duplicating shared behavior, introducing speculative abstractions or changing unrelated files. Before adding persistence, verify the actual runtime and retain only the requested data.
5. Run the relevant tests and repository checks. Inspect the final diff and report what passed, what failed and what remains unverified. Keep task-specific exceptions scoped to that request.
