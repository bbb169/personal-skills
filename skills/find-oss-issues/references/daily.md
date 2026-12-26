# Daily agent bug hunt and OSS search

Use the parent skill for acceptance, six-month issue coverage, verification, request pacing and reporting. Focus on tool use, memory, planning, orchestration, trajectory logging and agent evaluation. Exclude UI, documentation-only changes and GPU-dependent validation.

## Start broad and expand

- Resume private checkpoints and combine [repository seeds](repositories.txt) with prior discoveries. Run the [candidate filter](../scripts/filter_candidates.py) on repository and issue batches using a shared [fresh snapshot](../history/README.md#filter-a-batch). Check eligible projects for canonical names, archive status, at least 500 stars and recent outside merges before investigating issues.
- Discover additional projects every run. Vary GitHub searches across the focus areas, descriptions and topics. Prioritize relevant evaluation projects with active outside participation. Recheck low-yield projects for changes while giving fresh and previously missed projects priority.
- Keep expanding in the same run when batches yield too few verified opportunities. Stop when the shortlist is met, varied searches produce no distinct eligible projects, or a genuine blocker prevents further progress. Avoid arbitrary time cutoffs.
- Record public screening and coverage in the shared indexes. Keep detailed test evidence and pending checks private. Resume unfinished pages before repeating completed work.

## Run two independent workers concurrently

Use exactly two subagents with separate local folders and a shared quota-aware GitHub queue. Each saves private evidence and remaining checks after every candidate. If one stops, finish the other worker's search. Respect safety stops and never automatically retry them. Interrupted checks remain pending.

1. **New functional bugs.** Use [ubench-bug-hunter](https://github.com/uditgoenka/ubench/tree/main/skills/ubench-bug-hunter) only for ordinary correctness tests of documented agent APIs. Rotate across multiple eligible projects. Reproduce on current upstream using synthetic inputs, mocks and local CPU tests. Exclude security testing, vulnerability research and live service probing. Search issues, comments and PRs across all dates and states by symbol, symptom, alternate wording and root cause. Exclude previously reported defects.
2. **Open contribution opportunities.** Search eligible projects in batches across the full rolling six calendar months before narrowing to individual candidates. Apply every acceptance and candidate check in the parent skill, including reporter offers, timelines, all-state PR overlap and current source and tests.

## Consolidate

Report only new verified results in two sections with evidence, links, caveats and a recommended first pick if available. Say when none qualify. Count distinct repositories screened, searched for issues and tested locally separately. Identify fresh discoveries, missed projects and blockers. Keep incomplete checks private and resumable.

Do not post issues, comments or PRs or modify target projects. The coordinator alone syncs the shared history, eligible seeds and confirmed exclusions to the public skill repository following the parent skill. Keep all other run data private.
