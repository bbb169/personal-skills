# Personal Codex skills

[Portable working preferences](PREFERENCES.md) collects reusable guidance for collaboration, engineering and research. It is a curated public document. Local memory files stay on their original device.

| Skill | When to use it |
| --- | --- |
| [Find open source issues](skills/find-oss-issues/SKILL.md) | Check external PR acceptance, issue ownership, duplicate work and current code. |
| [Implementation plan](skills/implementation-plan/SKILL.md) | Save a linked Markdown plan with ordered changes and verified samples of the core logic. |
| [Follow codebase patterns](skills/follow-codebase-patterns/SKILL.md) | Extend existing code using nearby conventions and focused regression tests. |
| [Diagnose from evidence](skills/diagnose-from-evidence/SKILL.md) | Reconcile conflicting observations and choose a useful verification step. |
| [Open review](skills/open-review/SKILL.md) | Open the native Codex review panel for the intended changes. |
| [Responsive review](skills/responsive-review/SKILL.md) | Independently review a UI against its design at multiple widths. |
| [Sync memory to global](skills/sync-memory-to-global/SKILL.md) | Review portable preferences locally and publish only safe additions to GitHub. |

## Use on another device

For a one-time session, ask Codex to read the preferences and the relevant skill directly from this repository. For local reuse, try this prompt.

> Read https://github.com/bbb169/personal-skills/blob/main/PREFERENCES.md and remember the working preferences on this device. Use $skill-installer to install the skills listed in the README at https://github.com/bbb169/personal-skills. Preserve existing local edits.

Restart Codex after installing skills. GitHub updates do not automatically refresh local copies or memories.

## Example requests

- Use $implementation-plan to plan a fix for empty search results.
- Use $follow-codebase-patterns to implement the fix and test it.
- Use $diagnose-from-evidence to explain why the regression test passes while the service still fails.
- Use $find-oss-issues to find unclaimed retrieval bugs in Graphiti and MemPalace.
- Use $sync-memory-to-global to preview new portable preferences without publishing them.
- Use $sync-memory-to-global to publish safe preferences to bbb169/personal-skills.
