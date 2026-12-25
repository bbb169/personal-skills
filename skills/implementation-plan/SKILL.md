---
name: implementation-plan
description: Write or revise a standalone Markdown plan for a coding change, with confirmed decisions, dependency-ordered edits and verified code examples. Use when the user requests an implementation plan, including a plan for review before coding.
---

# Implementation plan

Give the reader enough detail to implement each remaining change without guessing at a contract or revisiting a settled decision.

If the user asks to discuss first, stay in discussion. A plan request authorizes saving and linking the plan. Stop there unless the user also asks for implementation. A plan request alone does not authorize staging or committing changes.

## 1. Establish what needs to change

- Read the applicable repository guidance and trace the closest implementation from the entry point through calls and transformations to the result. Identify existing helpers to reuse and any failure behavior the change affects.
- Resolve questions the available sources can answer. Report decisions that still need confirmation separately. Keep investigation notes and unresolved alternatives out of the plan.
- When revising, read the latest saved plan before editing. Compare it with current code and the latest decisions. Preserve valid edits and verified examples, remove superseded work and update dependent steps and samples together.

## 2. Write the plan

Start with the intended behavior. Organize the remaining changes in dependency order. For work spanning several components, show how the output of one becomes the input to the next.

For each substantive step, keep these details together.

- **Where** — Name the affected file and entry point. Distinguish proposed symbols from existing ones.
- **What changes** — Describe the concrete edit and the confirmed decision it implements. Include existing behavior only where it explains an integration point, dependency or contract.
- **Core logic** — Show a short code example. Verify calls, signatures, fields and behavior against the source and confirmed decisions. Omit routine error handling and defensive checks unless they illustrate the behavior being changed.

Let the work determine the number of steps and examples. Shorten prose by removing repetition. Preserve the details needed to implement every deliverable. Where helpful, show concrete inputs and outputs or use a small diagram to explain the flow.

Include unit testing or acceptance steps only when the user explicitly requests that category.

## 3. Check coverage before saving

- Map every confirmed requirement to a concrete edit. Check each deliverable independently, then check shared contracts across them.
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
