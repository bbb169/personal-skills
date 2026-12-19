# Shared search history

- [Repositories](repositories.csv) records canonical project names, observed dates, screening results and counts of unique issue keys. Search hit only means a project appeared in results without a repository screen. Example PR numbers identify recent fork merges sampled during screening. Verify current policy and outside contribution evidence before recommending work.
- [Issues](issues.csv) records public issue keys. Seen includes search results and duplicate checks. Only the [skip list](../skipped-issues.md) confirms an exclusion. A seen issue can be checked again.
- [Coverage](coverage.csv) records dated search and local test batches. Results are search counts before exclusions, not individual reviews. A blank count means no issue count applies. Selected candidates means review was partial.

The initial import uses available December 14–19, 2026 search caches, exclusion dates and run summaries. First and last dates reflect available observations, including cache file dates. Some runs retained totals without individual issue keys. The repository screen was recorded on December 19. The unresolved seed remains listed for rechecking. Historical coverage is incomplete.

## Sync after a search

1. Fetch the latest main branch before searching and again before publishing. Read all three indexes and the skip list. Resolve renames and use lowercase canonical keys. Keep newly discovered eligible projects in the [seed list](../references/repositories.txt).
2. Merge by repository or issue key, keeping the earliest and latest observed dates. Refresh screening fields from newer evidence. Recompute counts and derive skipped status from the skip list. Record pending work as seen. Never infer rejection or availability from an incomplete check.
3. Merge coverage by date, repository and activity. Consolidate repeated batches without counting duplicate results. Record actual coverage and preserve unfinished page ranges with generic labels. Retain older dates.
4. Publish only public identifiers, dates, aggregate counts, public screening evidence and generic statuses. Check the diff for private data. Keep raw responses, personal notes, unpublished findings, test artifacts and local paths off GitHub. Verify remote main after pushing. If blocked, queue the changes locally and disclose the gap.
