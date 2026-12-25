---
name: open-review
description: Open the native Codex review panel for the current changes, a specific commit, or a branch comparison so the user can leave inline feedback.
---

# Open native review

## 1. Check the chat's project first

Resolve the intended checkout with `git -C <checkout> rev-parse --show-toplevel`. Compare that root with the current chat's working directory and project membership using `list_threads` and `list_projects`. Match the host and absolute checkout path. Passing a path to Review alone can still leave a projectless chat showing “Create a Git repository”.

If the chat is projectless and its working directory is outside the intended repository, resolve that mismatch before opening Review.

1. Reuse the matching local Git project. If absent, open the existing checkout with `codex app "<root>"` where available. Confirm the project appears with the correct root and Git status. Never initialize a surrounding folder just to enable Review.
2. When authorized, attach the current chat to that project with `move_thread_to_project`. Registering the checkout alone leaves the chat unassigned. Preserve an existing project assignment unless the user requests a move.
3. Read back the thread's project ID and match it to the verified project. The working directory may update later. If attachment is unavailable, explain how to move the chat into the matching project in the sidebar.

## 2. Select the requested comparison

- **Current turn** — Use `last-turn` for edits made this turn. Use `staged` or `unstaged` only when requested.
- **Single commit** — Use the native Commit selector when available. If the checkout's HEAD is the requested commit, use `branch` with its verified first parent as `baseBranch`. Otherwise use a matching existing checkout or explain how to select the commit. Preserve local edits.
- **Branch** — Verify the base revision and inspect `git diff --stat <base>...HEAD` for the expected files. Keep the same comparison when retrying a review.

## 3. Open and verify

Use `open_in_codex` in the current chat with placement `right`, target type `review`, the absolute checkout path and the selected view. For automatic review, open once near the end of a code-changing turn. Skip read-only turns, unrelated document edits and explicit requests to skip review.

If the result is `queued`, bring the chat forward with `navigate_to_codex_page`. When the app returns the thread ID, link to `codex://threads/<threadId>?view=review`. Report whether the expected files were visible or only the request was confirmed.

If the panel shows “Git is unavailable” or “Create a Git repository”, recheck project membership before retrying. Changing the diff scope cannot repair a missing project association. Keep the review interactive unless the user requests another format.
