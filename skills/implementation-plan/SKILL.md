---
name: implementation-plan
description: Write or revise a standalone Markdown plan for a coding change, with confirmed decisions, dependency-ordered edits and verified code examples. Use when the user requests an implementation plan, including a plan for review before coding.
---

# Implementation plan

If the user asks to discuss first, wait for a plan request before drafting. For a plan-only request, save and link the standalone Markdown plan. Stop before implementing, staging or committing changes.

## 1. Investigate

Do not draft or present the plan until you can explain the current behavior, the required change and the reason for it in every affected scenario. Keep investigation notes and unresolved alternatives out of the plan.

### Revisions

Start with the latest saved plan. Compare it with current code and confirmed decisions. Preserve valid edits and verified examples, remove superseded work and update dependent steps and samples together.

### Requirements

Identify the triggering conditions and expected outcome for each requirement. For a defect, reproduce or trace the failure until the evidence explains its cause.

### Current implementation

Read the repository guidance. Follow each affected path from its entry point through calls, transformations and failure handling to the final output. Verify contracts, reusable helpers and integration points against the source.

### Conflicting evidence

Identify which observation would distinguish the possible explanations. Check the relevant source, runtime evidence or a focused reproduction. Resolve contradictions before choosing an approach.

### Open decisions

Use available sources first. If missing evidence or a user decision still affects the design, pause. Explain what remains unknown, why it matters and what would resolve it. Ask only for the missing information or decision.

## 2. Write the plan

Start with the intended behavior. Organize the remaining changes in dependency order. For work spanning several components, show how the output of one becomes the input to the next.

### Details for each substantive edit

#### Where

Name the affected file and entry point. Distinguish proposed symbols from existing ones.

#### What changes

Describe the concrete edit and the confirmed decision it implements. Include existing behavior only where it explains an integration point, dependency or contract.

#### Core logic

Show a short code example. Verify calls, signatures, fields and behavior against the source and confirmed decisions. Omit routine error handling and defensive checks unless they illustrate the behavior being changed.

### Coverage of significant logic

Cover every significant piece of logic in the edits and verified examples.

### Number of steps and examples

Let complexity determine the number of steps and examples.

### Conciseness without fixed limits

Remove repetition without imposing a word limit, step count or snippet quota.

### Inputs, outputs and diagrams

Where helpful, show concrete inputs and outputs or use a small diagram to explain the flow.

### Optional tests and acceptance steps

Include tests or acceptance steps only when explicitly requested. A request for unit tests does not imply acceptance steps, or vice versa.

## 3. Check coverage before saving

- Map every confirmed requirement to a concrete edit.
- Review each deliverable independently against the source, including delegated work. Follow each changed contract through its callers to the final output. Check shared contracts across deliverables.
- Make sure paths, symbols, signatures and field names agree across steps and examples.

## 4. Save and share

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
