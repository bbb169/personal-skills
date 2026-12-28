---
name: install-review-hook
description: Use when explicitly asked to install, update, or verify automatic Codex review hooks. Delegates to prove-it-review.
---

# Install automatic review hooks

Follow [prove-it-review](../prove-it-review/SKILL.md) for the requested operation. If the sibling skill is missing, use the [published package](https://github.com/bbb169/personal-skills/tree/main/skills/prove-it-review) and read its SKILL.md. Keep its scripts, instructions, and tests together at one revision.

For verification alone, keep the installation unchanged. For installation or updates, preserve local configuration and existing hook registrations. Report what was verified and any remaining trust or setup steps.

## Shared files

Use the [hook entry point](../prove-it-review/scripts/hook.cjs), [write attribution module](../prove-it-review/scripts/ownership.cjs), and [review instructions](../prove-it-review/instructions.txt) together. For a new installation, start with the [configuration example](../prove-it-review/config.example.json). Run the [synthetic checks](../prove-it-review/tests/check.py) as described in the shared skill.
