---
name: implementation-plan
description: Write a standalone Markdown implementation plan with confirmed decisions and ordered changes. Use when the user asks for a coding plan, including a plan before implementation.
---

# Implementation plan

Read the applicable repository guidance and trace the closest implementation to identify the required changes. Investigate unclear points in the available sources before drafting. Keep any decision that still needs confirmation outside the plan and report it separately.

Save the plan as a standalone Markdown file wherever the user explicitly requests. Otherwise, keep it out of version control even when the repository documents a tracked planning directory. Use a suitable Git-ignored folder and verify the proposed file path with `git check-ignore -q -- <path>`. If no suitable ignored folder exists or Git is unavailable, use a project-specific directory under `${CODEX_HOME:-$HOME/.codex}/tmp/plans/`. Use a descriptive filename and resolve links from the saved location.

Start with the intended behavior. List remaining changes in dependency order and identify the affected files and entry points. Keep plans scoped to the current change. Refer to existing behavior only when needed to identify the integration point, dependency, or contract. Describe the concrete edit and confirmed decisions. Include sample code in implementation plans and ensure its interfaces, fields, and behavior have been verified and that it reflects confirmed decisions. Keep sample code focused on the verified core logic. Omit routine error handling and defensive checks unless they are part of the behavior being illustrated. Keep investigation notes and unresolved alternatives outside the plan. Include unit testing and acceptance steps only when explicitly requested.

## Self-review

Before saving, map each confirmed requirement to a planned change. Check that paths, symbols, signatures, and field names agree across steps and match the verified code samples.

[Superpowers writing-plans self-review](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md#self-review) is a supplementary reference. Follow the user's instructions and this skill wherever the reference conflicts with them.

After saving or revising the plan, reread the entire saved file before sharing it. For each item, ask what still needs to change. Remove reminders to leave things unchanged, descriptions of completed work, and unrelated future tasks. Keep only the context needed to locate or explain a required edit. Save any corrections and repeat this check until every item supports a remaining change.

Verify the local link resolves and include it in the reply. A plan request authorizes writing the plan. Follow the user's instructions for any subsequent implementation.
