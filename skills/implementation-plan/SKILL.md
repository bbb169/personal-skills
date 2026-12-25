---
name: implementation-plan
description: Write or revise a standalone Markdown plan for a coding change, with confirmed decisions, dependency-ordered edits and verified code examples. Use when the user requests an implementation plan, including a plan for review before coding.
---

# Implementation plan

Give the reader enough detail to implement each remaining change without guessing at a contract or revisiting a settled decision.

If the user asks to discuss first, stay in discussion. A plan request authorizes saving and linking the plan. Stop there unless the user also asks for implementation. A plan request alone does not authorize staging or committing changes.

## 1. Investigate every issue before drafting

Complete the investigation for every requested change before writing or presenting the plan. When revising, start from the latest saved plan and check it against current code and confirmed decisions.

- Identify each requirement, the scenarios where it applies and the expected outcome in each scenario. For a reported defect, establish what causes the observed behavior.
- Read the repository guidance. Trace each affected path from its entry point through calls, transformations and failure handling to the result. Verify contracts, existing helpers and integration points against the source.
- Follow up on gaps and conflicting evidence until you can explain what happens today, what must change and why for every scenario. Check available sources before asking the user.
- If missing evidence or a user decision still affects the design, pause before drafting. Report what remains unknown, why it matters and what would resolve it. Ask only for the missing information or decision. Resume once it is resolved.

Keep investigation notes and unresolved alternatives out of the plan.

## 2. Write the plan

Start with the intended behavior. Use a descriptive subheading for each requirement that names the scenario and the required behavior. When a requirement varies by scenario, give each distinct behavior its own subheading.

For example, a search plan might use these subheadings under **Search results**.

- `### When filters change, restart at the first page`
- `### When the user loads more, keep the filters and append results`

Order the edits by dependency. Put shared changes before the scenarios that depend on them and refer back to those changes where needed. For work spanning several components, show how the output of one becomes the input to the next.

When revising, preserve valid edits and verified examples, remove superseded work and update dependent steps and samples together.

For each substantive step, keep these details together.

- **Where** — Name the affected file and entry point. Distinguish proposed symbols from existing ones.
- **What changes** — Describe the concrete edit and the confirmed decision it implements. Include existing behavior only where it explains an integration point, dependency or contract.
- **Core logic** — Show a short code example. Verify calls, signatures, fields and behavior against the source and confirmed decisions. Omit routine error handling and defensive checks unless they illustrate the behavior being changed.

Let the work determine the number of steps and examples. Shorten prose by removing repetition. Preserve the details needed to implement every deliverable. Where helpful, show concrete inputs and outputs or use a small diagram to explain the flow.

Include unit testing or acceptance steps only when the user explicitly requests that category.

## 3. Check coverage before saving

- Map every confirmed requirement to a scenario subheading and concrete edits. Verify each deliverable independently, then check the contracts they share.
- Make sure paths, symbols, signatures and field names agree across steps and examples.

## 4. Save, reread and share

Save a standalone Markdown file with a descriptive name. Choose its location in this order.

1. Use the user's requested path when specified.
2. Otherwise, keep the plan out of version control even if the repository recommends a tracked planning directory. Verify the proposed file in a suitable ignored folder with `git check-ignore -q -- <path>`.
3. If Git is unavailable or no suitable ignored folder exists, use a project-specific directory under `${CODEX_HOME:-$HOME/.codex}/tmp/plans/`.

After every save or revision, reread the entire saved file. For each item, ask **what still needs to change?** Remove completed work, reminders to leave things unchanged, unrelated cleanup and future tasks. Save corrections and repeat the full read until every item supports a remaining edit.

Resolve links from the saved location. Verify that the local link opens the plan and include it in the reply.

## When implementation is requested

Wait until the entire plan is implemented before running unit tests or type checks, unless the user requests an earlier check. Finishing one step is insufficient. Add unit tests only when explicitly requested, even after implementation is complete.

## Supplementary reference

Use [Superpowers writing-plans self-review](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md#self-review) where it agrees with the user's instructions and this skill.
