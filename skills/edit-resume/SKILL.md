---
name: edit-resume
description: Revise an engineering resume from a draft, PDF, or annotated feedback. Use for role-specific technology stacks, company descriptions, emphasis, and matching a one-page PDF to its editable draft.
---

# Edit an engineering resume

## Choose the starting version

Use the version the user selected. For the owner's latest resume, retrieve both files from the same revision of the [private resume repository](https://github.com/bbb169/jade-chou-resume). Prefer GitHub CLI in a private working directory outside the public skill checkout.

```sh
gh auth status --hostname github.com
gh repo clone bbb169/jade-chou-resume resume-source -- --depth 1 --branch main
```

Use a fresh destination for each session. Read the root PDF and matching Markdown draft. If `gh` is unavailable, use authenticated Git with the same repository. If access is denied, use files supplied by the user or request access. Keep personal files, previews and credentials out of the public skill repository.

1. Compare the pair with newer edits supplied by the user. A renamed download can have a later timestamp and identical bytes.
2. Compare the draft and rendered PDF before editing. Check the headline, location, dates, company lines and metrics. If the draft is from another role, recover the selected PDF in visual reading order. PDF patches can leave headings and partial sentences at the end of extracted text.
3. Map each annotation to its exact text and requested change. Carry accepted edits forward in one working draft, even when a later comment points to an older PDF.

## Apply the feedback

- For this resume, keep the company explanation short and inline. Use the approved wording, then the team, role and ordered stack. Keep dates aligned at the right. For example, **Acme**(maker of Atlas) — **Data Platform**  Engineer (Go / React / TS / MySQL).
- Preserve each role’s stack order and abbreviations. A frontend-first role might use React / TS / Go / MySQL. A contributor entry can use React / TS / Jest / Hooks. Only include technologies supported by the user or source.
- When asked for wording options, offer concise alternatives before applying the selected one. Verify new ranking claims against a dated source and keep the market and category precise.
- Use bold selectively for outcomes and technical terms. For example, “Used **Redis message debouncing** and coalescing, **fair queues**, and session-level locks.” Respect both emphasis and removal annotations. Preserve the distinction between owning a module and contributing to a team.
- Keep metric units, scope and baselines intact. Daily page views and daily users measure different things. Confirm changes to personal details, job dates or work authorization when the sources conflict.

## Check the combined result

1. Export from the updated draft using the existing layout where available. Keep the one-page format for this resume. Shorten crowded descriptions before reducing text size.
2. Reopen the exact delivery PDF. Inspect the rendered page for clipped dates, overlapping headings, awkward wraps and unintended emphasis. Check every annotated line together, including earlier edits.
3. Compare the visible text with the draft and check extracted reading order separately. Flag extraction issues. If editing a PDF directly, remove superseded text and check links and searchability.
4. Return the PDF and editable draft with a short account of changes and any unresolved differences. When asked to sync, verify the remote is the private resume repository and its visibility is still private. Commit both files together and verify the remote revision. If the remote has advanced, reconcile changes before pushing.
