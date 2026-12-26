# Shared search history

- [Repositories](repositories.csv) records canonical project names, observed dates, screening results and counts of unique issue keys. Search hit only means a project appeared in results without a repository screen. Example PR numbers identify recent fork merges sampled during screening. Verify current policy and outside contribution evidence before recommending work.
- [Issues](issues.csv) records public issue keys. Seen includes search results and duplicate checks. Only the [skip list](../skipped-issues.md) confirms an exclusion. A seen issue can be checked again.
- [Coverage](coverage.csv) records dated search and local test batches. Results are search counts before exclusions, not individual reviews. A blank count means no issue count applies. Selected candidates means review was partial.

The initial import uses available December 14–19, 2026 search caches, exclusion dates and run summaries. First and last dates reflect available observations, including cache file dates. Some runs retained totals without individual issue keys. The repository screen was recorded on December 19. The unresolved seed remains listed for rechecking. Historical coverage is incomplete.

## Filter a batch

From the skill directory, run:

```sh
echo '["owner/repo", "owner/repo#42"]' | python3 scripts/filter_candidates.py
```

The [filter](../scripts/filter_candidates.py) returns canonical `eligible` keys and `excluded` counts. It resolves each distinct input repository through GitHub and reads the latest repository screens and skip list from main. Archived repositories and confirmed skips are excluded. Seen issues, old star counts and unconfirmed merges remain eligible for review. Use `--revisit` to bypass exclusions while still deduplicating.

For offline use or repeated batches, pass `--snapshot PATH` pointing to a refreshed skill directory. This uses local public records and known aliases only. Report stale data or unresolved renames.

Keep these optional files under `~/.local/state/find-oss-issues/` or a private `--state-dir` outside the checkout:

- `excluded.txt` — one ruled-out repository or issue key per line.
- `presented.txt` — previously delivered issues. Pipe the final JSON array of issue keys through the filter with `--record-presented` to append new entries locally. Import earlier recommendations only from confirmed delivery records.
- `aliases.txt` — one space-separated `old/repo new/repo` pair per line. Include historical names absent from incoming batches so prior exclusions follow renames.

## Sync after a search

1. Refresh main before publishing. Merge the three indexes and skip list using lowercase canonical keys. Keep newly discovered eligible projects in the [seed list](../references/repositories.txt).
2. Merge by repository or issue key, keeping the earliest and latest observed dates. Refresh screening fields from newer evidence. Recompute counts and derive skipped status from the skip list. Record pending work as seen. Never infer rejection or availability from an incomplete check.
3. Merge coverage by date, repository and activity. Consolidate repeated batches without counting duplicate results. Record actual coverage and preserve unfinished page ranges with generic labels. Retain older dates.
4. Publish only public identifiers, dates, aggregate counts, public screening evidence and generic statuses. Check the diff for private data. Keep raw responses, personal notes, unpublished findings, test artifacts and local paths off GitHub. Verify remote main after pushing. If blocked, queue the changes locally and disclose the gap.
