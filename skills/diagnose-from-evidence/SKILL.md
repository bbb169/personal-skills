---
name: diagnose-from-evidence
description: Investigate contradictory runtime behavior, logs or test results. Use when a user asks why a symptom persists despite apparently successful checks or challenges an inferred cause.
---

# Diagnose from evidence

- Define one failing case and the closest successful comparison. Record what each observation measured, when it happened and which process, version, environment or request produced it.
- Separate direct evidence, plausible explanations and missing observations. A successful connection now can coexist with an earlier timeout. A configured destination alone cannot identify the endpoint of an earlier failed request.
- Trace the relevant data or request across boundaries. Use an isolated reproduction or a narrowly scoped read-only check that distinguishes the leading explanations. Prefer the actual runtime when the behavior depends on it.
- For intermittent failures, group successful and failed requests by the actual destination and running version. Compare the configured targets with ready instances. After a change, separate rollout samples from steady-state results and report how many requests reached each target.
- For partial results, check each dependency’s response and defaults before blaming the display. For a missing result, follow the same item from generation through selection to final output. Record the first decision that excludes it. Vary one input at a time before attributing the failure to that input.
- If evidence is missing, state exactly what remains unknown and which observation would resolve it. Do not invent a cause or treat a simulated test as live verification.
- Explain how the observations fit together. Recommend the smallest actionable next step, its expected result and how to verify recovery. Keep private data out of shared examples and diagnostics.
