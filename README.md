# Personal Codex skills

[Portable working preferences](PREFERENCES.md) contains the shared defaults for collaboration, engineering and research. Follow its skill links for task-specific guidance. Maintain reusable preferences and skills in this repository. Keep private or device-specific rules in local files.

| Skill | When to use it |
| --- | --- |
| [Create skill](skills/create-skill/SKILL.md) | Create or revise Codex skills with clear headings and grouped instructions. |
| [Edit resume](skills/edit-resume/SKILL.md) | Use qiaomu-campus-resume with my private resume files. |
| [Find open source issues](skills/find-oss-issues/SKILL.md) | Check external PR acceptance, issue ownership, duplicate work and current code. |
| [Implementation plan](skills/implementation-plan/SKILL.md) | Save a linked Markdown plan with ordered changes and verified samples of the core logic. |
| [Follow codebase patterns](skills/follow-codebase-patterns/SKILL.md) | Extend existing code using nearby conventions and verify the change with existing checks. |
| [Diagnose from evidence](skills/diagnose-from-evidence/SKILL.md) | Reconcile conflicting observations and choose a useful verification step. |
| [Open review](skills/open-review/SKILL.md) | Open the native Codex review panel for the intended changes. |
| [Responsive review](skills/responsive-review/SKILL.md) | Independently review a UI against its design at multiple widths. |
| [Install automatic review hooks](skills/prove-it-review/SKILL.md) | Set up and verify one independent review when any file reaches the change threshold. |
| [Install-review-hook alias](skills/install-review-hook/SKILL.md) | Use `$install-review-hook` to run the shared `$prove-it-review` setup and verification workflow. |
| [Check architecture diagrams](skills/check-architecture-diagrams/SKILL.md) | Trace a request and check call direction, ownership and consistency across diagrams. |
| [Sync memory to global](skills/sync-memory-to-global/SKILL.md) | Search recent chats and publish safe preferences and original skills. |

## Use on another device

For a one-time session, ask Codex to read the preferences and the relevant skill directly from this repository. For local reuse, try this prompt.

> Read the relevant guidance in https://github.com/bbb169/personal-skills/blob/main/PREFERENCES.md and follow its skill links. Use $skill-installer to install skills from this repository when local execution calls for it. Preserve local, device-specific rules.

Restart Codex after installing skills. GitHub remains the source for shared guidance. Installed skills are local copies and need to be refreshed when their published versions change.

## Example requests

- Use $implementation-plan to plan a fix for empty search results.
- Use $follow-codebase-patterns to implement the fix and test it.
- Use $diagnose-from-evidence to explain why the regression test passes while the service still fails.
- Use $find-oss-issues to find unclaimed retrieval bugs in Graphiti and MemPalace.
- Use $sync-memory-to-global to preview new portable preferences without publishing them.
- Use $sync-memory-to-global to extract reusable lessons and skills from recent chats and publish safe additions to bbb169/personal-skills.
