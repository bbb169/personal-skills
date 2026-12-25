---
name: create-skill
description: Use when creating or revising a Codex skill, especially when organizing SKILL.md, clarifying when rules apply, or incorporating feedback. Extends the built-in skill-creator.
---

# Create or revise a skill

Read and follow the built-in `$skill-creator` first. Use its current guidance for discovery, files, tooling and validation. Apply the guidance below to the skill document itself.

## Preserve the requested behavior

### New skills

Identify the requests the skill should handle, the decisions it should guide and where its work ends. Include a rule only when it changes how the agent should act.

### Revisions

Read the current skill and the user's latest corrections. Distinguish an explicit requirement from your interpretation of an example or past failure. If the user asks for an editorial change, preserve the existing behavior. For example, adding headings to a planning skill does not require generated plans to use those headings.

## Organize the instructions

### Start with the headings

Sketch the outline before drafting paragraphs. Use the main headings for the major tasks or phases. Use subheadings to distinguish situations that call for different actions. Name the condition or decision clearly enough that a reader scanning the headings can find the relevant instruction.

### Group related guidance

Keep rules that answer the same question together. Split a section when its instructions apply under different conditions or a reader needs to find them independently. Avoid fixed heading counts and one heading per sentence. Skip tables and routing guides that repeat the outline.

### Keep the details that change decisions

Remove repeated explanations while preserving important constraints, exceptions and verified examples. Add an example only when it resolves an ambiguity the text leaves open.

## Review the skill

Read the headings alone, then follow a realistic request through the relevant instructions. Check that the reader can find the right guidance and that the result stays within the user's request. For a revision, compare the diff with the requested change and remove any unintended new obligations.
