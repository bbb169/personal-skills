---
name: create-skill
description: Use when creating or revising a Codex skill to group instructions, choose headings and decide what belongs in references. Extends the built-in skill-creator.
---

# Create or revise a skill

Follow the built-in `$skill-creator` first. Apply the guidance below to the skill document itself.

## Outline the skill

1. **Map the workflow before drafting.** List the main actions in order. Mark where a prompt, failure or decision changes what happens next.
2. **Use main headings for distinct tasks or phases.** Start a new section when the goal changes. Keep steps that serve the same goal together.
3. **Name each independent scenario by its trigger and action.** Use a concrete condition and a verb that tells what to do. Keep routine steps and local fallbacks in the section body.

For example, focusing the email field belongs under **Sign in to the portal**. A later browser prompt gets its own subheading, **When Chrome asks to save the password, click Save**.

## Group related instructions

- **Separate** a scenario when it has an independent trigger or requires a distinct recovery procedure.
- **Merge** steps, related conditions and fallbacks that belong to the same operation. Keep rules that answer the same question together.

Within a section, use numbered lists for sequential steps and bullets for alternatives.

## Split a large section

- Keep frequently used instructions in `SKILL.md`.
- Move lengthy, scenario-specific instructions into `references/`.
- Link each reference at the decision point and specify when to read it.

## Check the headings alone

Scan the headings without the body text.

- [ ] Each scenario heading identifies its trigger and action.
- [ ] Overlapping headings are combined or clearly distinguished.
- [ ] Tables and navigation guides that repeat the outline are omitted.
