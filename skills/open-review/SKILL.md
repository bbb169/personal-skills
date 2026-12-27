---
name: open-review
description: Open the native Codex review panel for the current changes, a specific commit, or a branch comparison so the user can leave inline feedback.
---

# Open native review

For automatic review, run this workflow once near the end of a code-changing turn. Skip automatic review for read-only work, unrelated document edits or an explicit request to skip it.

## 1. Identify the checkout and comparison

1. Resolve the checkout with `git -C <checkout> rev-parse --show-toplevel`. Use the returned root for all Git checks. If a saved path is missing, locate the existing checkout. Never initialize a surrounding folder to enable Review.
2. Select the requested comparison and record the files you expect to see. Preserve local edits.
   - **Current turn** — Use `last-turn` for this turn's edits. For a requested staged or unstaged review, check `git diff --cached --stat` or `git diff --stat` respectively.
   - **Full review** — Inspect `git status --short` and `git diff --stat HEAD`. Use the matching staged or unstaged view. If both contain changes, use the combined snapshot in step 2. Check untracked files separately because Git omits them from the diff.
   - **Single commit** — Use the native Commit selector when available. If the requested commit is HEAD, use `branch` with its verified first parent as `baseBranch`. Otherwise find a matching checkout or explain how to select the commit.
   - **Branch** — Verify the base revision and run `git diff --stat <base>...HEAD`. Use `branch` with that base.

## 2. Choose the review path

Use `list_threads` to check the current chat's host and working directory. If a single view covers the request and Git resolves that directory to the intended checkout, open it directly in step 3. Otherwise attach a linked worktree on the same host. A projectless chat can review an attached worktree without registering a project or moving the chat.

### Attach a linked worktree for an outside chat or a combined diff

1. Run `git -C <root> worktree list`. Reuse this chat's review worktree at the intended revision if its previous snapshot is intact. Otherwise create one at a fresh absolute path with `git -C <root> worktree add --detach <review> <revision>`. Use the source HEAD for pending edits.
2. For a full review, copy the pending changes into the clean worktree and select `unstaged`. Keep the patch outside both checkouts.

   ```sh
   git -C <root> diff --binary --output=<patch> HEAD
   git -C <review> apply <patch>
   ```

   For a refresh, apply only the difference from the verified snapshot. Preserve independent edits. For narrower reviews, copy only the requested changes and label the snapshot view. For branch or commit reviews, use the selected revision and comparison directly.
3. For snapshots, compare the worktree diff with the source patch byte for byte. For committed changes, verify the revision and base. Account for requested new files separately. Call `attach_worktree` with the absolute worktree path. If pending, poll `get_worktree_creation_status` with the operation ID until attached.

## 3. Open Review and verify the files

1. Call `open_in_codex` in the current chat with placement `right`, target type `review`, the chosen absolute path and view. For an attached snapshot, pass the **worktree path**.
2. If queued, call `navigate_to_codex_page` with the returned thread ID. Link to `codex://threads/<threadId>?view=review`. Confirm file visibility from the panel or user feedback. Otherwise report only what was verified.
3. If the panel is empty or shows a Git error, check the diff at the exact path passed to Review. Attach the verified worktree from step 2 and reopen after correcting the path, snapshot or attachment. Never initialize Git in the chat folder. If still blocked, explain the failure and provide the diff separately.
