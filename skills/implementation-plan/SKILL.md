---
name: implementation-plan
description: Write or revise a standalone Markdown plan for a coding change, with confirmed decisions, dependency-ordered edits and verified code examples. Use when the user requests an implementation plan, including a plan for review before coding.
---

# Implementation plan

Give the reader enough detail to implement each remaining change without guessing at a contract or revisiting a settled decision.

If the user asks to discuss first, stay in discussion. A plan request authorizes saving and linking the plan. Stop there unless the user also asks for implementation. A plan request alone does not authorize staging or committing changes.

## 1. Investigate every issue before drafting

Do not draft or present the plan until you can explain the current behavior, the required change and the reason for it in every affected scenario.

### For each requirement, define the expected behavior

Identify the scenarios where the requirement applies and the expected outcome in each. For a reported defect, reproduce or trace the failure until the evidence explains its cause.

### For each affected path, trace the current implementation

Read the repository guidance. Follow the entry point through calls, transformations and failure handling to the final output. Verify contracts, reusable helpers and integration points against the source.

### When evidence conflicts or is incomplete, investigate further

Identify which observation would distinguish the possible explanations. Check the relevant source, runtime evidence or a focused reproduction. Resolve contradictions before choosing an approach.

### When a design question remains open, pause before drafting

Exhaust the available checks first. If evidence is inaccessible or a decision belongs to the user, explain what remains unknown, why it affects the design and what would resolve it. Ask only for the missing information or decision. Begin drafting once it is resolved.

Keep investigation notes and unresolved alternatives out of the plan.

### When revising a plan, recheck the latest version

Read the latest saved plan before editing. Compare it with current code and confirmed decisions. Preserve valid edits and verified examples, remove superseded work and update dependent steps and samples together.

## 2. Write the plan

### When behavior varies by scenario, give each outcome a heading

Start with the intended behavior. Use a descriptive subheading for each requirement. If the same requirement has several outcomes, name the trigger and outcome in each subheading.

For example, under **Search results** use headings like these.

- `### When filters change, restart at the first page`
- `### When the user loads more, keep the filters and append results`

### When changes span components, show how they connect

Order edits by dependency. Put shared changes before the scenarios that depend on them. Show how one component’s output becomes the next component’s input, including any mapping or failure behavior that changes.

### For each substantive edit, show how to implement it

- **Where** — Name the affected file and entry point. Distinguish proposed symbols from existing ones.
- **What changes** — Describe the concrete edit and the confirmed decision it implements. Include existing behavior only where it explains an integration point, dependency or contract.
- **Core logic** — Show a short code example. Verify calls, signatures, fields and behavior against the source and confirmed decisions. Omit routine error handling and defensive checks unless they illustrate the behavior being changed.

Cover every significant piece of logic in the edits and verified examples. Let complexity determine the number of steps and examples. Remove repetition without imposing a word limit, step count or snippet quota. Where helpful, show concrete inputs and outputs or use a small diagram to explain the flow.

### When the user requests tests or acceptance steps

Include only the category requested. A request for unit tests does not imply acceptance steps, or vice versa.

## 3. Check coverage before saving

- Map every confirmed requirement to a scenario subheading and concrete edits.
- Review each deliverable independently against the source, including delegated work. Follow each changed contract through its callers to the final output. Check shared contracts across deliverables.
- Make sure paths, symbols, signatures and field names agree across steps and examples.

## 4. Save, reread and share

### Choose the plan location

Save a standalone Markdown file with a descriptive name. Choose its location in this order.

1. Use the user's requested path when specified.
2. Otherwise, keep the plan out of version control even if the repository recommends a tracked planning directory. Verify the proposed file in a suitable ignored folder with `git check-ignore -q -- <path>`.
3. If Git is unavailable or no suitable ignored folder exists, use a project-specific directory under `${CODEX_HOME:-$HOME/.codex}/tmp/plans/`.

### After every save or revision, review the complete plan

After each write, reread the entire saved file. For each item, ask **what still needs to change?** Remove completed work, reminders to leave things unchanged, unrelated cleanup and future tasks. Save corrections and repeat the full read until every item supports a remaining edit.

### Before sharing, verify the links

Resolve links from the saved location. Verify that the local link opens the plan and include it in the reply.

## When implementation is requested

Wait until the entire plan is implemented before running unit tests or type checks, unless the user requests an earlier check. Finishing one step is insufficient. Add unit tests only when explicitly requested, even after implementation is complete.

## Supplementary reference

Use [Superpowers writing-plans self-review](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md#self-review) where it agrees with the user's instructions and this skill.
