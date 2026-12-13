---
name: find-oss-issues
description: Find available GitHub issues for external contributions, verify whether repositories merge outside PRs, or recheck a shortlist for competing work. Use for open-source contribution research and issue selection.
---

# Find open-source issues

Keep discovery read-only. Do not claim an issue, comment, publish code or submit a PR without explicit authorization. For a repository-only question, stop after verifying the repository.

## Choose the scope

Follow the user's latest scope. By default exclude frontend and UI engineering, including viewer performance work. Prioritize narrow, meaningful changes in backend systems, infrastructure, agents, memory and retrieval, LLM evaluation, Python or TypeScript SDK internals, observability, data pipelines, concurrency, reliability and CLI tooling. Separate documentation opportunities from coding recommendations.

When no repositories are specified, useful starting points include MemPalace/mempalace, getzep/graphiti, mem0ai/mem0, MemTensor/MemOS, harbor-framework/harbor, UKGovernmentBEIS/inspect_ai, comet-ml/opik and promptfoo/promptfoo. Recheck status and policies each time. Use ordinary web search and GitHub APIs or CLI. Use Firecrawl only on explicit request.

## Verify acceptance before investigating issues

1. Resolve the canonical repository, archive status, default branch and actual contribution target. Read current CONTRIBUTING, relevant AGENTS instructions, PR templates and enforced workflows. Record restrictions including required issue labels, approval before coding, CLA, AI-use or authorship rules, PR limits and deadlines. Exclude archived projects and those declining outside PRs.
2. Search GitHub for `repo:OWNER/REPO is:pr is:merged sort:updated-desc`. Prefer recent human code fixes comparable to the proposed work. Inspect the individual PR via `GET /repos/OWNER/REPO/pulls/NUMBER`. Confirm merged_at, base repository, head.repo.fork, different head owner, author_association and who merged it. Skip bots, internal branches and self-merges as proof. If a fork was deleted, find another example.
3. Link both policy and qualifying merge with date. A CONTRIBUTOR badge alone proves little. A separate fork is evidence of outside participation, not proof of employment status. If proof is missing, report acceptance as unverified. Past merges cannot override a newer restriction.

## Verify each candidate

- Start with `repo:OWNER/REPO is:issue is:open no:assignee` plus any required labels. Check recent and older issues. Paginate and report actual scope. Search limits or failed requests mean incomplete coverage.
- Read the full issue, comments and timeline. Exclude assigned, rejected, deferred, intentional or claimed work. Look for tested local patches, fork drafts and offers to implement in the issue body even when the comment count is zero. Flag ambiguous ownership separately.
- Search all PR states including drafts, merged and closed. Search the issue number, tracking ID, symptoms, function names and alternative descriptions separately. Check cross-references and actual changes. A missing linked PR, an unrelated numeric hit or an automatic stale closure does not settle overlap. Exclude substantive duplicates even if closed unmerged, unless the user relaxes this rule.
- Check current upstream code, neighboring tests and recent commits on the contribution branch. Compare the reported release with current behavior. Link line ranges pinned to a commit. Distinguish source evidence from a reproduced failure. Skip already fixed cases, major redesigns and work awaiting required approval.
- Recheck status and competition before recommending. Never infer a maintainer endorsement from silence or a bot label alone.

## Report

Lead with verified available issues ranked by technical value, scope, testability and evidence of maintainer interest. Include links, a concrete failure example, likely fix boundary, regression test idea and remaining uncertainty. Keep conditional leads separate. If none qualify, say so and give the strongest exclusion reasons with evidence. Avoid invented acceptance percentages or claims of exhaustive coverage.
