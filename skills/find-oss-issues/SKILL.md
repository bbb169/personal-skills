---
name: find-oss-issues
description: Find available GitHub issues for external contributions, verify whether repositories merge outside PRs, or recheck a shortlist for competing work. Use for contribution research, issue selection and daily agent bug hunts.
---

# Find open-source issues

Keep discovery read-only. Do not claim an issue, comment, publish code or submit a PR without explicit authorization.

For the daily agent bug hunt and OSS search, read [Daily workflow](references/daily.md) before starting. Apply the checks below to both workers where relevant.

## Choose the scope

Follow the user's latest scope. Default to direct AI development work in agents, memory, retrieval, RAG, evaluation, model training, inference and data processing. For SDKs, backend or infrastructure, identify the specific model or agent behavior affected. Exclude frontend and UI work, including performance, and keep documentation separate.

Prefer issues that can be meaningfully reproduced and verified locally.

## Prepare the search

### Filter previously reviewed candidates

Before fetching details, pipe a JSON array of repository or issue keys through [scripts/filter_candidates.py](scripts/filter_candidates.py). Use `--revisit` only for explicitly requested rechecks. See [history](history/README.md) for private exclusions and renames.

### Pace GitHub requests

- Share one request queue across workers. Process small batches, spacing calls according to each resource's `X-RateLimit-Remaining` and `X-RateLimit-Reset`. Reuse results within a run and reserve requests for final verification.
- Checkpoint the query, page and remaining checks after each batch and on throttling. Honor `Retry-After`, wait for reset when quota is exhausted, and back off exponentially on repeated secondary limits. Resume at the first unfinished check without restarting the search.

## Verify repository eligibility

### Check repository status and stars

1. Resolve the canonical repository, default branch and contribution target.
2. Exclude archived projects and those declining outside PRs.
3. Check current `stargazers_count` before investigating issues. Skip repositories below 500 stars for this run. Leave missing counts unverified.

Recheck stars on future searches. Never blacklist issues for low stars alone.

### Verify external contribution acceptance

1. Search `repo:OWNER/REPO is:pr is:merged sort:updated-desc` for recent human code fixes comparable to the proposed work.
2. Inspect `GET /repos/OWNER/REPO/pulls/NUMBER`. Verify `merged_at`, base repository, `head.repo.fork`, different head owner, `author_association` and who merged it.
3. Exclude bots, internal branches and self-merges as proof. Replace examples with deleted forks.
4. Link a qualifying merge with its date or report acceptance as unverified.

A CONTRIBUTOR badge alone proves little. A separate fork supports outside participation without establishing employment status. Newer restrictions on outside PRs override past merges.

For repository-only questions, stop here.

## Discover contribution opportunities

### For broad searches, rank and expand the repository pool

Rank projects by direct relevance, recent outside fixes and stars. Compare outside merge counts, shares and distinct contributors over comparable periods. State sample sizes and flag uncertain affiliations.

Keep searching until at least five distinct open issues pass all checks, including the final availability recheck.

### For existing issues, search the full six-month window

1. Subtract six calendar months from today, clamping to the target month's last valid day.
2. Search `repo:OWNER/REPO is:issue is:open no:assignee created:>=YYYY-MM-DD sort:created-desc` using that inclusive cutoff. Treat `-linked:pr` as a discovery shortcut only.
3. Paginate the entire window even when early results suffice. Split into non-overlapping date ranges to avoid GitHub's result cap. Report actual coverage and gaps from limits or failures.

Order by creation date. Bot bumps, contributor comments and our own outreach can change `updated_at` without renewing maintainer interest.

### For independently discovered bugs, check prior reports

Before presenting or handing off a bug as new, search the upstream repository for existing issues across all dates and states, including closed and assigned issues. Do this even on a discovery-only pass. Search separately by affected symbol, symptoms, and alternative wording. Read likely matches and compare the failing behavior and root cause. A different reproducer can describe the same bug.

Exclude confirmed matches from new findings and record them in the skip list. If verification is incomplete, keep the finding pending. When the user asks for existing issues to contribute to, apply the usual availability checks below.

## Verify each candidate

### Exclude test-only work

Check the requested changes for each available issue or slot. Skip work confined to test files, including fixtures, mocks, snapshots and test helpers. Keep fixes that change production code alongside regression tests. If the scope is unclear, verify which files need changes before shortlisting.

### Check ownership and availability

Read the full issue, comments and timeline. Exclude issues unless a repository maintainer or reviewer has commented on the issue or explicitly accepted it. Exclude assigned, rejected, deferred, intentional or claimed work. Look for tested local patches, fork drafts and offers to implement in the issue body even when the comment count is zero. Check other repositories mentioned in the thread for the actual implementation and competing work. Exclude reporter offers to implement, even conditional ones. Keep ambiguous ownership out of the verified list.

### Check competing PRs

Search all PR states including drafts, merged and closed. Search the issue number, tracking ID, symptoms, function names and alternative descriptions separately. Check cross-references and actual changes. A missing linked PR, an unrelated numeric hit or an automatic stale closure does not settle overlap. Exclude substantive duplicates even if closed unmerged, unless the user relaxes this rule.

### Verify current upstream behavior

Check current upstream code, neighboring tests and recent commits on the contribution branch. Compare the reported release with current behavior. Link line ranges pinned to a commit. Distinguish source evidence from a reproduced failure. Skip already fixed cases and major redesigns.

### For feature requests, check existing solutions

If tests explicitly reject a behavior, treat changing it as a feature proposal. Check release notes, public APIs, equivalent helpers and underlying libraries for existing solutions under other names. Identify what a contribution adds beyond composing existing functions. Distinguish a missing public option from a missing algorithm. State which layer a local experiment actually verified.

### When scope is uncertain, identify the maintainer question

Separate repository acceptance from interest in this change. Never infer endorsement from silence or bot labels. Identify active reviewers from recent related reviews and suggest one concrete question. Only post with authorization and preserve user-edited comments.

## Report results

List verified issues newest first, showing creation date, issue link, AI impact, a concrete failure or use case, likely code change, local test strategy and remaining uncertainty. Select candidates by scope, technical value and maintainer interest. Separate conditional leads and pending maintainer replies. When only asked to sort an existing list, preserve its membership.

If none qualify, say so and give the strongest exclusion reasons with evidence. Distinguish observed PR competition from speculation about automation. Avoid invented acceptance percentages or claims of exhaustive coverage.

## Save search progress

### Sync public records

Follow the [history instructions](history/README.md) to sync repositories, issues, coverage and confirmed exclusions to main after each search. Include only the public issue key, date and publicly supported generic reason in `skipped-issues.md`. Merge concurrent additions by key and verify published rows. If blocked, queue updates privately and disclose the gap.

### Keep private records local

Keep private exclusions, personal information, notes and checkpoints local. Separate pending replies and incomplete checks from confirmed skips. Record delivered issue keys with `--record-presented` after the final recheck.

## Recheck before delivery

- [ ] Repositories meet the star threshold and accept external contributions.
- [ ] Previously excluded or presented candidates appear only on explicit rechecks.
- [ ] Issues are still open, unclaimed and free of competing PRs.
- [ ] Each recommended issue or slot requires a change outside the test suite.
- [ ] Changes are still needed upstream and can be verified locally.
- [ ] For broad searches, at least five distinct issues pass all checks.
