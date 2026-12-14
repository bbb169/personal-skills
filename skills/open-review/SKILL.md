---
name: open-review
description: Open the native Codex review panel for the current changes, a specific commit, or a branch comparison so the user can leave inline feedback.
---

# Open native review

Resolve the checkout and the comparison before opening the panel. Use the Codex app capability for opening a native review, such as `open_in_codex` with a `review` target where supported. Open it in the current chat.

- For changes from the current turn, choose the last-turn view when available. Choose staged or unstaged when the user asks for that scope.
- For a branch comparison, verify the base revision. For a single commit, use the native commit selector when available. A branch comparison is suitable when an existing checkout is already at the requested commit and its first parent is the base. Preserve the user's checkout and local edits.
- Verify the result the app returns. If the request is queued, report that status or bring the existing chat forward when the app supports it. If the panel cannot be opened from this environment, explain how to select the intended comparison in the app.

When this skill is invoked automatically after a code edit, open the panel at the end of the turn. Follow any explicit request to skip it.
