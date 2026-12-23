# hadi-skills

Personal skills for Claude Code and Codex. Each skill lives in its own folder and can be installed independently.

## Skills

| Skill | Description |
| :---- | :---------- |
| [`/hadi-skills:repo-explainer`](skills/repo-explainer/SKILL.md) | Build an interactive one-page map of how a repo works, with step-by-step journeys and a check that flags when it goes stale. |
| [`/hadi-skills:explaining-as-you-build`](skills/explaining-as-you-build/SKILL.md) | Explain a framework mechanism from a real use site in your own code, using languages you already know. |
| [`/hadi-skills:check-egypt-traffic-fines`](skills/check-egypt-traffic-fines/SKILL.md) | Look up a vehicle's traffic violations (مخالفات المرور) on ppo.gov.eg. You type your own ID, and it never pays. Needs Claude in Chrome. |
| [`/hadi-skills:pre-pr-walkthrough`](skills/pre-pr-walkthrough/SKILL.md) | Explain a change before opening a PR, with a concrete before-and-after example and the evidence behind it. |
| [`/hadi-skills:address-pr-comments`](skills/address-pr-comments/SKILL.md) | Check each reviewer request against the current code, fix valid issues and account for every thread. |
| [`/hadi-skills:review-pull-request`](skills/review-pull-request/SKILL.md) | Review a diff or PR stack for concrete regressions, downstream impact, test gaps and merge blockers. |
| [`/hadi-skills:write-engineering-ticket`](skills/write-engineering-ticket/SKILL.md) | Turn an observation into a ticket with scope, evidence and testable acceptance criteria. |
| [`/hadi-skills:investigate-production-error`](skills/investigate-production-error/SKILL.md) | Build an incident timeline, match it to deployed code and identify a fix or the next decisive check. |
| [`/hadi-skills:harness-engineering-advisor`](skills/harness-engineering-advisor/SKILL.md) | Find gaps between local checks and CI, then propose a reliable verification loop for coding agents. |
| [`/hadi-skills:design-test-strategy`](skills/design-test-strategy/SKILL.md) | Map each failure mode to a test, its real dependencies and an assertion that would catch the regression. |
| [`/hadi-skills:concise`](skills/concise/SKILL.md) | Keep one reply or the current conversation brief while preserving evidence, risks and pending decisions. |
| [`/hadi-skills:year-in-review`](skills/year-in-review/SKILL.md) | Turn your connected accounts into a Wrapped-style story with image cards drawn from your own numbers. You choose which sources to leave out. Needs a Chrome-based browser. |

## Engineering workflows

Use the examples below with the Claude Code plugin. For a standalone Claude Code install, drop the `hadi-skills:` prefix. In Codex, use `$skill-name` in place of `/hadi-skills:skill-name` and keep the rest of the prompt.

These workflows can work from local files or pasted evidence. Connected tools let them check live state and carry out actions you request. A draft or analysis request stays read-only on external services.

- `/hadi-skills:pre-pr-walkthrough Walk me through the checkout retry fix against main. Stop before opening a PR.`
- `/hadi-skills:address-pr-comments Triage the comments on PR #42 and draft replies. Leave the code and threads untouched.`
- `/hadi-skills:review-pull-request Review PRs #41 and #42 as a stack. Check whether older clients still work. Report only.`
- `/hadi-skills:write-engineering-ticket Draft a bug ticket from these retry logs. Keep the cause tentative and include a regression test.`
- `/hadi-skills:investigate-production-error Investigate this alert using the pasted logs and deployment notes. What do we know and what should we check next?`
- `/hadi-skills:harness-engineering-advisor Audit our local and CI checks. Show where a failed test could pass unnoticed and prioritize fixes.`
- `/hadi-skills:design-test-strategy Plan tests for concurrent seat reservations. Which cases need the real database, and which can run in isolation?`
- `/hadi-skills:concise For this reply only, summarize the release checks for the team in two sentences. Include anything blocking deployment.`

To keep replies brief for the rest of the conversation, invoke `/hadi-skills:concise` or `$concise` on its own. Ask to turn off concise mode to return to normal replies.

## Install

### Install individual skills in a project

```bash
# Run from the project where you want the skills. Choose from the list.
npx skills add ahmedmelhady7/skills -a codex
npx skills add ahmedmelhady7/skills -a claude-code

# Or add one skill for both agents
npx skills add ahmedmelhady7/skills --skill pre-pr-walkthrough -a claude-code codex
```

Start a new session in the project. Try `$pre-pr-walkthrough Explain my current diff` in Codex or `/pre-pr-walkthrough Explain my current diff` in Claude Code. If you already installed a skill with the same name, check which copy your agent selects.

### As a Claude Code plugin

```
/plugin marketplace add ahmedmelhady7/skills
/plugin install hadi-skills@skills
```

### Try the Claude Code plugin from a local clone

```bash
claude --plugin-dir /path/to/skills
```

## Adding a skill

Create `skills/<skill-name>/SKILL.md` with `name` and `description` frontmatter. Keep each workflow self-contained and describe when it should run. Add a table entry and an example for engineering workflows. No per-skill manifest entry is needed.

## License

[MIT](LICENSE)
