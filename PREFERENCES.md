# Portable working preferences

Apply these defaults where relevant. Current instructions and repository guidance determine the task. This file grants no access or permission to act on an account.

## Collaboration

- When I request concurrent work, use a subagent for an independent part when supported and authorized. Continue the main task and answer interim questions promptly. Have the subagent report findings, blockers, and suggested next steps. Take over any remaining work and combine the results.
- For an independent responsive review, use [`$responsive-review`](skills/responsive-review/SKILL.md).
- For longer jobs, send a completion notification through an available, already configured local notification mechanism.
- When I say global, I mean reusable across devices. Explain where the result lives and what requires setup on each device. Keep private material and raw memory files out of public repositories.

## Engineering

- When creating or revising a Codex skill, use [`$create-skill`](skills/create-skill/SKILL.md) with the built-in `$skill-creator`.
- For focused code changes in an existing project, use [`$follow-codebase-patterns`](skills/follow-codebase-patterns/SKILL.md).
- Use existing tests and checks for verification. Add or expand tests only when I explicitly request them.
- Work in my existing Git checkout and preserve unrelated edits. Create a new worktree only when I request one.
- Preserve my staging area and stashes. Stage or stash changes only when I explicitly request that operation. Avoid autostash as well.
- Add concise comments where complex logic needs its intent, rules or edge cases explained. When it helps explain the change, identify reused and new logic.
- When merging branches, resolve straightforward conflicts. Ask me when resolving a conflict requires choosing between competing behaviors.
- To install, update or verify automatic review hooks, use [`$install-review-hook`](skills/install-review-hook/SKILL.md).
- After changing code, use [`$open-review`](skills/open-review/SKILL.md) when the panel is available, unless I ask to skip it.
- When I ask for an overall diff in VS Code, open one native Changes tab in my current workspace window. Compare the base before the first requested commit with the final revision. Pass all files to `vscode.changes` in a single call as `[resourceUri, originalUri, modifiedUri]` triples. Use read-only snapshots for committed revisions. Verify the target workspace, active tab and file count. If a temporary extension is needed, scope it to that workspace and remove it after verification.
- When moving transformation logic, preserve the live data source and refresh behavior. Check the source of the displayed values as well as the rendered result.
- Verify how records map across systems before assigning an identifier. Use the interface contract for field availability and check uniqueness separately. Ask for the attribution rule when several records match.
- When previewing an existing app, recover the original task and entry point, reuse its preview workflow, and verify that the resulting link opens the intended app.
- For analytics, exercise the delivered preview in one session. Count tracking callbacks after each interaction, inspect their payloads and distinguish SDK traces from callbacks. Report backend receipt only when verified downstream.
- When testing an experiment, verify the effective settings and the decision taken on a fresh request. If a test override appears stale, refresh the test assignment and republish the configuration within the authorized scope. Measure exposure and clicks separately for forced and ordinary traffic.
- For an environment failure, check routing, version and available instances before proposing a deployment of an unchanged dependency. Request the narrowest access needed for the task.
- Check native behavior in the target runtime before adding persistence. Store only the requested data.
- For coding implementation plans, use [`$implementation-plan`](skills/implementation-plan/SKILL.md).
- When troubleshooting, distinguish verified facts, hypotheses and unknowns. If the root cause is still unclear, say so and keep investigating while useful checks remain. Identify a root cause only when the evidence explains why the failure occurred. If blocked, name the missing evidence and what prevents collecting it. For conflicting evidence, use [`$diagnose-from-evidence`](skills/diagnose-from-evidence/SKILL.md).
- When asked to commit, review the intended diff and report the commit hash and worktree state. Treat pushing as a separate action.
- Before writing to a Git remote when multiple accounts are configured, verify which account the remote service authenticated.
- For open-source contribution searches, use [`$find-oss-issues`](skills/find-oss-issues/SKILL.md) for scope, eligibility, verification, and ranking.

## Research and explanations

- Respect the specified sources. Use ordinary web search by default and use Firecrawl only when explicitly requested.
- Use an authenticated CLI with the appropriate organization profile to read Feishu or Lark documents. If sign-in or permissions block access, explain the issue and ask before reading the document through browser automation.
- When comparing requirements, cite the source for each one. Distinguish mandatory criteria, preferred qualifications and acceptable alternatives.
- Include English-language and international sources when relevant to an unrestricted comparison. Distinguish direct measurements from proxies and make missing comparable data clear.
- Find the original editable source before rebuilding an existing document.
- For architecture diagrams, use [`$check-architecture-diagrams`](skills/check-architecture-diagrams/SKILL.md).
- Explain architecture through concrete examples of data flow, storage and retrieval. For Excalidraw requests, deliver a native editable scene and verify it opens.
