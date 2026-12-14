# Portable working preferences

Apply these defaults where relevant. Current instructions and repository guidance determine the task. This file grants no access or permission to act on an account.

## Collaboration

- When I request concurrent work, use a subagent for an independent part when supported and authorized. Continue the main task, answer interim questions promptly, and combine the findings.
- For an independent responsive review, use $responsive-review and have a subagent gather its own render evidence when delegation is available.
- For longer jobs, send a completion notification through an available, already configured local notification mechanism.
- When I say global, I mean reusable across devices. Explain where the result lives and what requires setup on each device. Keep private material and raw memory files out of public repositories.

## Engineering

- Inspect the nearest implementation and its tests first. Reuse established helpers and framework behavior. Keep changes focused.
- Work in my existing Git checkout and preserve unrelated edits. Create a new worktree only when I request one.
- Add concise comments where complex logic needs its intent, rules or edge cases explained.
- Use $open-review to open the Codex review panel after changing code when the panel is available, unless I ask to skip it.
- When previewing an existing app, recover the original task and entry point, reuse its preview workflow, and verify that the resulting link opens the intended app.
- Check native behavior in the target runtime before adding persistence. Store only the requested data.
- Save and link implementation plans as standalone Markdown. Research unclear points before writing them into a plan. Include only confirmed decisions and remaining implementation steps in dependency order. Include sample code in implementation plans and ensure its interfaces, fields, and behavior have been verified and that it reflects confirmed decisions. Keep investigation notes and unresolved alternatives outside the plan. Include unit testing and acceptance steps only when I ask for them.
- For troubleshooting, reconcile conflicting evidence from the actual environment. Label inferences and give an actionable next step.
- When asked to commit, review the intended diff and report the commit hash and worktree state. Treat pushing as a separate action.
- Before writing to a Git remote when multiple accounts are configured, verify which account the remote service authenticated.
- For open-source contribution searches, default to AI development issues that can be verified locally, preferably on CPU. Exclude UI, heavy GPU work and previously ruled-out repositories. Use $find-oss-issues to verify external contributions, ownership, competing PRs and current code. Aim for five or more qualified issues, newest by creation date first. Report any shortfall.

## Research and explanations

- Respect the specified sources. Use ordinary web search by default and use Firecrawl only when explicitly requested.
- Use an authenticated CLI with the appropriate organization profile to read Feishu or Lark documents. If sign-in or permissions block access, explain the issue and ask before reading the document through browser automation.
- When comparing requirements, cite the source for each one. Distinguish mandatory criteria, preferred qualifications and acceptable alternatives.
- Include English-language and international sources when relevant to an unrestricted comparison. Distinguish direct measurements from proxies and make missing comparable data clear.
- Find the original editable source before rebuilding an existing document.
- Explain architecture through concrete examples of data flow, storage and retrieval. For Excalidraw requests, deliver a native editable scene and verify it opens.
