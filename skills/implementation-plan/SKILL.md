---
name: implementation-plan
description: Write or revise a standalone Markdown plan for a coding change, with confirmed decisions, dependency-ordered edits and verified code examples. Use when the user requests an implementation plan, including a plan for review before coding.
---

# Implementation plan

## How to execute this skill

**Read this skill in full before starting. Follow every applicable step in order.**

Treat implementation planning as an **engineering design task**. Take the time to investigate thoroughly, evaluate alternatives and challenge your own decisions.

**Do not skip or abbreviate investigation, planning or review to produce an answer faster.**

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

Show a short, verified code example focused on the main implementation logic.

- **Preserve** meaningful control flow, function calls and data transformations.
- **Omit** routine field assignments, boilerplate and incidental details.
- **Omit** routine error handling and defensive checks unless they illustrate the behavior being changed.
- **Use actual code** rather than pseudocode.
- **Verify** calls, signatures, fields and behavior against the source and confirmed decisions.

#### When one example becomes too dense

**Split the implementation into logical parts by responsibility.** Present each part with a brief explanation and a **focused, verified code example**.

**Preserve meaningful implementation details** across examples. Do not move them into lengthy prose to shorten the code.

### Coverage and examples

Cover every significant piece of logic in the edits and verified examples. Use concrete inputs and outputs where helpful.

### Complex logic

For complex logic, include a diagram before the detailed edits. Show the decisions, parallel work, fallbacks and outcomes that matter for the change. Trace a concrete request through the diagram and check that each path agrees with the steps and code examples.

Use Mermaid for these diagrams and follow [$check-architecture-diagrams](../check-architecture-diagrams/SKILL.md).

### Length and level of detail

Let complexity determine the number of steps and examples. Remove repetition without imposing a word limit, step count or snippet quota.

### Optional tests and acceptance steps

Include tests or acceptance steps only when explicitly requested. A request for unit tests does not imply acceptance steps, or vice versa.

### Summarize file changes and architecture

As the final writing step, generate a **plain-text file tree** from the completed implementation plan. Place it after the intended behavior and before the detailed implementation.

- **Group** files by repository and directory.
- **Mark** each entry as [+] Add, [~] Modify, [−] Delete or [=] Reuse unchanged.
- **Describe** each file's responsibility briefly.
- Include unchanged files only when they clarify the architecture or an important integration point.

Verify existing paths against the source and ensure the tree agrees with the implementation steps and diagrams.

## 3. Save and share

### Choose the plan location

Save a standalone Markdown file with a descriptive name. Choose its location in this order.

1. Use the user's requested path when specified.
2. Otherwise, keep the plan out of version control even if the repository recommends a tracked planning directory. Verify the proposed file in a suitable ignored folder with `git check-ignore -q -- <path>`.
3. If Git is unavailable or no suitable ignored folder exists, use a project-specific directory under `${CODEX_HOME:-$HOME/.codex}/tmp/plans/`.

### After every save or revision, review the complete plan

Reread the entire saved plan. Review **every implementation step individually**, including its code examples, against the requirements and existing source code.

For each step, challenge the following:

- **Necessity** — What required behavior would break if this step were removed?
- **Reuse** — Does existing code already provide this functionality?
- **Complexity** — Can the same behavior be achieved more simply?
- **Overprotection** — Are validations, guards and fallbacks necessary and justified?
- **Code examples** — Does each example clearly demonstrate the core implementation logic? Remove incidental details while retaining enough actual code to understand how the change works.
- **Verbose prose** — Does any paragraph describe implementation logic, field definitions or execution steps that would be clearer as code or structured steps? **Rewrite those passages** and remove explanations that repeat the code.
- **File tree** — Does the tree accurately reflect all planned file changes, responsibilities and reuse? Update it whenever the implementation steps change.

**Repeat the step-by-step review after revisions until every remaining change is justified. Complete this review before sharing the plan.**

### Before sharing, verify the links

Resolve links from the saved location. Verify that the local link opens the plan and include it in the reply.

## When implementation is requested

Wait until the entire plan is implemented before running unit tests or type checks, unless the user requests an earlier check. Finishing one step is insufficient. Add unit tests only when explicitly requested, even after implementation is complete.
