---
name: find-oss-issues
description: Find available GitHub issues for external contributions, verify whether repositories merge outside PRs, or recheck a shortlist for competing work. Use for contribution research, issue selection and daily agent bug hunts.
---

# Find open-source issues

Keep discovery read-only. Do not claim an issue, comment, publish code or submit a PR without explicit authorization. For a repository-only question, stop after verifying the repository.

For the daily agent bug hunt and OSS search, read [Daily workflow](references/daily.md) before starting. Apply the checks below to both workers where relevant.

## Choose the scope

Require at least 500 GitHub stars. Before investigating issues, check the current `stargazers_count` of the canonical repository and skip repositories below 500. If the count is unavailable, leave the repository unverified. Recheck on future searches because star counts change. Do not permanently blacklist individual issues solely for this reason.

Follow the user's latest scope. Default to direct AI development work in agents, memory, retrieval, RAG, evaluation, model training, inference and data processing. For SDKs, backend or infrastructure, identify the specific model or agent behavior affected. Exclude frontend and UI work, including performance, and keep documentation separate.

Continue from prior exclusions. Skip repositories already ruled out and issues already presented unless the user asks to revisit them. For broad searches, rank projects by direct relevance, recent outside fixes and stars. Compare the count and share of outside merges and distinct contributors over comparable periods. State the sample size and flag uncertain affiliations. When a batch yields too few verified options, keep discovering fresh relevant repositories in the same run. Apply exclusions first. Use ordinary web search and GitHub APIs or CLI. Use Firecrawl only on explicit request.

Prefer CPU regression tests with tiny local datasets, synthetic tensors or mocked model responses. Exclude changes whose meaningful verification requires substantial GPU compute, multiple GPUs, special hardware or unavailable services. Check whether mocks exercise the actual failure. A CPU smoke test alone cannot validate GPU-specific behavior.

## Reuse prior work and pace GitHub requests

- Read the [shared search history](history/README.md) and latest [public skip list](https://github.com/bbb169/personal-skills/blob/main/skills/find-oss-issues/skipped-issues.md) first, then combine it with private skips across chats and projects. Before fetching issue details, resolve repository renames, deduplicate by lowercase `owner/repo#number`, and filter out saved skips unless explicitly revisiting them.
- After each search, sync public repository, issue and coverage records using the history instructions. Also sync confirmed public exclusions to `skipped-issues.md` on the shared repository's main branch. Merge concurrent additions by key and verify the published rows. Include only the public issue key, date recorded and a generic reason supported by public evidence. If publication is unavailable, save additions privately and report the pending sync.
- Keep private exclusions, personal information, notes and checkpoints local. Track pending maintainer replies and incomplete checks separately from confirmed skips.
- Share one request queue across workers. Process small batches, spacing calls according to each resource's `X-RateLimit-Remaining` and `X-RateLimit-Reset`. Reuse results within a run and reserve requests for final verification.
- Checkpoint the query, page and remaining checks after each batch and on throttling. Honor `Retry-After`, wait for reset when quota is exhausted, and back off exponentially on repeated secondary limits. Resume at the first unfinished check without restarting the search.

## Screen independently discovered bugs

Before presenting or handing off a bug as new, search the upstream repository for existing issues across all dates and states, including closed and assigned issues. Do this even on a discovery-only pass. Search separately by affected symbol, symptoms, and alternative wording. Read likely matches and compare the failing behavior and root cause. A different reproducer can describe the same bug.

Exclude confirmed matches from new findings and record them in the skip list. If verification is incomplete, keep the finding pending. When the user asks for existing issues to contribute to, apply the usual availability checks below.

## Search the full six-month window

Start with all issues created in the last six calendar months, inclusive. Compute the cutoff from today's date on each run, clamping to the last valid day of the target month. Use `created:>=YYYY-MM-DD sort:created-desc` with that cutoff. Use creation time for ordering only within the window. Cover the entire window even when the first page contains enough recent issues. Split large searches into non-overlapping date ranges if needed to avoid GitHub's result cap.

For a broad shortlist aim for at least five verified options. Widen the repository pool when needed. Return fewer when necessary and explain the shortfall. Never fill slots with claimed work or unrelated tasks.

A bot bump, recent contributor comment or our own outreach can change `updated_at` without renewing maintainer interest. Keep the original creation date visible.

## Verify acceptance before investigating issues

1. Resolve the canonical repository, archive status, default branch and actual contribution target. Read current CONTRIBUTING, relevant AGENTS instructions, PR templates and enforced workflows. Record restrictions including required issue labels, approval before coding, CLA, AI-use or authorship rules, PR limits and deadlines. Exclude archived projects and those declining outside PRs.
2. Search GitHub for `repo:OWNER/REPO is:pr is:merged sort:updated-desc`. Prefer recent human code fixes comparable to the proposed work. Inspect the individual PR via `GET /repos/OWNER/REPO/pulls/NUMBER`. Confirm merged_at, base repository, head.repo.fork, different head owner, author_association and who merged it. Skip bots, internal branches and self-merges as proof. If a fork was deleted, find another example.
3. Link both policy and qualifying merge with date. A CONTRIBUTOR badge alone proves little. A separate fork is evidence of outside participation, not proof of employment status. If proof is missing, report acceptance as unverified. Past merges cannot override a newer restriction.

## Verify each candidate

- Start with `repo:OWNER/REPO is:issue is:open no:assignee` plus any required labels. Apply the full six-month window above. Treat `-linked:pr` as a discovery shortcut only. Paginate and report actual scope. Search limits or failed requests mean incomplete coverage.
- Read the full issue, comments and timeline. Exclude assigned, rejected, deferred, intentional or claimed work. Look for tested local patches, fork drafts and offers to implement in the issue body even when the comment count is zero. Check other repositories mentioned in the thread for the actual implementation and competing work. Exclude reporter offers to implement, even conditional ones. Keep ambiguous ownership out of the verified list.
- Search all PR states including drafts, merged and closed. Search the issue number, tracking ID, symptoms, function names and alternative descriptions separately. Check cross-references and actual changes. A missing linked PR, an unrelated numeric hit or an automatic stale closure does not settle overlap. Exclude substantive duplicates even if closed unmerged, unless the user relaxes this rule.
- Check current upstream code, neighboring tests and recent commits on the contribution branch. Compare the reported release with current behavior. Link line ranges pinned to a commit. Distinguish source evidence from a reproduced failure. Skip already fixed cases, major redesigns and work awaiting required approval.
- For feature requests, check release notes, public APIs, equivalent helpers and underlying libraries for existing solutions under other names. Identify what a contribution adds beyond composing existing functions. Distinguish a missing public option from a missing algorithm. State which layer a local experiment actually verified.
- If tests explicitly reject a behavior, treat changing it as a feature proposal. Separate repository acceptance from interest in this specific change. When scope is uncertain, identify active reviewers from recent related reviews and suggest one concrete question. Only post with authorization and preserve user-edited comments.
- Recheck status and competition before recommending. Never infer a maintainer endorsement from silence or a bot label alone.

## Report

List verified issues newest first, showing creation date, issue link, AI impact, a concrete failure or use case, likely code change, local test strategy and remaining uncertainty. Select candidates by scope, technical value and maintainer interest. Separate conditional leads and pending maintainer replies. When only asked to sort an existing list, preserve its membership.

If none qualify, say so and give the strongest exclusion reasons with evidence. Distinguish observed PR competition from speculation about automation. Avoid invented acceptance percentages or claims of exhaustive coverage.
