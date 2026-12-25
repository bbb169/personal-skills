---
name: implementation-plan
description: Write or revise a standalone Markdown plan for a coding change, with confirmed decisions, dependency-ordered edits and verified code examples. Use when the user requests an implementation plan, including a plan for review before coding.
---

# Implementation plan

## Planning workflow

**Investigate → Choose the plan structure → Write the edits → Check coverage → Save and share**

| Situation | Where to start | When to proceed |
| --- | --- | --- |
| Discussion only | Clarify the problem and trade-offs | Wait for a plan request before drafting. |
| New plan | [Investigate the requirements](#1-investigate) | Every affected scenario and design decision is understood. |
| Existing plan | [Recheck the saved plan](#revisions) | You know which edits remain valid and which dependencies changed. |
| Conflicting evidence | [Resolve the discrepancy](#conflicting-evidence) | The evidence explains the observed behavior. |
| Missing access or decision | [Report the blocker](#open-decisions) | The missing evidence or decision is available. |
| Investigation complete | [Choose the outline](#2-choose-the-plan-structure) | The reader can locate every requirement from the headings alone. |

A plan request authorizes saving and linking a standalone Markdown plan. Stop there unless the user also requests implementation. A plan request alone does not authorize staging or committing changes.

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

## 2. Choose the plan structure

Start the saved plan with the intended outcome. Choose the outline that best explains the work. Each row shows the section order for that situation. Give each requirement a descriptive heading. When outcomes vary, use a subheading for each trigger and its required behavior.

| When the work involves | Suggested section order |
| --- | --- |
| One localized change | Expected behavior → Edit at the affected entry point |
| A defect | Failing condition → Verified cause → Correction at the failure point |
| Different outcomes for different inputs | Shared rules → One subsection per trigger and outcome |
| A contract crossing components | Contract → Producer → Mapping → Consumer → Changed failure behavior |
| Several independent deliverables | Shared dependencies → One section per deliverable → Integration points |

Combine outlines where needed. For example, a multi-component feature can have separate scenarios within the consumer section. Omit sections that require no change. A revision follows the outline of the remaining work.

### Example outline for a search feature

The request changes both the API contract and how the results screen handles pagination. The headings alone should show where each decision belongs.

```markdown
# Keep search results consistent when filters change
## Return a cursor with each results page
## Apply the cursor on the results screen
### Filters changed — clear the cursor and replace results
### Load more — reuse the filters and append results
### Late response — discard results for the previous filters
```

## 3. Write the edits

### Dependencies across components

Order edits by dependency. Put shared changes before the scenarios that depend on them. Show how one component’s output becomes the next component’s input, including any mapping or failure behavior that changes.

### Details for each substantive edit

- **Where** — Name the affected file and entry point. Distinguish proposed symbols from existing ones.
- **What changes** — Describe the concrete edit and the confirmed decision it implements. Include existing behavior only where it explains an integration point, dependency or contract.
- **Core logic** — Show a short code example. Verify calls, signatures, fields and behavior against the source and confirmed decisions. Omit routine error handling and defensive checks unless they illustrate the behavior being changed.

Cover every significant piece of logic in the edits and verified examples. Let complexity determine the number of steps and examples. Remove repetition without imposing a word limit, step count or snippet quota. Where helpful, show concrete inputs and outputs or use a small diagram to explain the flow.

### Optional tests and acceptance steps

Include tests or acceptance steps only when explicitly requested. A request for unit tests does not imply acceptance steps, or vice versa.

## 4. Check coverage

- Read the headings alone. Can a reader find each requirement and tell which scenario it covers? Then map every requirement to the concrete edits beneath its heading.
- Review each deliverable independently against the source, including delegated work. Follow each changed contract through its callers to the final output. Check shared contracts across deliverables.
- Make sure paths, symbols, signatures and field names agree across steps and examples.

## 5. Save and share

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
